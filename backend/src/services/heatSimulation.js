const prisma = require('../config/database');
const logger = require('../utils/logger');
const { HEAT_STATUS, getHeatStatus, getHeatStatusLabel, roundTemperature } = require('../utils/heatStatus');

class HeatSimulationService {
  constructor(io, automationEngine, interval = 5000) {
    this.io = io;
    this.automationEngine = automationEngine;
    this.interval = interval;
    this.timer = null;
  }

  getRoomSensorTemperature(room) {
    const sensors = room.devices.filter((device) => (
      device.type === 'SENSOR'
      && device.category === 'TEMPERATURE'
      && device.value != null
    ));
    if (!sensors.length) return null;

    const sum = sensors.reduce((total, sensor) => total + sensor.value, 0);
    return roundTemperature(sum / sensors.length);
  }

  getCoolingEffect(room) {
    return room.devices
      .filter((device) => device.type === 'ACTUATOR' && device.valueBool)
      .reduce((total, device) => {
        if (device.category === 'THERMOSTAT') return total + 0.8;
        if (device.category === 'FAN') return total + 0.4;
        return total;
      }, 0);
  }

  getHeatingEffect(room) {
    return room.devices
      .filter((device) => device.type === 'ACTUATOR' && device.valueBool)
      .reduce((total, device) => (device.category === 'HEATER' ? total + 0.7 : total), 0);
  }

  async getRooms(userId) {
    return prisma.room.findMany({
      where: { userId },
      include: {
        devices: true,
        adjacentFromRooms: true,
      },
      orderBy: { createdAt: 'asc' },
    });
  }

  buildTemperatureMap(rooms) {
    const map = new Map();
    rooms.forEach((room) => {
      const sensorTemperature = this.getRoomSensorTemperature(room);
      const fallback = (room.comfortMin + room.comfortMax) / 2;
      map.set(room.id, sensorTemperature ?? fallback);
    });
    return map;
  }

  calculateRoomState(room, temperatureMap) {
    const currentTemperature = temperatureMap.get(room.id);
    const neighborEffectRaw = room.adjacentFromRooms.reduce((total, edge) => {
      const neighborTemperature = temperatureMap.get(edge.toRoomId);
      if (neighborTemperature == null) return total;
      return total + edge.coefficient * (neighborTemperature - currentTemperature);
    }, 0);

    const neighborEffect = roundTemperature((room.thermalCoeff || 0.12) * neighborEffectRaw);
    const coolingEffect = this.getCoolingEffect(room);
    const heatingEffect = this.getHeatingEffect(room);
    const simulatedTemp = roundTemperature(currentTemperature + neighborEffect + heatingEffect - coolingEffect);
    const status = getHeatStatus(simulatedTemp, room);

    return {
      roomId: room.id,
      roomName: room.name,
      roomIcon: room.icon,
      floor: room.floor,
      temperature: currentTemperature,
      simulatedTemp,
      status,
      statusLabel: getHeatStatusLabel(status),
      comfortMin: room.comfortMin,
      comfortMax: room.comfortMax,
      criticalMax: room.criticalMax,
      neighborEffect,
      coolingEffect,
      heatingEffect,
    };
  }

  async calculateUserHeatState(userId, options = {}) {
    const { persist = false, runAutomations = false } = options;
    const rooms = await this.getRooms(userId);
    const temperatureMap = this.buildTemperatureMap(rooms);
    const roomsState = rooms.map((room) => this.calculateRoomState(room, temperatureMap));

    if (persist && roomsState.length) {
      await prisma.heatSnapshot.createMany({
        data: roomsState.map((room) => ({
          roomId: room.roomId,
          temperature: room.temperature,
          simulatedTemp: room.simulatedTemp,
          status: room.status,
          neighborEffect: room.neighborEffect,
          coolingEffect: room.coolingEffect,
          heatingEffect: room.heatingEffect,
        })),
      });
    }

    if (runAutomations && this.automationEngine) {
      for (const roomState of roomsState) {
        await this.automationEngine.checkHeatAutomations(userId, roomState);
      }
    }

    const summary = this.buildSummary(roomsState);
    return { summary, rooms: roomsState };
  }

  buildSummary(roomsState) {
    const count = roomsState.length || 1;
    const averageTemperature = roundTemperature(
      roomsState.reduce((total, room) => total + room.simulatedTemp, 0) / count
    );
    const hottestRoom = roomsState.reduce(
      (hottest, room) => (!hottest || room.simulatedTemp > hottest.simulatedTemp ? room : hottest),
      null
    );
    const statusCounts = roomsState.reduce((counts, room) => {
      counts[room.status] = (counts[room.status] || 0) + 1;
      return counts;
    }, {
      [HEAT_STATUS.COLD]: 0,
      [HEAT_STATUS.NORMAL]: 0,
      [HEAT_STATUS.HOT]: 0,
      [HEAT_STATUS.VERY_HOT]: 0,
    });

    const criticalRooms = roomsState.filter((room) => (
      room.status === HEAT_STATUS.HOT || room.status === HEAT_STATUS.VERY_HOT
    ));
    const overallStatus = roomsState.some((room) => room.status === HEAT_STATUS.VERY_HOT)
      ? HEAT_STATUS.VERY_HOT
      : roomsState.some((room) => room.status === HEAT_STATUS.HOT)
        ? HEAT_STATUS.HOT
        : roomsState.some((room) => room.status === HEAT_STATUS.COLD)
          ? HEAT_STATUS.COLD
          : HEAT_STATUS.NORMAL;

    return {
      averageTemperature,
      hottestRoom,
      criticalRooms,
      statusCounts,
      overallStatus,
      overallStatusLabel: getHeatStatusLabel(overallStatus),
    };
  }

  async createCriticalNotifications(userId, roomsState) {
    const criticalRooms = roomsState.filter((room) => room.status === HEAT_STATUS.VERY_HOT);
    for (const room of criticalRooms) {
      const recent = await prisma.notification.findFirst({
        where: {
          userId,
          title: { contains: room.roomName },
          createdAt: { gte: new Date(Date.now() - 10 * 60 * 1000) },
        },
      });
      if (recent) continue;

      const notification = await prisma.notification.create({
        data: {
          userId,
          title: `${room.roomName} juda issiq`,
          message: `${room.roomName} harorati ${room.simulatedTemp}°C. Konditsioner yoki ventilyatorni yoqish tavsiya etiladi.`,
          type: 'WARNING',
        },
      });
      this.io?.emit('notification:new', notification);
    }
  }

  async tick() {
    try {
      const users = await prisma.user.findMany({ select: { id: true } });
      for (const user of users) {
        const heatState = await this.calculateUserHeatState(user.id, {
          persist: true,
          runAutomations: true,
        });

        await this.createCriticalNotifications(user.id, heatState.rooms);

        this.io?.emit('heat:updated', {
          userId: user.id,
          ...heatState,
          timestamp: new Date().toISOString(),
        });

        heatState.rooms.forEach((room) => {
          this.io?.to(`room:${room.roomId}`).emit('heat:room-status', room);
        });
      }
    } catch (err) {
      logger.error('Heat simulation error:', err.message);
    }
  }

  start() {
    logger.info(`Heat simulation started (interval: ${this.interval}ms)`);
    this.timer = setInterval(() => this.tick(), this.interval);
    this.tick();
  }

  stop() {
    if (this.timer) {
      clearInterval(this.timer);
      this.timer = null;
      logger.info('Heat simulation stopped');
    }
  }
}

module.exports = HeatSimulationService;
