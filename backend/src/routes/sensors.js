const { Router } = require('express');
const { auth } = require('../middleware/auth');
const controller = require('../controllers/sensorController');

const router = Router();

router.use(auth);

router.get('/stats', controller.getStats);
router.get('/:deviceId/data', controller.getData);
router.get('/:deviceId/latest', controller.getLatest);
router.get('/:deviceId/export', controller.exportData);

module.exports = router;
