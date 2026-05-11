const { Router } = require('express');
const { body } = require('express-validator');
const validate = require('../middleware/validate');
const { auth } = require('../middleware/auth');
const controller = require('../controllers/roomController');

const router = Router();

router.use(auth);

router.get('/', controller.getAll);
router.get('/:id', controller.getById);

router.post('/', [
  body('name').trim().notEmpty().withMessage('Xona nomi kiritilishi shart'),
], validate, controller.create);

router.put('/:id', controller.update);
router.delete('/:id', controller.remove);

module.exports = router;
