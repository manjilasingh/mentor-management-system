var express = require('express');
var router = express.Router();
const fetch = require('node-fetch');

/* GET home page. */
router.get('/', function(req, res, next) {
  res.render('index', { title: 'Express' });
});

router.get('/getting-started', function(req, res, next) {
  res.render('getting-started'); // Ensure 'getting-started.ejs' exists in your views
});

router.get('/mentor-directory', function(req, res, next) {
//   const mentors = [
//    { 
//       photo: 'https://eng.ua.edu/wp-content/uploads/2024/08/2408037_MW_004_sinan_al-ani-e1726175673440.jpg',
//       name: 'Dr. Sinan Al-Ani',
//       title: 'Assistant Professor',
//       researchAreas: ['Computer Privacy', 'Computer Security', 'Machine Learning'],
//       office: '3030 Cyber Hall',
//       phone: '(205) 348-1663',
//       email: 'sinan@example.com'
//   },
//   {
//       photo: 'https://eng.ua.edu/wp-content/uploads/2022/08/2209032_BH_078_Ahmad_Alsharif-e1666621818169.jpg',
//       name: 'Dr. Ahmad Alsharif',
//       title: 'Assistant Professor',
//       researchAreas: ['Applied Cryptography', 'Security and Privacy', 'Trustworthy Computing'],
//       office: '3016 Cyber Hall',
//       phone: 'N/A',
//       email: 'ahmad@example.com'
//   },
//   {
//       photo: 'https://eng.ua.edu/wp-content/uploads/2020/01/Anderson_Monica-800x1000-1-e1710267076983.jpg',
//       name: 'Dr. Monica Anderson',
//       title: 'Associate Professor',
//       researchAreas: ['Robotics'],
//       office: '3059 Cyber Hall',
//       phone: '(205) 348-1667',
//       email: 'monica@example.com'
//   },
//   {
//     photo: 'https://eng.ua.edu/wp-content/uploads/2020/01/2209032_BH_149_Travis_Atkison-e1670424911702.jpg',
//     name: 'Dr. Travis Atkison',
//     title: 'Associate Professor',
//     researchAreas: ['Computer Security', 'Machine Learning', 'Software Engineering'],
//     office: '3057 Cyber Hall',
//     phone: '(205) 348-4740',
//     email: 'travis@example.com'
//   },
//   {
//       photo: 'https://eng.ua.edu/wp-content/uploads/2021/09/2209032_BH_117_Purushotham_Bangalore-e1666793083411.jpg',
//       name: 'Dr. Purushotham Bangalore',
//       title: 'James R. Cudworth Professor',
//       researchAreas: ['Domain-Specific Languages', 'High-Performance Computing', 'Scientific Computing'],
//       office: '3015 Cyber Hall',
//       phone: '(205) 348-2979',
//       email: 'purushotham@example.com'
//   },
//   {
//       photo: 'https://eng.ua.edu/wp-content/uploads/2020/01/jeff_website3-800x1000-1-e1710267558228.jpg',
//       name: 'Dr. Jeffrey Carver',
//       title: 'James R. Cudworth Professor, Graduate Program Director',
//       researchAreas: ['Computer Security', 'Software Engineering'],
//       office: '2113 Cyber Hall',
//       phone: '(205) 348-9829',
//       email: 'jeffrey@example.com'
//   },
//   {
//       photo: 'https://eng.ua.edu/wp-content/uploads/2020/01/Cordes-David-800x1000-1.jpg',
//       name: 'Dr. David Cordes',
//       title: 'Professor Emeritus',
//       researchAreas: [],
//       office: 'N/A',
//       phone: 'N/A',
//       email: 'david@example.com'
//   },
//   {
//       photo: 'https://eng.ua.edu/wp-content/uploads/2020/01/1708052_MW_049_chris_crawford-800x1000-1.jpg',
//       name: 'Dr. Chris S. Crawford',
//       title: 'Associate Professor',
//       researchAreas: ['Human-Centered Computing'],
//       office: '3009 Cyber Hall',
//       phone: '(205) 348-6378',
//       email: 'chris@example.com'
//   },
//   {
//       photo: 'https://eng.ua.edu/wp-content/uploads/2020/02/Dixon-Brandon-1-800x1000-1.jpg',
//       name: 'Dr. Brandon Dixon',
//       title: 'Associate Professor',
//       researchAreas: ['Computer Security', 'Computer Theory', 'Software Engineering'],
//       office: '2108 Cyber',
//       phone: '(205) 348-0597',
//       email: 'brandon@example.com'
//   },
//     // Add other mentors here...
// ];
  //res.render('mentor-directory',{mentors}); 
  res.render('mentor-directory');
});
router.get('/meet-my-mentor', function(req, res, next) {
  res.render('meet-my-mentor'); 
});
router.get('/info-form', function(req, res, next) {
  res.render('info-form'); 
});
router.get('/log-meeting', function(req, res, next) {
  res.render('log-meeting'); 
});

router.get('/welcome', (req, res) => {
  res.render('welcome');
});

router.get('/logout', (req, res) => {
  res.render('logout');
});
router.post('/send-otp', async (req, res) => {
  const { email } = req.body;

  // Forward the request to Django backend
  try {
      const response = await fetch('http://localhost:8000/authapp/generate-otp/', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ email })
      });

      const data = await response.json();
      if (response.ok) {
          res.json({ message: 'OTP sent successfully' });
      } else {
          res.status(400).json(data);
      }
  } catch (error) {
      res.status(500).json({ error: 'Server error' });
  }
});

router.post('/verify-otp', async (req, res) => {
  const { email, otp } = req.body;

  // Verify OTP via Django backend
  try {
      const response = await fetch('http://localhost:8000/authapp/verify-otp/', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ email, otp })
      });

      const data = await response.json();
      if (response.ok) {
          req.session.user = { email };  // Store Crimson email in session
          res.json({ message: 'Login successful' });
      } else {
          res.status(400).json(data);
      }
  } catch (error) {
      res.status(500).json({ error: 'Server error' });
  }
});

router.post('/submit-info', async (req, res) => {
  const { form } = req.body;
  console.log("hello?")
  console.log({form});

  // Forward the request to Django backend
  try {
      const response = await fetch('http://localhost:8000/api/interest_form/add_interest_form/', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          //body: JSON.stringify({ form })
          body: { form }
      });

      const data = await response.json();
      if (response.ok) {
          res.json({ message: 'Interest form data sent successfully' });
      } else {
          res.status(400).json(data);
      }
  } catch (error) {
      res.status(500).json({ error: 'Server error' });
  }

});
module.exports = router;