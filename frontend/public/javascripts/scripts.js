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

    
});

document.getElementById("info-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    const cwid_response = document.getElementById("cwid").value;
    const preferredName_response = document.getElementById("preferredName").value;
    const email_response = document.getElementById("email").value;
    const primaryMajor_response = document.getElementById("primaryMajor").value;
    var minor_response_raw = "N/A"
    if (document.getElementById("minor") != null){
        minor_response_raw = document.getElementById("minor").value;
    }
    const minor_response = minor_response_raw;
    const about_response = document.getElementById("about").value;
    // const interests_response = document.getElementById("interests").value;
    //const interests_response = document.getElementsByName("interests");
    const selectElement = document.getElementById('interests');
    const interests_response_raw = Array.from(selectElement.options)
                                .filter(option => option.selected)
                                .map(option => option.value);
    const interests_response = interests_response_raw.join(",");

    console.log(interests_response);

    try {
        const response = await fetch("http://localhost:8000/api/interest_form/add_interest_form/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            credentials: "include", // include cookies in the request
            body: JSON.stringify({
                cwid: cwid_response,
                preferredName: preferredName_response,
                email: email_response,
                primaryMajor: primaryMajor_response,
                minor: minor_response,
                about: about_response,
                interests: interests_response,
            }),
        });
        
        if (response.ok) {
            // alert("Interest Form added successfully!");
            // modal.style.display = "none";
            
            // Check if we're on a mentor path
            if (window.location.pathname.startsWith('/mentor')) {
                window.location.replace("http://localhost:3000/mentor/getting-started");
            } else {
                window.location.replace("http://localhost:3000/student");
            }
        } else {
            const err = await response.json();
            alert("Error: " + (err.error || "Unknown error."));
        }
    } catch (error) {
        console.error("Error adding interest form:", error);
    }
  });