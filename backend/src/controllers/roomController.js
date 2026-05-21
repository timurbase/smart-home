const prisma = require('../config/database');

const getAll = async (req, res, next) => {
  try {
    const rooms = await prisma.room.findMany({
      where: { userId: req.user.id },
      include: {
        devices: { select: { id: true, name: true, category: true, status: true, value: true, valueBool: true, unit: true } },
        _count: { select: { devices: true } },
      },
      orderBy: { createdAt: 'asc' },
    });
    res.json({ success: true, data: rooms });
  } catch (err) {
    next(err);
  }
};

const getById = async (req, res, next) => {
  try {
    const room = await prisma.room.findFirst({
      where: { id: parseInt(req.params.id), userId: req.user.id },
      include: {
        devices: true,
        _count: { select: { devices: true } },
      },
    });
    if (!room) {
      return res.status(404).json({ success: false, error: 'Xona topilmadi' });
    }
    res.json({ success: true, data: room });
  } catch (err) {
    next(err);
  }
};

const create = async (req, res, next) => {
  try {
    const {
      name, icon, floor, description, area, volume,
      thermalCoeff, comfortMin, comfortMax, criticalMax,
    } = req.body;
    const room = await prisma.room.create({
      data: {
        name, icon, floor, description, area, volume,
        thermalCoeff, comfortMin, comfortMax, criticalMax,
        userId: req.user.id,
      },
      include: { _count: { select: { devices: true } } },
    });
    res.status(201).json({ success: true, data: room });
  } catch (err) {
    next(err);
  }
};

const update = async (req, res, next) => {
  try {
    const {
      name, icon, floor, description, area, volume,
      thermalCoeff, comfortMin, comfortMax, criticalMax,
    } = req.body;
    const room = await prisma.room.updateMany({
      where: { id: parseInt(req.params.id), userId: req.user.id },
      data: {
        name, icon, floor, description, area, volume,
        thermalCoeff, comfortMin, comfortMax, criticalMax,
      },
    });
    if (room.count === 0) {
      return res.status(404).json({ success: false, error: 'Xona topilmadi' });
    }
    const updated = await prisma.room.findUnique({
      where: { id: parseInt(req.params.id) },
      include: { devices: true, _count: { select: { devices: true } } },
    });
    res.json({ success: true, data: updated });
  } catch (err) {
    next(err);
  }
};

const remove = async (req, res, next) => {
  try {
    const room = await prisma.room.deleteMany({
      where: { id: parseInt(req.params.id), userId: req.user.id },
    });
    if (room.count === 0) {
      return res.status(404).json({ success: false, error: 'Xona topilmadi' });
    }
    res.json({ success: true, data: { message: 'Xona o\'chirildi' } });
  } catch (err) {
    next(err);
  }
};

module.exports = { getAll, getById, create, update, remove };
