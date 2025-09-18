require('dotenv').config();
const express = require('express');
const bodyParser = require('body-parser');
const authRoutes = require('./routes/auth');
const tradeRoutes = require('./routes/trade');
const accountRoutes = require('./routes/account');

const app = express();
app.use(bodyParser.json());

app.use('/auth', authRoutes);
app.use('/trade', tradeRoutes);
app.use('/account', accountRoutes);

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => console.log(`Server running on port ${PORT}`));
