const { Router } = require('express');
const { auth } = require('../middleware/auth');
const controller = require('../controllers/notificationController');

const router = Router();

router.use(auth);

router.get('/', controller.getAll);
router.put('/read-all', controller.markAllAsRead);
router.put('/:id/read', controller.markAsRead);
router.delete('/:id', controller.remove);

module.exports = router;
