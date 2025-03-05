// api.js
export async function fetchStudents() {
    try {
        const response = await fetch('http://localhost:8000/api/students/', {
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
        const response = await fetch(`http://localhost:8000/api/student/${studentId}/mentor/`, {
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
        const response = await fetch('http://localhost:8000/api/mentors/', {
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

export async function updateMentorNotes(studentId, mentorNotes) {
    try {
        const response = await fetch(`http://localhost:8000/api/student/${studentId}/update_mentor_notes/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            credentials: 'include', // Include cookies for session-based auth
            body: JSON.stringify({
                mentor_notes: mentorNotes
            })
        });

        if (!response.ok) {
            throw new Error('Failed to update mentor notes: ' + response.statusText);
        }

        return await response.json();
    } catch (error) {
        console.error('Error updating mentor notes:', error);
        throw error;
    }
}

