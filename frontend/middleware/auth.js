const fetch = require('node-fetch');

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
      // Use backend service name instead of localhost for container communication
      const backendUrl = 'http://backend:8000/authapp/debug-session/';
      
      const response = await fetch(backendUrl, {
        headers: {
          cookie: req.headers.cookie || ''
        },
        credentials: 'include',
        // Add a timeout to prevent hanging requests
        timeout: 3000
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
 * Middleware to check the user's role and redirect accordingly
 * - Students: Allow access to student pages
 * - Mentors: Redirect to mentor dashboard (not implemented yet)
 * - Unauthorized: Show error message
 */
const checkUserRole = async (req, res, next) => {
  try {
    // Skip role check for public paths and authentication-related paths
    const publicPaths = [
      '/login',
      '/logout',
      '/stylesheets',
      '/javascripts',
      '/images',
      '/favicon.ico',
      '/unauthorized'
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
    
    // Check user role with the backend
    try {
      // Use backend service name instead of localhost for container communication
      const backendUrl = 'http://backend:8000/authapp/api/check-user-role/';
      
      const response = await fetch(backendUrl, {
        headers: {
          cookie: req.headers.cookie || ''
        },
        credentials: 'include',
        timeout: 3000
      });
      
      if (response.ok) {
        const data = await response.json();
        
        // Store the user role in the request object for use in routes
        req.userRole = data.role;
        
        // Handle different roles
        if (data.role === 'student') {
          // Allow students to access student pages
          return next();
        } else if (data.role === 'mentor') {
          // For now, redirect mentors to a placeholder page
          // This will be replaced with actual mentor dashboard later
          if (!req.path.startsWith('/mentor-dashboard')) {
            return res.redirect('/mentor-dashboard');
          }
          return next();
        } else if (data.role === 'unauthorized') {
          // Redirect unauthorized users to an error page
          return res.redirect('/unauthorized?message=' + encodeURIComponent(data.message || 'Please contact Dr. Anderson'));
        }
      }
      
      // If we couldn't determine the role, redirect to login
      return res.redirect('/login');
      
    } catch (fetchError) {
      console.error('Error checking user role:', fetchError);
      // If there's an error checking the role, still allow access to public paths
      if (isPublicPath) {
        return next();
      }
      
      // For OAuth callback paths, allow access even if there's an error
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
    console.error('Role check middleware error:', error);
    return res.redirect('/login');
  }
};

module.exports = { requireAuth, checkUserRole }; 