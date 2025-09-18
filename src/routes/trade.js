const express = require('express');
const router = express.Router();
const bullexClient = require('../services/bullexClient');

router.post('/', async (req, res) => {
  const session = req.headers['x-bullex-session'];
  const { price, activeId, action, expiration } = req.body;
  try {
    const result = await bullexClient.buy(session, { price, activeId, action, expiration });
    res.json(result);
  } catch (e) {
    res.status(500).json({ error: e.message });
  }
});

module.exports = router;
