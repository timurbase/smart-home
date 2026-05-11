const { Router } = require('express');
const { auth } = require('../middleware/auth');
const controller = require('../controllers/dashboardController');

const router = Router();

router.use(auth);

router.get('/summary', controller.getSummary);

module.exports = router;
