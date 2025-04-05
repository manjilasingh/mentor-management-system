var createError = require('http-errors');
var express = require('express');
var path = require('path');
var cookieParser = require('cookie-parser');
var logger = require('morgan');
var session = require('express-session');

var indexRouter = require('./routes/index');
var usersRouter = require('./routes/users');
const expressLayouts = require('express-ejs-layouts');
const helmet = require('helmet');
const { requireAuth, checkUserRole } = require('./middleware/auth');
const apiProxyRouter = require('./routes/api-proxy');

var app = express();

// view engine setup
app.set('views', path.join(__dirname, 'views'));
app.set('view engine', 'ejs');
app.use(expressLayouts);
app.set('layout', 'layouts/main');

app.use(helmet());

app.use(helmet.frameguard({ action: 'deny' }));
app.use(helmet.xssFilter());

app.use(
  helmet({
    contentSecurityPolicy: {
      directives: {
        defaultSrc: ["'self'"],  // Default: Only allow same-origin requests
        scriptSrc: [
          "'self'", 
          "'unsafe-inline'",  // Allow inline scripts
          "'unsafe-eval'",  // Allow eval (needed for some libraries)
          "https://cdn.jsdelivr.net", // Allow Bootstrap, jQuery, etc.
          "https://cdnjs.cloudflare.com", // Allow external CDNs
          "https://apis.google.com", // Example: Google APIs
          "https://cdn.startbootstrap.com/",
        ],
        styleSrc: [
          "'self'", 
          "'unsafe-inline'", // Allow inline styles
          "https://cdn.jsdelivr.net", 
          "https://cdnjs.cloudflare.com",
          "https://fonts.googleapis.com", // Allow Google Fonts
        ],
        imgSrc: ["'self'", "data:", "*"], // Allow all images & base64 images
        connectSrc: [
          "'self'", 
          "*", // Allow all API requests (e.g., Microsoft login, OAuth)
        ],
        fontSrc: [
          "'self'", 
          "https://fonts.gstatic.com", // Allow Google Fonts
          "https://cdn.jsdelivr.net", 
          "https://cdnjs.cloudflare.com",
          "data:",
        ],
        frameSrc: ["'self'", "*"], // Allow iframes (needed for OAuth)
        objectSrc: ["'none'"], // Blocks Flash/ActiveX (increase security)
      },
    },
  })
);

app.use(logger('dev'));
app.use(express.json());
app.use(express.urlencoded({ extended: false }));
app.use(cookieParser());
app.use(express.static(path.join(__dirname, 'public')));

// Add session support
app.use(session({
  secret: 'mentor-management-system-secret',
  resave: false,
  saveUninitialized: true,
  cookie: { 
    secure: false, // Set to true in production with HTTPS
    maxAge: 24 * 60 * 60 * 1000 // 24 hours
  }
}));

// Apply authentication middleware to all routes
app.use(requireAuth);

// Apply role check middleware after authentication
app.use(checkUserRole);

// Mount API proxy router
app.use('/api', apiProxyRouter);
app.use('/authapp', apiProxyRouter);

// Middleware to select the appropriate layout based on the URL
app.use((req, res, next) => {
  // Set the layout based on the URL path
  if (req.path.startsWith('/mentor')) {
    app.set('layout', 'layouts/mentor');
  } else {
    app.set('layout', 'layouts/main');
  }
  next();
});

// Mount routers
app.use('/', indexRouter);
app.use('/users', usersRouter);

// catch 404 and forward to error handler
app.use(function(req, res, next) {
  next(createError(404));
});

// error handler
app.use(function(err, req, res, next) {
  // set locals, only providing error in development
  res.locals.message = err.message;
  res.locals.error = req.app.get('env') === 'development' ? err : {};

  // render the error page
  res.status(err.status || 500);
  res.render('error');
});

module.exports = app;