const { Router } = require('express');
const { body } = require('express-validator');
const validate = require('../middleware/validate');
const { auth } = require('../middleware/auth');
const { authLimiter } = require('../middleware/rateLimiter');
const controller = require('../controllers/authController');

const router = Router();

router.post('/register', authLimiter, [
  body('name').trim().notEmpty().withMessage('Ism kiritilishi shart'),
  body('email').isEmail().withMessage('Email formati noto\'g\'ri'),
  body('password').isLength({ min: 6 }).withMessage('Parol kamida 6 ta belgidan iborat bo\'lishi kerak'),
], validate, controller.register);

router.post('/login', authLimiter, [
  body('email').isEmail().withMessage('Email formati noto\'g\'ri'),
  body('password').notEmpty().withMessage('Parol kiritilishi shart'),
], validate, controller.login);

router.get('/me', auth, controller.getMe);
router.put('/profile', auth, controller.updateProfile);

router.put('/password', auth, [
  body('currentPassword').notEmpty().withMessage('Joriy parol kiritilishi shart'),
  body('newPassword').isLength({ min: 6 }).withMessage('Yangi parol kamida 6 ta belgidan iborat bo\'lishi kerak'),
], validate, controller.changePassword);

module.exports = router;
