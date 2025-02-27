var express = require('express');
var router = express.Router();
const fetch = require('node-fetch');

/* GET home page. */
router.get('/', function(req, res, next) {
  res.render('index', { title: 'Express' });
});

const gettingStartedRoute = require('./getting-started.js');
router.use('/getting-started', gettingStartedRoute);

const infoFormRoute = require('./info-form');
router.use('/info-form', infoFormRoute);

const mentorDirectoryRoute = require('./mentor-directory');
router.use('/mentor-directory', mentorDirectoryRoute);

const meetMyMentorRoute = require('./meet-my-mentor');
router.use('/meet-my-mentor', meetMyMentorRoute);

const logoutRoute = require('./logout');
router.use('/logout', logoutRoute);

const welcomeRoute = require('./welcome');
router.use('/welcome', welcomeRoute);

const submitInfoRoute = require('./submit-info');
router.use('/submit-info', submitInfoRoute);


// Error handling middleware
router.use((err, req, res, next) => {
  console.error(err.stack);
  res.status(500).json({ error: 'Something went wrong!' });
});

router.get('/log-meeting', function(req, res, next) {
  res.render('log-meeting'); 
});
module.exports = router;