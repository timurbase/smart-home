const prisma = require('../config/database');

const getAll = async (req, res, next) => {
  try {
    const automations = await prisma.automation.findMany({
      where: { userId: req.user.id },
      include: {
        triggerDevice: { select: { id: true, name: true, category: true, unit: true } },
        triggerRoom: { select: { id: true, name: true } },
        actionDevice: { select: { id: true, name: true, category: true } },
      },
      orderBy: { createdAt: 'desc' },
    });
    res.json({ success: true, data: automations });
  } catch (err) {
    next(err);
  }
};

const create = async (req, res, next) => {
  try {
    const {
      name, triggerType, triggerDeviceId, triggerRoomId, condition,
      triggerValue, heatStatus, schedule, actionDeviceId, actionCommand, actionValue,
    } = req.body;
    const automation = await prisma.automation.create({
      data: {
        name, triggerType, triggerDeviceId, triggerRoomId, condition, triggerValue,
        heatStatus, schedule, actionDeviceId, actionCommand, actionValue, userId: req.user.id,
      },
      include: {
        triggerDevice: { select: { id: true, name: true, category: true, unit: true } },
        triggerRoom: { select: { id: true, name: true } },
        actionDevice: { select: { id: true, name: true, category: true } },
      },
    });
    res.status(201).json({ success: true, data: automation });
  } catch (err) {
    next(err);
  }
};

const update = async (req, res, next) => {
  try {
    const id = parseInt(req.params.id);
    const existing = await prisma.automation.findFirst({ where: { id, userId: req.user.id } });
    if (!existing) {
      return res.status(404).json({ success: false, error: 'Stsenariy topilmadi' });
    }
    const automation = await prisma.automation.update({
      where: { id },
      data: req.body,
      include: {
        triggerDevice: { select: { id: true, name: true, category: true, unit: true } },
        triggerRoom: { select: { id: true, name: true } },
        actionDevice: { select: { id: true, name: true, category: true } },
      },
    });
    res.json({ success: true, data: automation });
  } catch (err) {
    next(err);
  }
};

const remove = async (req, res, next) => {
  try {
    const result = await prisma.automation.deleteMany({
      where: { id: parseInt(req.params.id), userId: req.user.id },
    });
    if (result.count === 0) {
      return res.status(404).json({ success: false, error: 'Stsenariy topilmadi' });
    }
    res.json({ success: true, data: { message: 'Stsenariy o\'chirildi' } });
  } catch (err) {
    next(err);
  }
};

const toggle = async (req, res, next) => {
  try {
    const id = parseInt(req.params.id);
    const existing = await prisma.automation.findFirst({ where: { id, userId: req.user.id } });
    if (!existing) {
      return res.status(404).json({ success: false, error: 'Stsenariy topilmadi' });
    }
    const automation = await prisma.automation.update({
      where: { id },
      data: { isActive: !existing.isActive },
    });
    res.json({ success: true, data: automation });
  } catch (err) {
    next(err);
  }
};

module.exports = { getAll, create, update, remove, toggle };
