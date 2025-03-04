CREATE TABLE students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(1000),
    email VARCHAR(255),
    cwid VARCHAR(8)
);

CREATE TABLE mentors (
    id SERIAL PRIMARY KEY,
    name VARCHAR(1000),
    photo VARCHAR(1000),
    title VARCHAR(1000),
    research_areas TEXT[],
    office VARCHAR(1000),
    office_hours TEXT,
    phone VARCHAR(15),
    email VARCHAR(255)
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

CREATE TABLE interest_form (
    id SERIAL PRIMARY KEY,
    mentorship_id INT REFERENCES mentorships(id),
    form_date DATE,
    cwid VARCHAR(8),
    preferred_name VARCHAR(1000),
    email VARCHAR(255),
    major VARCHAR(1000),
    minor VARCHAR(1000),
    notes_for_mentor TEXT,
    research_areas TEXT[],
    mentor_mtg_notes TEXT
);

INSERT INTO students (id, name, email, cwid) VALUES
(1, 'Andrew Hahn', 'ahahn1@crimson.ua.edu','12345678'),
(2, 'Bob Smith', 'bsmith@crimson.ua.edu', '17654321'),
(3, 'Charlie Brown', 'cbrown@crimson.ua.edu', '11223344'),
(4, 'Diana Prince', 'dprince@crimson.ua.edu', '12332211'),
(5, 'Edward Elric', 'eelricn@crimson.ua.edu', '1224376');



INSERT INTO mentors (id, name, photo, title, research_areas, office, office_hours, phone, email) VALUES
(1, 'Dr. Sinan Al-Ani', 'https://eng.ua.edu/wp-content/uploads/2024/08/2408037_MW_004_sinan_al-ani-e1726175673440.jpg', 'Assistant Professor', '{"Computer Privacy", "Computer Security", "Machine Learning"}', '3030 Cyber Hall', '2-4pm Tue/Thur', '(205) 348-1663', 'sanoman@ua.edu'),
(2, 'Dr. Ahmad Alsharif', 'https://eng.ua.edu/wp-content/uploads/2022/08/2209032_BH_078_Ahmad_Alsharif-e1666621818169.jpg', 'Assistant Professor', '{"Applied Cryptography", "Security and Privacy", "Trustworthy Computing"}', '3016 Cyber Hall', '2-4pm Tue/Thur', 'N/A', 'ahmad.alsharif@ua.edu'),
(3, 'Dr. Monica Anderson Herzog', 'https://eng.ua.edu/wp-content/uploads/2020/01/Anderson_Monica-800x1000-1-e1710267076983.jpg', 'Associate Professor', '{"Robotics"}', '3059 Cyber Hall', '2-4pm Tue/Thur', '(205) 348-1667', 'anderson@cs.ua.edu'),
(4, 'Dr. Travis Atkison', 'https://eng.ua.edu/wp-content/uploads/2020/01/2209032_BH_149_Travis_Atkison-e1670424911702.jpg', 'Associate Professor', '{"Computer Security", "Machine Learning", "Software Engineering"}', '3057 Cyber Hall', '2-4pm Tue/Thur', '(205) 348-4740', 'atkison@cs.ua.edu'),
(5, 'Dr. Purushotham Bangalore', 'https://eng.ua.edu/wp-content/uploads/2021/09/2209032_BH_117_Purushotham_Bangalore-e1666793083411.jpg', 'James R. Cudworth Professor', '{"Domain-Specific Languages", "High-Performance Computing", "Scientific Computing"}', '3015 Cyber Hall', '2-4pm Tue/Thur', '(205) 348-2979', 'pvbangalore@ua.edu'),
(6, 'Dr. Jeffrey Carver', 'https://eng.ua.edu/wp-content/uploads/2020/01/jeff_website3-800x1000-1-e1710267558228.jpg', 'James R. Cudworth Professor, Graduate Program Director', '{"Computer Security", "Software Engineering"}', '2113 Cyber Hall', '2-4pm Tue/Thur', '(205) 348-9829', 'carver@cs.ua.edu'),
(7, 'Dr. David Cordes', 'https://eng.ua.edu/wp-content/uploads/2020/01/Cordes-David-800x1000-1.jpg', 'Professor Emeritus', '{}', '3047 H M Comer Hall', 'N/A', '(205) 242-4383', 'cordes@retiree.ua.edu'),
(8, 'Dr. Chris S. Crawford', 'https://eng.ua.edu/wp-content/uploads/2020/01/1708052_MW_049_chris_crawford-800x1000-1.jpg', 'Associate Professor', '{"Human-Centered Computing"}', '3009 Cyber Hall', '2-4pm Tue/Thur', '(205) 348-6378', 'crawford@cs.ua.edu'),
(9, 'Dr. Brandon Dixon', 'https://eng.ua.edu/wp-content/uploads/2020/02/Dixon-Brandon-1-800x1000-1.jpg', 'Associate Professor', '{"Computer Security", "Computer Theory", "Software Engineering"}', '2108 Cyber Hall', '2-4pm Tue/Thur', '(205) 348-0597', 'dixon@cs.ua.edu');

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

INSERT INTO interest_form (id, mentorship_id, form_date, cwid, preferred_name, email, major, minor, notes_for_mentor, research_areas, mentor_mtg_notes) VALUES
(1, 1, '2025-01-01', '12345678', 'Andy', 'ahahn@crimson.ua.edu', 'Computer Science', '', 'I want to discuss career goals and academic progress.', '{"Computer Security", "Machine Learning", "Software Engineering"}',''),
(2, 2, '2025-01-01', '17654321', 'Bob', 'bsmith@crimson.ua.edu', 'Cybersecurity', 'Cyber Criminology', 'I need help with coursework and assignments.', '{"Applied Cryptography"}',''),
(3, 3, '2025-01-02', '11223344', 'Charlie', 'cbrown@crimson.ua.edu', 'Cybersecurity', '','I am interested in research.', '{"Computer Security"}',''),
(4, 4, '2025-01-03', '12332211', 'Diana', 'dprince@crimson.ua.edu', 'Computer Science', 'Mathematics','I want to find extracurricular activities.', '{"Computer Security", "Computer Theory", "Software Engineering"}',''),
(5, 5, '2025-01-04', '1224376', 'Edward', 'eelricn@crimson.ua.edu', 'Computer Science', 'Spanish','I am struggling to get my assignments done on time.', '{"Human-Centered Computing"}','');

--manual insertion in a sql init file like this one DOES NOT UPDATE TABLE COUNTERS!!! This must be done MANUALLY, like in this next line
SELECT setval('students_id_seq', (SELECT MAX(id) FROM students));
SELECT setval('mentors_id_seq', (SELECT MAX(id) FROM mentors));
SELECT setval('mentorships_id_seq', (SELECT MAX(id) FROM mentorships));
SELECT setval('meeting_id_seq', (SELECT MAX(id) FROM meeting));
SELECT setval('interest_form_id_seq', (SELECT MAX(id) FROM interest_form));