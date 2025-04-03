let studentData = null;
document.getElementById("meeting-log").addEventListener("submit", async (e) => {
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
    const interest_summary_response_raw = Array.from(selectElement.options)
                                .filter(option => option.selected)
                                .map(option => option.value);
    const interest_summary_response = interest_summary_response_raw.join(",");

    console.log(interest_summary_response);

    try {
        const path = `https://${process.env.IP}:8000/api/meeting/add/`
        //const path = "http://localhost:8000/api/meeting/add/"
        const response = await fetch(path, {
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
                interests: interest_summary_response,
            }),
        });
        
        if (response.ok) {
            // alert("Interest Form added successfully!");
            // modal.style.display = "none";
            window.location.replace(`https://${process.env.IP}:3000/`);
            //window.location.replace("http://localhost:3000/");
        } else {
            const err = await response.json();
            alert("Error: " + (err.error || "Unknown error."));
        }
    } catch (error) {
        console.error("Error adding interest form:", error);
    }
  });

async function fetchStudentInfo() {
    try {
      //const roleResponse = await fetch('/authapp/api/check-user-role/', {
        const roleResponse = await fetch(`https://${process.env.IP}:8000/authapp/api/check-user-role/`, {
            credentials: 'include',  // Include cookies for session-based auth
        });

        if (!roleResponse.ok) {
            throw new Error('Failed to check user role.');
        }

        const data =  await roleResponse.json();

        if (data.role !== 'student'){
            throw new Error('User is not student');
        }

      //const detailsResponse = await fetch(`/api/student/${data.id}/details/`, {
        const detailsResponse = await fetch(`https://${process.env.IP}:8000/api/student/${data.id}/details/`, {
            credentials: 'include',  // Include cookies for session-based auth
        });
          
        if (!detailsResponse.ok) {
            throw new Error('Failed to fetch student details.');
        }
          
        return await detailsResponse.json();

    } catch (error) {
        console.error("Error loading student: ", error);
        return null;
    }
    
}

async function populateForm() {
    studentData = await fetchStudentInfo();

    document.getElementById('cwid').value = studentData.cwid;
    document.getElementById('preferredName').value = studentData.preferred_name;
    document.getElementById('email').value = studentData.email;
    document.getElementById('primaryMajor').value = studentData.major;
    document.getElementById('minor').value = studentData.minor;

}

populateForm();
