const prisma = require('../config/database');
const HeatSimulationService = require('../services/heatSimulation');

function getPeriodStart(period = '24h') {
  const since = new Date();
  switch (period) {
    case '1h':
      since.setHours(since.getHours() - 1);
      break;
    case '7d':
      since.setDate(since.getDate() - 7);
      break;
    case '30d':
      since.setDate(since.getDate() - 30);
      break;
    case '24h':
    default:
      since.setHours(since.getHours() - 24);
  }
  return since;
}

function getHeatService(req) {
  return new HeatSimulationService(req.app.get('io'));
}

const getSummary = async (req, res, next) => {
  try {
    const heatService = getHeatService(req);
    const data = await heatService.calculateUserHeatState(req.user.id);
    res.json({ success: true, data: data.summary });
  } catch (err) {
    next(err);
  }
};

const getRooms = async (req, res, next) => {
  try {
    const heatService = getHeatService(req);
    const data = await heatService.calculateUserHeatState(req.user.id);
    res.json({ success: true, data: data.rooms });
  } catch (err) {
    next(err);
  }
};

const getRoom = async (req, res, next) => {
  try {
    const roomId = parseInt(req.params.roomId);
    const room = await prisma.room.findFirst({ where: { id: roomId, userId: req.user.id } });
    if (!room) {
      return res.status(404).json({ success: false, error: 'Xona topilmadi' });
    }

    const heatService = getHeatService(req);
    const data = await heatService.calculateUserHeatState(req.user.id);
    const roomState = data.rooms.find((item) => item.roomId === roomId);
    res.json({ success: true, data: roomState });
  } catch (err) {
    next(err);
  }
};

const getHistory = async (req, res, next) => {
  try {
    const { period = '24h', roomId } = req.query;
    const since = getPeriodStart(period);
    const where = { timestamp: { gte: since } };

    if (roomId) {
      const room = await prisma.room.findFirst({
        where: { id: parseInt(roomId), userId: req.user.id },
      });
      if (!room) {
        return res.status(404).json({ success: false, error: 'Xona topilmadi' });
      }
      where.roomId = room.id;
    } else {
      const rooms = await prisma.room.findMany({
        where: { userId: req.user.id },
        select: { id: true },
      });
      where.roomId = { in: rooms.map((room) => room.id) };
    }

    const snapshots = await prisma.heatSnapshot.findMany({
      where,
      orderBy: { timestamp: 'asc' },
      include: {
        room: { select: { id: true, name: true, comfortMin: true, comfortMax: true, criticalMax: true } },
      },
    });

    res.json({ success: true, data: snapshots });
  } catch (err) {
    next(err);
  }
};

const recalculate = async (req, res, next) => {
  try {
    const heatService = getHeatService(req);
    const data = await heatService.calculateUserHeatState(req.user.id, { persist: true });
    res.json({ success: true, data });
  } catch (err) {
    next(err);
  }
};

module.exports = {
  getSummary,
  getRooms,
  getRoom,
  getHistory,
  recalculate,
};
