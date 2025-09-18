const express = require('express');
const router = express.Router();
const jwt = require('jsonwebtoken');

router.post('/token', (req, res) => {
  const { robotKey } = req.body;
  if (robotKey !== process.env.ROBOT_KEY) return res.status(401).json({ error: 'invalid' });
  const token = jwt.sign({ role: 'robot' }, process.env.JWT_SECRET, { expiresIn: '12h' });
  res.json({ token });
});

module.exports = router;
