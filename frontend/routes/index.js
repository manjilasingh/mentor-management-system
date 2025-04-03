var express = require('express');
var router = express.Router();
const fetch = require('node-fetch');

/* GET home page. */
/*
router.get('/', function(req, res, next) {
  // Redirect root to student getting-started page
  res.redirect('/student/getting-started');
});

// Create a student router for all student-related routes
const studentRouter = express.Router();

// Mount all existing routes to the student router
const gettingStartedRoute = require('./getting-started.js');
studentRouter.use('/getting-started', gettingStartedRoute);

const mentorDirectoryRoute = require('./mentor-directory');
studentRouter.use('/mentor-directory', mentorDirectoryRoute);

const meetMyMentorRoute = require('./meet-my-mentor');
studentRouter.use('/meet-my-mentor', meetMyMentorRoute);

const welcomeRoute = require('./welcome');
studentRouter.use('/welcome', welcomeRoute);

// Student dashboard (root of student routes) - redirect to getting-started
studentRouter.get('/', function(req, res, next) {
  res.redirect('/student/getting-started');
});

// Placeholder route for schedule-meeting
studentRouter.get('/schedule-meeting', function(req, res, next) {
  res.render('meet-my-mentor', { title: 'Schedule a Meeting' }); 
});

// Placeholder route for register
studentRouter.get('/register', function(req, res, next) {
  res.render('mentor-directory', { title: 'Request Mentor Change' }); 
});

// Route for student profile
studentRouter.get('/profile', function(req, res, next) {
  res.render('student-profile', { title: 'Student Profile' });
});

// Route for my profile
studentRouter.get('/my-profile', function(req, res, next) {
  res.render('my-profile', { title: 'My Profile' });
});

const meetingLogRoute = require('./meeting-log');
studentRouter.use('/meeting-log', meetingLogRoute);

// Mount the student router at /student
router.use('/student', studentRouter);

// Create a mentor router for all mentor-related routes
const mentorRouter = express.Router();

// Mount all existing routes to the mentor router with proper title parameters
mentorRouter.get('/getting-started', function(req, res, next) {
  res.render('getting-started', { title: 'Getting Started', layout: 'layouts/mentor' });
});

// Customize the mentor-directory route to show all students
mentorRouter.get('/mentor-directory', function(req, res, next) {
  res.render('mentor-all-students', { title: 'All Students', layout: 'layouts/mentor' });
});

// Customize the meet-my-mentor route to show assigned students
mentorRouter.get('/meet-my-mentor', function(req, res, next) {
  res.render('mentor-my-students', { title: 'My Students', layout: 'layouts/mentor' });
});

mentorRouter.get('/welcome', function(req, res, next) {
  res.render('welcome', { title: 'Welcome', layout: 'layouts/mentor' });
});

// Mentor dashboard (root of mentor routes) - use custom mentor index view
mentorRouter.get('/', function(req, res, next) {
  res.render('mentor-index', { title: 'Mentor Dashboard', isMentor: true, layout: 'layouts/mentor' });
}); */

router.get('/', async function(req, res, next) {
  try {
    // Check user role to redirect to the appropriate dashboard
    const response = await fetch('http://backend:8000/authapp/api/check-user-role/', {
      headers: {
        cookie: req.headers.cookie || ''
      },
      credentials: 'include'
    });

    if (response.ok) {
      const data = await response.json();
      
      if (data.role === 'mentor') {
        return res.redirect('/mentor/getting-started');
      } else if (data.role === 'student') {
        return res.redirect('/student/getting-started');
      } else {
        // If role is unauthorized or any other value
        return res.redirect('/login');
      }
    } else {
      // If API call fails, default to login page
      return res.redirect('/login');
    }
  } catch (error) {
    console.error('Error checking user role for root redirect:', error);
    return res.redirect('/login');
  }
});

// Create a student router for all student-related routes
const studentRouter = express.Router();

// Mount all existing routes to the student router
const gettingStartedRoute = require('./getting-started.js');
studentRouter.use('/getting-started', gettingStartedRoute);

const mentorDirectoryRoute = require('./mentor-directory');
studentRouter.use('/mentor-directory', mentorDirectoryRoute);

const meetMyMentorRoute = require('./meet-my-mentor');
studentRouter.use('/meet-my-mentor', meetMyMentorRoute);

const welcomeRoute = require('./welcome');
studentRouter.use('/welcome', welcomeRoute);

// Student dashboard (root of student routes) - redirect to getting-started
studentRouter.get('/', function(req, res, next) {
  res.redirect('/student/getting-started');
});

// Placeholder route for schedule-meeting
studentRouter.get('/schedule-meeting', function(req, res, next) {
  res.render('meet-my-mentor', { title: 'Schedule a Meeting' }); 
});

// Placeholder route for register
studentRouter.get('/register', function(req, res, next) {
  res.render('mentor-directory', { title: 'Request Mentor Change' }); 
});

// Route for student profile
studentRouter.get('/profile', function(req, res, next) {
  res.render('student-profile', { title: 'Student Profile' });
});

// Route for my profile
studentRouter.get('/my-profile', function(req, res, next) {
  res.render('my-profile', { title: 'My Profile' });
});

const meetingLogRoute = require('./meeting-log');
studentRouter.use('/meeting-log', meetingLogRoute);

// Mount the student router at /student
router.use('/student', studentRouter);

// Create a mentor router for all mentor-related routes
const mentorRouter = express.Router();

// Mount all existing routes to the mentor router with proper title parameters
mentorRouter.get('/getting-started', function(req, res, next) {
  res.render('getting-started', { title: 'Getting Started', layout: 'layouts/mentor' });
});

// Customize the mentor-directory route to show all students
mentorRouter.get('/mentor-directory', function(req, res, next) {
  res.render('mentor-all-students', { title: 'All Students', layout: 'layouts/mentor' });
});

// Customize the meet-my-mentor route to show assigned students
mentorRouter.get('/meet-my-mentor', function(req, res, next) {
  res.render('mentor-my-students', { title: 'My Students', layout: 'layouts/mentor' });
});

mentorRouter.get('/welcome', function(req, res, next) {
  res.render('welcome', { title: 'Welcome', layout: 'layouts/mentor' });
});

// Add mentor profile route
mentorRouter.get('/profile', function(req, res, next) {
  res.render('mentor-profile', { title: 'Mentor Profile', layout: 'layouts/mentor' });
});

// Mentor dashboard (root of mentor routes) - use custom mentor index view
mentorRouter.get('/', function(req, res, next) {
  res.render('mentor-index', { title: 'Mentor Dashboard', isMentor: true, layout: 'layouts/mentor' });
});

// Mount the mentor router at /mentor
router.use('/mentor', mentorRouter);

const loginRoute = require('./login');
router.use('/login', loginRoute);

const logoutRoute = require('./logout');
router.use('/logout', logoutRoute);

// Route for unauthorized users
router.get('/unauthorized', function(req, res, next) {
  const message = req.query.message || 'Please contact Dr. Anderson';
  res.render('unauthorized', { message: message });
});

// Placeholder route for mentor dashboard (redirect to /mentor)
router.get('/mentor-dashboard', function(req, res, next) {
  res.redirect('/mentor/getting-started');
});

// Error handling middleware
router.use((err, req, res, next) => {
  console.error(err.stack);
  res.status(500).json({ error: 'Something went wrong!' });
});

module.exports = router;