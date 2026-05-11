const { Router } = require('express');
const { body } = require('express-validator');
const validate = require('../middleware/validate');
const { auth } = require('../middleware/auth');
const controller = require('../controllers/deviceController');

const router = Router();

router.use(auth);

router.get('/', controller.getAll);
router.get('/:id', controller.getById);

router.post('/', [
  body('name').trim().notEmpty().withMessage('Qurilma nomi kiritilishi shart'),
  body('type').isIn(['SENSOR', 'ACTUATOR']).withMessage('Qurilma turi noto\'g\'ri'),
  body('category').isIn(['TEMPERATURE', 'HUMIDITY', 'LIGHT', 'MOTION', 'RELAY', 'THERMOSTAT']).withMessage('Kategoriya noto\'g\'ri'),
  body('roomId').isInt().withMessage('Xona tanlash shart'),
], validate, controller.create);

router.put('/:id', controller.update);
router.delete('/:id', controller.remove);

router.post('/:id/control', [
  body('command').isIn(['on', 'off', 'set']).withMessage('Buyruq noto\'g\'ri'),
], validate, controller.control);

module.exports = router;
