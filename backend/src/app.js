const express = require('express');
const cors = require('cors');
const helmet = require('helmet');
const morgan = require('morgan');
const env = require('./config/env');
const errorHandler = require('./middleware/errorHandler');
const { apiLimiter } = require('./middleware/rateLimiter');

const authRoutes = require('./routes/auth');
const roomRoutes = require('./routes/rooms');
const deviceRoutes = require('./routes/devices');
const sensorRoutes = require('./routes/sensors');
const automationRoutes = require('./routes/automations');
const notificationRoutes = require('./routes/notifications');
const dashboardRoutes = require('./routes/dashboard');
const heatRoutes = require('./routes/heat');

const app = express();

// CORS — vergul bilan ajratilgan ko'p originlarni qo'llab-quvvatlaydi
const allowedOrigins = env.corsOrigin.split(',').map((o) => o.trim());
app.use(helmet({ crossOriginResourcePolicy: { policy: 'cross-origin' } }));
app.use(cors({
  origin: (origin, callback) => {
    if (!origin) return callback(null, true);
    if (allowedOrigins.includes('*') || allowedOrigins.includes(origin)) {
      return callback(null, true);
    }
    return callback(new Error('Not allowed by CORS'));
  },
  credentials: true,
}));
app.use(morgan(env.nodeEnv === 'production' ? 'combined' : 'dev'));
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

app.use('/api', apiLimiter);

app.use('/api/auth', authRoutes);
app.use('/api/rooms', roomRoutes);
app.use('/api/devices', deviceRoutes);
app.use('/api/sensors', sensorRoutes);
app.use('/api/automations', automationRoutes);
app.use('/api/notifications', notificationRoutes);
app.use('/api/dashboard', dashboardRoutes);
app.use('/api/heat', heatRoutes);

app.get('/api/health', (req, res) => {
  res.json({ success: true, data: { status: 'OK', timestamp: new Date().toISOString() } });
});

app.get('/', (req, res) => {
  res.json({
    name: 'Smart Home API',
    version: '1.0.0',
    status: 'running',
    health: '/api/health',
  });
});

app.use(errorHandler);

module.exports = app;
