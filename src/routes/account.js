const express = require('express');
const router = express.Router();
const bullexClient = require('../services/bullexClient');

router.get('/balance', async (req, res) => {
  const session = req.headers['x-bullex-session'];
  try {
    const balance = await bullexClient.getBalance(session);
    res.json(balance);
  } catch (e) {
    res.status(500).json({ error: e.message });
  }
});

module.exports = router;
