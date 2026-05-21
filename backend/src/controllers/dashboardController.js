const prisma = require('../config/database');
const HeatSimulationService = require('../services/heatSimulation');

const getSummary = async (req, res, next) => {
  try {
    const userId = req.user.id;
    const [roomCount, deviceCount, onlineCount, offlineCount, automationCount, unreadNotifications] = await Promise.all([
      prisma.room.count({ where: { userId } }),
      prisma.device.count({ where: { userId } }),
      prisma.device.count({ where: { userId, status: 'ONLINE' } }),
      prisma.device.count({ where: { userId, status: 'OFFLINE' } }),
      prisma.automation.count({ where: { userId, isActive: true } }),
      prisma.notification.count({ where: { userId, isRead: false } }),
    ]);

    const recentSensors = await prisma.device.findMany({
      where: { userId, type: 'SENSOR' },
      select: { id: true, name: true, category: true, value: true, unit: true, roomId: true,
        room: { select: { name: true } } },
    });

    const heatService = new HeatSimulationService(req.app.get('io'));
    const heatState = await heatService.calculateUserHeatState(userId);

    res.json({
      success: true,
      data: {
        rooms: roomCount,
        devices: { total: deviceCount, online: onlineCount, offline: offlineCount },
        activeAutomations: automationCount,
        unreadNotifications,
        sensors: recentSensors,
        heatSummary: heatState.summary,
        heatRooms: heatState.rooms,
      },
    });
  } catch (err) {
    next(err);
  }
};

module.exports = { getSummary };
