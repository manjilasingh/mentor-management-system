var express = require('express');
var router = express.Router();

router.get('/', function(req, res, next) {
    res.render('meeting-log'); 
  });

module.exports = router;