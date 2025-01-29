CREATE TABLE students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(1000)
);

CREATE TABLE mentors (
    id SERIAL PRIMARY KEY,
    name VARCHAR(1000)
);

CREATE TABLE mentorships (
    id SERIAL PRIMARY KEY,
    student_id INT REFERENCES students(id),
    faculty_id INT REFERENCES mentors(id)
);

CREATE TABLE meeting (
    id SERIAL PRIMARY KEY,
    mentorship_id INT REFERENCES mentorships(id),
    meeting_date DATE,
    notes TEXT
);

INSERT INTO students (id, name) VALUES
(1, 'Andrew Hahn'),
(2, 'Bob Smith'),
(3, 'Charlie Brown'),
(4, 'Diana Prince'),
(5, 'Edward Elric');

INSERT INTO mentors (id, name) VALUES
(1, 'Dr. Gregory House'),
(2, 'Prof. Minerva McGonagall'),
(3, 'Dr. Emmett Brown'),
(4, 'Ms. Diana Ross'),
(5, 'Mr. Miyagi');

INSERT INTO mentorships (id, student_id, faculty_id) VALUES
(1, 1, 1),
(2, 2, 2),
(3, 3, 3),
(4, 4, 4),
(5, 5, 5);

INSERT INTO meeting (id, mentorship_id, meeting_date, notes) VALUES
(1, 1, '2025-01-01', 'Discussed career goals and academic progress.'),
(2, 2, '2025-01-02', 'Reviewed coursework and assignments.'),
(3, 3, '2025-01-03', 'Talked about research opportunities.'),
(4, 4, '2025-01-04', 'Explored extracurricular activities.'),
(5, 5, '2025-01-05', 'Provided guidance on time management.');
