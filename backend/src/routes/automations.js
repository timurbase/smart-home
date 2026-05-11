const { Router } = require('express');
const { body } = require('express-validator');
const validate = require('../middleware/validate');
const { auth } = require('../middleware/auth');
const controller = require('../controllers/automationController');

const router = Router();

router.use(auth);

router.get('/', controller.getAll);

router.post('/', [
  body('name').trim().notEmpty().withMessage('Stsenariy nomi kiritilishi shart'),
  body('triggerType').isIn(['SENSOR', 'SCHEDULE', 'MANUAL']).withMessage('Trigger turi noto\'g\'ri'),
  body('actionDeviceId').isInt().withMessage('Boshqariladigan qurilma tanlash shart'),
  body('actionCommand').isIn(['on', 'off', 'set']).withMessage('Buyruq noto\'g\'ri'),
], validate, controller.create);

router.put('/:id', controller.update);
router.delete('/:id', controller.remove);
router.post('/:id/toggle', controller.toggle);

module.exports = router;
