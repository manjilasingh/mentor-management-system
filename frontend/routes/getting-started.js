var express = require('express');
var router = express.Router();

router.get('/', function(req, res, next) {
    res.render('getting-started'); // Ensure 'getting-started.ejs' exists in your views
  });

module.exports = router;