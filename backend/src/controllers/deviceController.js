const prisma = require('../config/database');
const { PAGINATION } = require('../utils/constants');

const getAll = async (req, res, next) => {
  try {
    const { roomId, category, status, search, page, limit } = req.query;
    const pageNum = parseInt(page) || PAGINATION.DEFAULT_PAGE;
    const limitNum = Math.min(parseInt(limit) || PAGINATION.DEFAULT_LIMIT, PAGINATION.MAX_LIMIT);
    const skip = (pageNum - 1) * limitNum;

    const where = { userId: req.user.id };
    if (roomId) where.roomId = parseInt(roomId);
    if (category) where.category = category;
    if (status) where.status = status;
    if (search) where.name = { contains: search, mode: 'insensitive' };

    const [devices, total] = await Promise.all([
      prisma.device.findMany({
        where,
        include: { room: { select: { id: true, name: true, icon: true } } },
        orderBy: { createdAt: 'desc' },
        skip,
        take: limitNum,
      }),
      prisma.device.count({ where }),
    ]);

    res.json({
      success: true,
      data: devices,
      meta: { total, page: pageNum, limit: limitNum, totalPages: Math.ceil(total / limitNum) },
    });
  } catch (err) {
    next(err);
  }
};

const getById = async (req, res, next) => {
  try {
    const device = await prisma.device.findFirst({
      where: { id: parseInt(req.params.id), userId: req.user.id },
      include: { room: { select: { id: true, name: true, icon: true } } },
    });
    if (!device) {
      return res.status(404).json({ success: false, error: 'Qurilma topilmadi' });
    }
    res.json({ success: true, data: device });
  } catch (err) {
    next(err);
  }
};

const create = async (req, res, next) => {
  try {
    const { name, type, category, unit, minValue, maxValue, threshold, pin, roomId } = req.body;
    const room = await prisma.room.findFirst({ where: { id: roomId, userId: req.user.id } });
    if (!room) {
      return res.status(404).json({ success: false, error: 'Xona topilmadi' });
    }
    const device = await prisma.device.create({
      data: { name, type, category, unit, minValue, maxValue, threshold, pin, roomId, userId: req.user.id },
      include: { room: { select: { id: true, name: true, icon: true } } },
    });
    res.status(201).json({ success: true, data: device });
  } catch (err) {
    next(err);
  }
};

const update = async (req, res, next) => {
  try {
    const { name, unit, minValue, maxValue, threshold, pin, roomId } = req.body;
    const data = {};
    if (name !== undefined) data.name = name;
    if (unit !== undefined) data.unit = unit;
    if (minValue !== undefined) data.minValue = minValue;
    if (maxValue !== undefined) data.maxValue = maxValue;
    if (threshold !== undefined) data.threshold = threshold;
    if (pin !== undefined) data.pin = pin;
    if (roomId !== undefined) data.roomId = roomId;

    const result = await prisma.device.updateMany({
      where: { id: parseInt(req.params.id), userId: req.user.id },
      data,
    });
    if (result.count === 0) {
      return res.status(404).json({ success: false, error: 'Qurilma topilmadi' });
    }
    const device = await prisma.device.findUnique({
      where: { id: parseInt(req.params.id) },
      include: { room: { select: { id: true, name: true, icon: true } } },
    });
    res.json({ success: true, data: device });
  } catch (err) {
    next(err);
  }
};

const remove = async (req, res, next) => {
  try {
    const result = await prisma.device.deleteMany({
      where: { id: parseInt(req.params.id), userId: req.user.id },
    });
    if (result.count === 0) {
      return res.status(404).json({ success: false, error: 'Qurilma topilmadi' });
    }
    res.json({ success: true, data: { message: 'Qurilma o\'chirildi' } });
  } catch (err) {
    next(err);
  }
};

const control = async (req, res, next) => {
  try {
    const { command, value } = req.body;
    const device = await prisma.device.findFirst({
      where: { id: parseInt(req.params.id), userId: req.user.id },
    });
    if (!device) {
      return res.status(404).json({ success: false, error: 'Qurilma topilmadi' });
    }

    const data = { lastSeen: new Date() };
    if (command === 'on') data.valueBool = true;
    else if (command === 'off') data.valueBool = false;
    else if (command === 'set' && value !== undefined) data.value = parseFloat(value);

    const updated = await prisma.device.update({
      where: { id: device.id },
      data,
      include: { room: { select: { id: true, name: true, icon: true } } },
    });

    const io = req.app.get('io');
    if (io) {
      io.emit('device:status', {
        deviceId: updated.id,
        status: updated.status,
        value: updated.value,
        valueBool: updated.valueBool,
        command,
      });
      if (updated.roomId) {
        io.to(`room:${updated.roomId}`).emit('device:status', {
          deviceId: updated.id,
          status: updated.status,
          value: updated.value,
          valueBool: updated.valueBool,
          command,
        });
      }
    }

    res.json({ success: true, data: updated });
  } catch (err) {
    next(err);
  }
};

module.exports = { getAll, getById, create, update, remove, control };
