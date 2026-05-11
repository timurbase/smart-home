const prisma = require('../config/database');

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

    res.json({
      success: true,
      data: {
        rooms: roomCount,
        devices: { total: deviceCount, online: onlineCount, offline: offlineCount },
        activeAutomations: automationCount,
        unreadNotifications,
        sensors: recentSensors,
      },
    });
  } catch (err) {
    next(err);
  }
};

module.exports = { getSummary };
