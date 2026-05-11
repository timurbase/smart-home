const jwt = require('jsonwebtoken');
const prisma = require('../config/database');
const env = require('../config/env');

const auth = async (req, res, next) => {
  const authHeader = req.headers.authorization;
  if (!authHeader || !authHeader.startsWith('Bearer ')) {
    return res.status(401).json({ success: false, error: 'Token taqdim etilmagan' });
  }

  const token = authHeader.split(' ')[1];
  try {
    const decoded = jwt.verify(token, env.jwtSecret);
    const user = await prisma.user.findUnique({
      where: { id: decoded.id },
      select: { id: true, name: true, email: true, role: true },
    });

    if (!user) {
      return res.status(401).json({ success: false, error: 'Foydalanuvchi topilmadi' });
    }

    req.user = user;
    next();
  } catch {
    return res.status(401).json({ success: false, error: 'Token yaroqsiz' });
  }
};

const adminOnly = (req, res, next) => {
  if (req.user.role !== 'ADMIN') {
    return res.status(403).json({ success: false, error: 'Ruxsat berilmagan' });
  }
  next();
};

module.exports = { auth, adminOnly };
