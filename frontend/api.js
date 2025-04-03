// api.js
export async function fetchStudents() {
    try {
      //const response = await fetch('http://localhost:8000/api/students/', {
        const response = await fetch(`https://${process.env.IP}:8000/api/students/`, {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
            },
        });

        if (!response.ok) {
            throw new Error('Network response was not ok ' + response.statusText);
        }

        const students = await response.json();
        return students;
    } catch (error) {
        console.error('There was an error fetching students:', error);
    }
}

export async function fetchStudentMentor(studentId) {
    try {
        // Replace 'studentId' dynamically in the URL
      //const response = await fetch(`http://localhost:8000/api/student/${studentId}/mentor/`, {
        const response = await fetch(`https://${process.env.IP}:8000/api/student/${studentId}/mentor/`, {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
            },
        });

        if (!response.ok) {
            throw new Error('Failed to fetch mentor: ' + response.statusText);
        }

        // Parse the JSON response
        const mentorData = await response.json();
        return mentorData;
    } catch (error) {
        console.error('Error fetching student mentor:', error);
    }
}

export async function fetchMentors() {
    try {
      //const response = await fetch('http://localhost:8000/api/mentors/', {
        const response = await fetch(`https://${process.env.IP}:8000/api/mentors/`, {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
            },
        });

        if (!response.ok) {
            throw new Error('Network response was not ok ' + response.statusText);
        }

        const mentors = await response.json();
        return mentors;
    } catch (error) {
        console.error('There was an error fetching mentors:', error);
    }
}

export async function fetchStudentDetails(studentId) {
    try {
      //const response = await fetch(`http://localhost:8000/api/student/${studentId}/details/`, {
        const response = await fetch(`https://${process.env.IP}:8000/api/student/${studentId}/details/`, {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
            },
        });

        if (!response.ok) {
            throw new Error('Failed to fetch student details: ' + response.statusText);
        }

        return await response.json();
    } catch (error) {
        console.error('Error fetching student details:', error);
        throw error;
    }
}

export async function updateStudentDetails(studentId, studentDetails) {
    try {
      //const response = await fetch(`http://localhost:8000/api/student/${studentId}/details/`, {
        const response = await fetch(`https://${process.env.IP}:8000/api/student/${studentId}/details/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            credentials: 'include', // Include cookies for session-based auth
            body: JSON.stringify(studentDetails)
        });

        if (!response.ok) {
            throw new Error('Failed to update student details: ' + response.statusText);
        }

        return await response.json();
    } catch (error) {
        console.error('Error updating student details:', error);
        throw error;
    }
}

export async function fetchMeetingLogs(mentorshipId) {
    try {
      //const response = await fetch(`http://localhost:8000/api/mentorship/${mentorshipId}/meetings/`, {
        const response = await fetch(`https://${process.env.IP}:8000/api/mentorship/${mentorshipId}/meetings/`, {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
            },
        });

        if (!response.ok) {
            throw new Error('Failed to fetch meeting logs: ' + response.statusText);
        }

        return await response.json();
    } catch (error) {
        console.error('Error fetching meeting logs:', error);
        throw error;
    }
}

export async function addMeetingLog(meetingData) {
    try {
      //const response = await fetch('http://localhost:8000/api/meeting/add/', {
        const response = await fetch(`https://${process.env.IP}:8000/api/meeting/add/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            credentials: 'include', // Include cookies for session-based auth
            body: JSON.stringify(meetingData)
        });

        if (!response.ok) {
            throw new Error('Failed to add meeting log: ' + response.statusText);
        }

        return await response.json();
    } catch (error) {
        console.error('Error adding meeting log:', error);
        throw error;
    }
}

export async function updateMeetingLog(meetingId, meetingData) {
    try {
      //const response = await fetch(`http://localhost:8000/api/meeting/${meetingId}/update/`, {
        const response = await fetch(`https://${process.env.IP}:8000/api/meeting/${meetingId}/update/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            credentials: 'include', // Include cookies for session-based auth
            body: JSON.stringify(meetingData)
        });

        if (!response.ok) {
            throw new Error('Failed to update meeting log: ' + response.statusText);
        }

        return await response.json();
    } catch (error) {
        console.error('Error updating meeting log:', error);
        throw error;
    }
}

