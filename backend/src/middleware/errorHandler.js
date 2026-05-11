const logger = require('../utils/logger');

const errorHandler = (err, req, res, _next) => {
  logger.error(err.message, err.stack);

  if (err.code === 'P2025') {
    return res.status(404).json({ success: false, error: 'Ma\'lumot topilmadi' });
  }

  if (err.code === 'P2002') {
    return res.status(409).json({ success: false, error: 'Bu ma\'lumot allaqachon mavjud' });
  }

  const status = err.statusCode || 500;
  const message = status === 500 ? 'Server xatosi' : err.message;
  res.status(status).json({ success: false, error: message });
};

module.exports = errorHandler;
