const express = require('express');
const router = express.Router();
const fetch = require('node-fetch');

// Proxy middleware for API requests
router.all('*', async (req, res) => {
  try {
    // Get the path after /api
    const path = req.originalUrl;
    
    // Forward the request to the backend
    const backendUrl = `https://backend:8000${path}`;
    //const backendUrl = `http://backend:8000${path}`;
    
    // Create options for the fetch request
    const options = {
      method: req.method,
      headers: {
        'Content-Type': 'application/json',
        cookie: req.headers.cookie || ''
      },
      credentials: 'include'
    };
    
    // Add body for POST, PUT, PATCH requests
    if (['POST', 'PUT', 'PATCH'].includes(req.method)) {
      options.body = JSON.stringify(req.body);
    }
    
    // Forward the request to the backend
    const response = await fetch(backendUrl, options);
    
    // Get the response data
    const data = await response.json();
    
    // Send the response back to the client
    res.status(response.status).json(data);
  } catch (error) {
    console.error('API proxy error:', error);
    res.status(500).json({ error: 'Internal server error' });
  }
});

module.exports = router; 