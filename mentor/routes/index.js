var express = require('express');
var router = express.Router();
var fetch = require('node-fetch');

/* GET home page. */
router.get('/', async function(req, res, next) {
  try {
    // Fetch data from your Django backend API
    const response = await fetch('http://backend:8000/api/students/'); // Use service name "backend" in Docker
    const students = await response.json();

    // Pass the student data to the EJS template
    res.render('index', { title: 'Student List', students: students });
  } catch (error) {
    console.error('Error fetching students:', error);
    res.render('index', { title: 'Student List', students: [] });
  }
});

module.exports = router;
