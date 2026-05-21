const http = require('http');
const app = require('./src/app');
const env = require('./src/config/env');
const initSocket = require('./src/config/socket');
const SensorSimulator = require('./src/services/sensorSimulator');
const AutomationEngine = require('./src/services/automationEngine');
const HeatSimulationService = require('./src/services/heatSimulation');
const logger = require('./src/utils/logger');
const prisma = require('./src/config/database');

const server = http.createServer(app);
const io = initSocket(server);
const automationEngine = new AutomationEngine(io);

app.set('io', io);
app.set('automationEngine', automationEngine);

async function bootstrap() {
  // Idempotent seed — agar ma'lumotlar bazasi bo'sh bo'lsa, demo ma'lumotlarni yuklash
  try {
    const userCount = await prisma.user.count();
    if (userCount === 0) {
      logger.info('Database is empty, running seed...');
      // eslint-disable-next-line global-require
      const { execSync } = require('child_process');
      execSync('node prisma/seed.js', { stdio: 'inherit' });
    }
  } catch (err) {
    logger.error('Bootstrap seed error:', err.message);
  }

  if (env.simulatorEnabled) {
    const simulator = new SensorSimulator(io, env.sensorInterval, automationEngine);
    const heatSimulation = new HeatSimulationService(io, automationEngine, Math.max(env.sensorInterval, 5000));
    simulator.start();
    heatSimulation.start();
  }

  server.listen(env.port, () => {
    logger.info(`Smart Home server running on port ${env.port}`);
    logger.info(`Environment: ${env.nodeEnv}`);
    logger.info(`CORS origin: ${env.corsOrigin}`);
    logger.info(`Sensor simulator: ${env.simulatorEnabled ? 'ON' : 'OFF'}`);
  });
}

bootstrap().catch((err) => {
  logger.error('Bootstrap failed:', err);
  process.exit(1);
});

// Graceful shutdown
process.on('SIGTERM', async () => {
  logger.info('SIGTERM received, shutting down...');
  await prisma.$disconnect();
  server.close(() => process.exit(0));
});
