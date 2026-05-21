const { Router } = require('express');
const { auth } = require('../middleware/auth');
const controller = require('../controllers/heatController');

const router = Router();

router.use(auth);

router.get('/summary', controller.getSummary);
router.get('/rooms', controller.getRooms);
router.get('/history', controller.getHistory);
router.post('/recalculate', controller.recalculate);
router.get('/rooms/:roomId', controller.getRoom);

module.exports = router;
