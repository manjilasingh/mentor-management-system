const fetch = require('node-fetch');
const fs = require('fs');
const https = require('https');

// Read the self-signed certificate (make sure to mount or copy it in your Docker container)
const cert = fs.readFileSync('selfsigned.crt');  // The path should point to where the certificate is located

// Create an agent to pass the certificate in the request
const agent = new https.Agent({ ca: cert });

/**
 * Middleware to check if the user is authenticated
 * If not, redirects to the login page
 */
const requireAuth = async (req, res, next) => {
  try {
    // Define paths that should be accessible without authentication
    const publicPaths = [
      '/login',
      '/stylesheets',
      '/javascripts',
      '/images',
      '/favicon.ico'
    ];
    
    // Check if the current path starts with any of the public paths
    const isPublicPath = publicPaths.some(path => 
      req.path === path || req.path.startsWith(`${path}/`)
    );
    
    // Allow access to public paths without authentication
    if (isPublicPath) {
      return next();
    }
    
    // Check if this is an OAuth callback URL
    // This is crucial for handling the redirect from Microsoft OAuth
    if (req.path.includes('/microsoft/callback') || 
        req.query.code || 
        req.query.state || 
        req.query.session_state) {
      // Allow OAuth callbacks to proceed without authentication check
      return next();
    }
    
    // Check login status with the backend
    try {
      // Use backend service name instead of ${process.env.IP} for container communication
      const backendUrl = `https://backend:8000/authapp/debug-session/`;
      // Use backend service name instead of localhost for container communication
      //const backendUrl = 'http://backend:8000/authapp/debug-session/';
      
      const response = await fetch(backendUrl, {
        headers: {
          cookie: req.headers.cookie || ''
        },
        credentials: 'include',
        // Add a timeout to prevent hanging requests
        timeout: 3000,
        agent: agent

      });
      
      // If the request was successful and returned a session
      if (response.ok) {
        const data = await response.json();
        
        // If user has a valid session, allow access
        if (data.session) {
          return next();
        }
      }
      
      // If we get here, the user is not authenticated
      // Redirect to login page
      return res.redirect('/login');
      
    } catch (fetchError) {
      console.error('Error checking authentication status:', fetchError);
      
      // If there's an error checking auth status, still allow access to public paths
      if (isPublicPath) {
        return next();
      }
      
      // For OAuth callback paths, allow access even if there's an error
      // This prevents redirect loops during the OAuth flow
      if (req.path.includes('/microsoft/callback') || 
          req.query.code || 
          req.query.state || 
          req.query.session_state) {
        return next();
      }
      
      // For non-public paths, redirect to login page if there's an error
      return res.redirect('/login');
    }
  } catch (error) {
    console.error('Authentication middleware error:', error);
    // In case of any error, redirect to login page for non-public paths
    if (!publicPaths.some(path => req.path === path || req.path.startsWith(`${path}/`)) &&
        !(req.path.includes('/microsoft/callback') || 
          req.query.code || 
          req.query.state || 
          req.query.session_state)) {
      return res.redirect('/login');
    }
    return next();
  }
};

/**
 * Middleware to check the user's role and restrict access accordingly
 * - Students: Only allow access to student pages
 * - Mentors: Only allow access to mentor pages
 * - Unauthorized: Show error message
 */
const checkUserRole = async (req, res, next) => {
  try {
    // Define paths that should be accessible without role check
    const publicPaths = [
      '/login',
      '/logout',
      '/stylesheets',
      '/javascripts',
      '/images',
      '/favicon.ico'
    ];
    
    // Check if the current path starts with any of the public paths
    const isPublicPath = publicPaths.some(path => 
      req.path === path || req.path.startsWith(`${path}/`)
    );
    
    // Allow access to public paths without role check
    if (isPublicPath) {
      return next();
    }
    
    // Skip role check for OAuth callback URLs
    if (req.path.includes('/microsoft/callback') || 
        req.query.code || 
        req.query.state || 
        req.query.session_state) {
      return next();
    }
    
    // Check if the user is logged in
    const response = await fetch(`https://backend:8000/authapp/api/check-user-role/`, {
      headers: {
          cookie: req.headers.cookie || ''
        },
        credentials: 'include',
        // Add a timeout to prevent hanging requests
        timeout: 3000,
        agent: agent
    });

    if (!response.ok) {
      return res.redirect('/login');
    }
    
    /* const data = await response.json();
    
    // If the user is a mentor, redirect to mentor routes
    if (data.role === 'mentor') {
      // Check if they're already on a mentor route to avoid redirect loops
      if (!req.originalUrl.startsWith('/mentor')) {
        return res.redirect('/mentor/getting-started');
      }
      // If they're at the root mentor path, redirect to getting-started
      else if (req.originalUrl === '/mentor') {
        return res.redirect('/mentor/getting-started');
      }
    } 
    // If the user is a student, redirect to student routes
    else if (data.role === 'student') {
      // Check if they're already on a student route to avoid redirect loops
      if (!req.originalUrl.startsWith('/student')) {
        return res.redirect(`https://${process.env.IP}:3000/student/getting-started`);
      }
      // If they're at the root student path, redirect to getting-started
      else if (req.originalUrl === '/student') {
        return res.redirect('/student/getting-started');
      }
    } */
    // Check if the user's role and redirect accordingly

    const data = await response.json();
    
    // If the user is a mentor
    if (data.role === 'mentor') {
      // Only allow access to mentor routes, deny access to student routes
      if (req.path.startsWith('/student')) {
        return res.status(403).render('unauthorized', { 
          message: 'As a mentor, you do not have access to student pages.'
        });
      }
      
      // If they're at the root mentor path, redirect to getting-started
      if (req.originalUrl === '/mentor') {
        return res.redirect('/mentor/getting-started');
        //return res.redirect(`https://${process.env.IP}:3000/mentor/getting-started`);
      }
    } 
    // If the user is a student
    else if (data.role === 'student') {
      // Only allow access to student routes, deny access to mentor routes
      if (req.path.startsWith('/mentor')) {
        return res.status(403).render('unauthorized', { 
          message: 'As a student, you do not have access to mentor pages.'
        });
      }
      
      // If they're at the root student path, redirect to getting-started
      if (req.originalUrl === '/student') {
        return res.redirect('/student/getting-started');
        //return res.redirect(`https://${process.env.IP}:3000/student/getting-started`);
      }
    }
    // If unauthorized
    else if (data.role === 'unauthorized') {
      // Redirect to login page with unauthorized message
      return res.redirect('/login?error=unauthorized&message=Your%20email%20is%20not%20registered%20in%20our%20system.%20Please%20contact%20Dr.%20Anderson.');
    }
    
    next();
  } catch (error) {
    console.error('Error checking user role:', error);
    next();
  }
};

module.exports = { requireAuth, checkUserRole };

