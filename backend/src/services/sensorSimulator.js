const prisma = require('../config/database');
const logger = require('../utils/logger');

class SensorSimulator {
  constructor(io, interval = 3000, automationEngine = null) {
    this.io = io;
    this.interval = interval;
    this.automationEngine = automationEngine;
    this.timer = null;
  }

  getTimeOfDay() {
    const hour = new Date().getHours();
    if (hour >= 6 && hour < 12) return 'morning';
    if (hour >= 12 && hour < 18) return 'afternoon';
    if (hour >= 18 && hour < 22) return 'evening';
    return 'night';
  }

  generateTemperature(current) {
    const timeOfDay = this.getTimeOfDay();
    const baseTemps = { morning: 20, afternoon: 28, evening: 24, night: 18 };
    const base = baseTemps[timeOfDay];
    const drift = (base - (current || base)) * 0.1;
    const noise = (Math.random() - 0.5) * 1.0;
    return Math.round((((current || base) + drift + noise) + Number.EPSILON) * 10) / 10;
  }

  generateHumidity(current, temperature) {
    const baseHumidity = 70 - (temperature - 20) * 1.5;
    const drift = (baseHumidity - (current || baseHumidity)) * 0.08;
    const noise = (Math.random() - 0.5) * 3;
    const value = (current || baseHumidity) + drift + noise;
    return Math.round(Math.max(20, Math.min(90, value)) * 10) / 10;
  }

  generateLight() {
    const hour = new Date().getHours();
    if (hour >= 22 || hour < 6) return Math.round(Math.random() * 10);
    if (hour >= 6 && hour < 8) return Math.round(200 + Math.random() * 300);
    if (hour >= 8 && hour < 17) return Math.round(500 + Math.random() * 1000);
    return Math.round(100 + Math.random() * 400);
  }

  generateMotion() {
    const hour = new Date().getHours();
    const probability = (hour >= 8 && hour < 22) ? 0.3 : 0.05;
    return Math.random() < probability;
  }

  async tick() {
    try {
      const sensors = await prisma.device.findMany({
        where: { type: 'SENSOR', status: 'ONLINE' },
      });

      for (const sensor of sensors) {
        let newValue;
        let newValueBool;

        switch (sensor.category) {
          case 'TEMPERATURE':
            newValue = this.generateTemperature(sensor.value);
            break;
          case 'HUMIDITY': {
            const tempSensor = sensors.find(
              (s) => s.category === 'TEMPERATURE' && s.roomId === sensor.roomId
            );
            newValue = this.generateHumidity(sensor.value, tempSensor?.value || 22);
            break;
          }
          case 'LIGHT':
            newValue = this.generateLight();
            break;
          case 'MOTION':
            newValueBool = this.generateMotion();
            newValue = newValueBool ? 1 : 0;
            break;
          default:
            continue;
        }

        await prisma.device.update({
          where: { id: sensor.id },
          data: {
            value: newValue,
            valueBool: newValueBool,
            lastSeen: new Date(),
          },
        });

        await prisma.sensorData.create({
          data: { deviceId: sensor.id, value: newValue },
        });

        const eventData = {
          deviceId: sensor.id,
          value: newValue,
          valueBool: newValueBool,
          category: sensor.category,
          roomId: sensor.roomId,
          timestamp: new Date().toISOString(),
        };

        this.io.emit('sensor:data', eventData);
        this.io.to(`room:${sensor.roomId}`).emit('sensor:data', eventData);

        if (sensor.threshold != null && newValue > sensor.threshold) {
          await this.createAlert(sensor, newValue);
        }

        if (this.automationEngine) {
          await this.automationEngine.checkSensorAutomations(sensor.id, newValue);
        }
      }
    } catch (err) {
      logger.error('Sensor simulator error:', err.message);
    }
  }

  async createAlert(sensor, value) {
    try {
      const users = await prisma.user.findMany({ select: { id: true } });
      for (const user of users) {
        const recentAlert = await prisma.notification.findFirst({
          where: {
            deviceId: sensor.id,
            userId: user.id,
            createdAt: { gte: new Date(Date.now() - 5 * 60 * 1000) },
          },
        });
        if (recentAlert) continue;

        const notification = await prisma.notification.create({
          data: {
            userId: user.id,
            title: `${sensor.name} - ogohlantirish!`,
            message: `Qiymat ${value}${sensor.unit || ''} chegaradan (${sensor.threshold}${sensor.unit || ''}) oshdi`,
            type: 'WARNING',
            deviceId: sensor.id,
          },
        });
        this.io.emit('notification:new', notification);
      }
    } catch (err) {
      logger.error('Alert creation error:', err.message);
    }
  }

  start() {
    logger.info(`Sensor simulator started (interval: ${this.interval}ms)`);
    this.timer = setInterval(() => this.tick(), this.interval);
    this.tick();
  }

  stop() {
    if (this.timer) {
      clearInterval(this.timer);
      this.timer = null;
      logger.info('Sensor simulator stopped');
    }
  }
}

module.exports = SensorSimulator;
