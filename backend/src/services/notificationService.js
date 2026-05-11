const prisma = require('../config/database');

async function createNotification(io, { userId, title, message, type, deviceId }) {
  const notification = await prisma.notification.create({
    data: { userId, title, message, type, deviceId },
    include: { device: { select: { id: true, name: true, category: true } } },
  });
  io.emit('notification:new', notification);
  return notification;
}

module.exports = { createNotification };
