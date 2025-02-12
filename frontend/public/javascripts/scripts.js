window.addEventListener('DOMContentLoaded', event => {

    // Navbar shrink function
    var navbarShrink = function () {
        const navbarCollapsible = document.body.querySelector('#mainNav');
        // Check if we're on the landing page (index.ejs)
        const isLandingPage = document.body.classList.contains("landing-page")
        if (!navbarCollapsible) {
            return;
        }
        if (window.scrollY === 0 && isLandingPage) {
            navbarCollapsible.classList.remove('navbar-shrink')
        } else {
            navbarCollapsible.classList.add('navbar-shrink')
        }

    };

    // Shrink the navbar 
    navbarShrink();

    // Shrink the navbar when page is scrolled
    document.addEventListener('scroll', navbarShrink);

    // Activate Bootstrap scrollspy on the main nav element
    const mainNav = document.body.querySelector('#mainNav');
    if (mainNav) {
        new bootstrap.ScrollSpy(document.body, {
            target: '#mainNav',
            rootMargin: '0px 0px -40%',
        });
    };

    // Collapse responsive navbar when toggler is visible
    const navbarToggler = document.body.querySelector('.navbar-toggler');
    const responsiveNavItems = [].slice.call(
        document.querySelectorAll('#navbarResponsive .nav-link')
    );
    responsiveNavItems.map(function (responsiveNavItem) {
        responsiveNavItem.addEventListener('click', () => {
            if (window.getComputedStyle(navbarToggler).display !== 'none') {
                navbarToggler.click();
            }
        });
    });

    // Activate SimpleLightbox plugin for portfolio items
    new SimpleLightbox({
        elements: '#portfolio a.portfolio-box'
    });

    // Toggle Login/Logout Button
    const loginLogoutButton = document.getElementById('login-logout-button');
    if (loginLogoutButton) {
        const loggedInStudentId = localStorage.getItem('loggedInStudentId');

        if (loggedInStudentId) {
            // User is logged in
            loginLogoutButton.textContent = 'Logout';
            loginLogoutButton.href = '#';
            loginLogoutButton.onclick = () => {
                localStorage.removeItem('loggedInStudentId'); // Clear login state
                window.location.href = '/login'; // Redirect to login page
            };
        } else {
            // User is not logged in
            loginLogoutButton.textContent = 'Login';
            loginLogoutButton.href = '/login';
            loginLogoutButton.onclick = null; // Reset onclick behavior
        }
    }
});