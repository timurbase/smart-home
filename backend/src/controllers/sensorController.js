const prisma = require('../config/database');

const getData = async (req, res, next) => {
  try {
    const { deviceId } = req.params;
    const { period } = req.query;

    const device = await prisma.device.findFirst({
      where: { id: parseInt(deviceId), userId: req.user.id },
    });
    if (!device) {
      return res.status(404).json({ success: false, error: 'Qurilma topilmadi' });
    }

    let since = new Date();
    switch (period) {
      case '1h': since.setHours(since.getHours() - 1); break;
      case '24h': since.setHours(since.getHours() - 24); break;
      case '7d': since.setDate(since.getDate() - 7); break;
      case '30d': since.setDate(since.getDate() - 30); break;
      default: since.setHours(since.getHours() - 24);
    }

    const data = await prisma.sensorData.findMany({
      where: { deviceId: parseInt(deviceId), timestamp: { gte: since } },
      orderBy: { timestamp: 'asc' },
      select: { value: true, timestamp: true },
    });

    res.json({ success: true, data });
  } catch (err) {
    next(err);
  }
};

const getLatest = async (req, res, next) => {
  try {
    const { deviceId } = req.params;
    const record = await prisma.sensorData.findFirst({
      where: { deviceId: parseInt(deviceId) },
      orderBy: { timestamp: 'desc' },
    });
    res.json({ success: true, data: record });
  } catch (err) {
    next(err);
  }
};

const getStats = async (req, res, next) => {
  try {
    const devices = await prisma.device.findMany({
      where: { userId: req.user.id, type: 'SENSOR' },
      select: { id: true, name: true, category: true, unit: true, roomId: true },
    });

    const stats = await Promise.all(
      devices.map(async (device) => {
        const agg = await prisma.sensorData.aggregate({
          where: { deviceId: device.id, timestamp: { gte: new Date(Date.now() - 24 * 60 * 60 * 1000) } },
          _avg: { value: true },
          _min: { value: true },
          _max: { value: true },
          _count: { value: true },
        });
        return { device, avg: agg._avg.value, min: agg._min.value, max: agg._max.value, count: agg._count.value };
      })
    );

    res.json({ success: true, data: stats });
  } catch (err) {
    next(err);
  }
};

const exportData = async (req, res, next) => {
  try {
    const { deviceId } = req.params;
    const { format, period } = req.query;

    let since = new Date();
    since.setDate(since.getDate() - (period === '7d' ? 7 : period === '30d' ? 30 : 1));

    const data = await prisma.sensorData.findMany({
      where: { deviceId: parseInt(deviceId), timestamp: { gte: since } },
      orderBy: { timestamp: 'asc' },
      include: { device: { select: { name: true, unit: true } } },
    });

    if (format === 'csv') {
      const csv = ['timestamp,value,unit']
        .concat(data.map((d) => `${d.timestamp.toISOString()},${d.value},${d.device.unit}`))
        .join('\n');
      res.setHeader('Content-Type', 'text/csv');
      res.setHeader('Content-Disposition', `attachment; filename=sensor_${deviceId}.csv`);
      return res.send(csv);
    }

    res.json({ success: true, data });
  } catch (err) {
    next(err);
  }
};

module.exports = { getData, getLatest, getStats, exportData };
