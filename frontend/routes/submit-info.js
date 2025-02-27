var express = require('express');
const router = express.Router();

router.post('/', async (req, res) => {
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