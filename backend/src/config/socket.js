const { Server } = require('socket.io');
const jwt = require('jsonwebtoken');
const env = require('./env');

function initSocket(httpServer) {
  const allowedOrigins = env.corsOrigin.split(',').map((o) => o.trim());

  const io = new Server(httpServer, {
    cors: {
      origin: (origin, callback) => {
        if (!origin) return callback(null, true);
        if (allowedOrigins.includes('*') || allowedOrigins.includes(origin)) {
          return callback(null, true);
        }
        return callback(new Error('Not allowed by CORS'));
      },
      methods: ['GET', 'POST'],
      credentials: true,
    },
    transports: ['websocket', 'polling'],
  });

  io.use((socket, next) => {
    const token = socket.handshake.auth.token;
    if (!token) {
      return next(new Error('Authentication required'));
    }
    try {
      const decoded = jwt.verify(token, env.jwtSecret);
      socket.userId = decoded.id;
      next();
    } catch {
      next(new Error('Invalid token'));
    }
  });

  io.on('connection', (socket) => {
    socket.on('room:subscribe', ({ roomId }) => {
      socket.join(`room:${roomId}`);
    });

    socket.on('room:unsubscribe', ({ roomId }) => {
      socket.leave(`room:${roomId}`);
    });
  });

  return io;
}

module.exports = initSocket;
