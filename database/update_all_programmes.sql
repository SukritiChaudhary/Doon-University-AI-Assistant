-- ============================================================
-- DOON UNIVERSITY
-- OFFICIAL 2026-27 PROGRAMME DATABASE UPDATE
-- ============================================================

BEGIN TRANSACTION;

-- ============================================================
-- UG PROGRAMMES
-- ============================================================

UPDATE courses SET
    duration = '4 Years [8 Semesters]',
    seats = 40,
    eligibility = '10+2 with Physics, Chemistry and Mathematics or Biology; minimum 50% marks (45% for SC/ST from Uttarakhand)',
    admission_mode = 'Entrance Test',
    fees = '17000 per semester',
    academic_year = '2026-27'
WHERE id = 11;

UPDATE courses SET
    duration = '4 Years [8 Semesters]',
    seats = 35,
    eligibility = '10+2 in any subject; minimum 50% marks (45% for SC/ST from Uttarakhand)',
    admission_mode = 'Entrance Test',
    fees = '37000 per semester',
    academic_year = '2026-27'
WHERE id = 12;

UPDATE courses SET
    duration = '4 Years [8 Semesters]',
    seats = 40,
    eligibility = '10+2 in any discipline; minimum 50% marks (45% for SC/ST from Uttarakhand)',
    admission_mode = 'Entrance Test',
    fees = '14000 per semester',
    academic_year = '2026-27'
WHERE id = 13;

UPDATE courses SET
    duration = '4 Years [8 Semesters]',
    seats = 50,
    eligibility = '10+2 in any subject; minimum 50% marks (45% for SC/ST from Uttarakhand)',
    admission_mode = 'Entrance Test',
    fees = '17000 per semester',
    academic_year = '2026-27'
WHERE id = 14;

UPDATE courses SET
    duration = '4 Years [8 Semesters]',
    seats = 30,
    eligibility = '10+2 in any subject; minimum 50% marks (45% for SC/ST from Uttarakhand)',
    admission_mode = 'Entrance Test',
    fees = '17000 per semester',
    academic_year = '2026-27'
WHERE id IN (15,16,17,18,19);

UPDATE courses SET
    duration = '4 Years [8 Semesters]',
    seats = 120,
    eligibility = '10+2 in any subject; minimum 50% marks (45% for SC/ST from Uttarakhand)',
    admission_mode = 'Entrance Test',
    fees = '37000 per semester',
    academic_year = '2026-27'
WHERE id = 20;

UPDATE courses SET
    duration = '4 Years [8 Semesters]',
    seats = 50,
    eligibility = '10+2 in any subject; minimum 50% marks (45% for SC/ST from Uttarakhand)',
    admission_mode = 'Entrance Test',
    fees = '37000 per semester',
    academic_year = '2026-27'
WHERE id = 21;

UPDATE courses SET
    duration = '4 Years [8 Semesters]',
    seats = 40,
    eligibility = '10+2 with Physics, Chemistry and Mathematics or Biology; minimum 50% marks (45% for SC/ST from Uttarakhand)',
    admission_mode = 'Entrance Test',
    fees = '17000 per semester',
    academic_year = '2026-27'
WHERE id = 22;

UPDATE courses SET
    duration = '4 Years [8 Semesters]',
    seats = 40,
    eligibility = '10+2 with Physics, Chemistry and Mathematics or Biology; minimum 50% marks (45% for SC/ST from Uttarakhand)',
    admission_mode = 'Entrance Test',
    fees = '17000 per semester',
    academic_year = '2026-27'
WHERE id = 23;

UPDATE courses SET
    duration = '4 Years [8 Semesters]',
    seats = 40,
    eligibility = '10+2 with Physics, Chemistry and Mathematics; minimum 50% marks (45% for SC/ST from Uttarakhand)',
    admission_mode = 'Entrance Test',
    fees = '17000 per semester',
    academic_year = '2026-27'
WHERE id = 24;

UPDATE courses SET
    duration = '4 Years [8 Semesters]',
    seats = 50,
    eligibility = '10+2 in any subject; minimum 50% marks (45% for SC/ST from Uttarakhand)',
    admission_mode = 'Entrance Test',
    fees = '14000 per semester',
    academic_year = '2026-27'
WHERE id = 25;

UPDATE courses SET
    duration = '4 Years [8 Semesters]',
    seats = 80,
    eligibility = '10+2 with Physics and Mathematics; minimum 50% marks (45% for SC/ST from Uttarakhand)',
    admission_mode = 'JEE Main Score',
    fees = '50000 per semester',
    academic_year = '2026-27'
WHERE id = 26;

UPDATE courses SET
    duration = '4 Years [8 Semesters]',
    seats = 50,
    eligibility = '10+2 in any subject; minimum 50% marks (45% for SC/ST from Uttarakhand)',
    admission_mode = 'Entrance Test',
    fees = '17000 per semester',
    academic_year = '2026-27'
WHERE id = 27;

UPDATE courses SET
    duration = '4 Years [8 Semesters]',
    seats = 40,
    eligibility = '10+2 with Physics, Chemistry and Mathematics or Biology; minimum 50% marks (45% for SC/ST from Uttarakhand)',
    admission_mode = 'Entrance Test',
    fees = '14000 per semester',
    academic_year = '2026-27'
WHERE id = 28;

UPDATE courses SET
    duration = '4 Years [8 Semesters]',
    seats = 40,
    eligibility = '10+2 in any discipline; minimum 50% marks (45% for SC/ST from Uttarakhand)',
    admission_mode = 'Entrance Test',
    fees = '14000 per semester',
    academic_year = '2026-27'
WHERE id = 29;

UPDATE courses SET
    duration = '4 Years [8 Semesters]',
    seats = 40,
    eligibility = '10+2 with Physics and Mathematics; minimum 50% marks (45% for SC/ST from Uttarakhand)',
    admission_mode = 'JEE Main Score',
    fees = '17000 per semester',
    academic_year = '2026-27'
WHERE id = 30;


-- ============================================================
-- EXISTING 2-YEAR PG PROGRAMMES
-- ============================================================

UPDATE courses SET
    duration = '2 Years [4 Semesters]',
    seats = 20,
    eligibility = 'Graduation in basic or applied sciences from a recognized University',
    admission_mode = 'Entrance Test',
    fees = '20000 per semester',
    academic_year = '2026-27'
WHERE id = 32;

UPDATE courses SET
    duration = '2 Years [4 Semesters]',
    seats = 20,
    eligibility = 'Graduation in basic or applied sciences from a recognized University',
    admission_mode = 'Entrance Test',
    fees = '20000 per semester',
    academic_year = '2026-27'
WHERE id = 33;

UPDATE courses SET
    duration = '2 Years [4 Semesters]',
    seats = 15,
    eligibility = 'Graduate in Science with Physics as one of the subjects',
    admission_mode = 'Entrance Test',
    fees = '20000 per semester',
    academic_year = '2026-27'
WHERE id = 34;

UPDATE courses SET
    duration = '2 Years [4 Semesters]',
    seats = 15,
    eligibility = 'Graduate with Chemistry as one of the subjects',
    admission_mode = 'Entrance Test',
    fees = '20000 per semester',
    academic_year = '2026-27'
WHERE id = 35;

UPDATE courses SET
    duration = '2 Years [4 Semesters]',
    seats = 15,
    eligibility = 'Graduate with Mathematics as one of the subjects',
    admission_mode = 'Entrance Test',
    fees = '20000 per semester',
    academic_year = '2026-27'
WHERE id = 36;

UPDATE courses SET
    duration = '2 Years [4 Semesters]',
    seats = 20,
    eligibility = 'Graduate with Computer Science as one of the major/minor subjects',
    admission_mode = 'Entrance Test',
    fees = '20000 per semester',
    academic_year = '2026-27'
WHERE id = 37;

UPDATE courses SET
    duration = '2 Years [4 Semesters]',
    seats = 10,
    eligibility = 'B.Tech CSE/IT/ECE/EE/IN/ME or four-year B.Sc. with Computer Science as major/minor or MCA or relevant M.Sc.',
    admission_mode = 'Entrance Test',
    fees = '35000 per semester',
    academic_year = '2026-27'
WHERE id = 38;

UPDATE courses SET
    duration = '2 Years [4 Semesters]',
    seats = 60,
    eligibility = 'Graduation in any subject from a recognized university',
    admission_mode = 'MAT/CAT score followed by GD/PI',
    fees = '37000 per semester',
    academic_year = '2026-27'
WHERE id = 39;

UPDATE courses SET
    duration = '2 Years [4 Semesters]',
    seats = 10,
    eligibility = 'Graduate with relevant language as elective subject or diploma in the language',
    admission_mode = 'Entrance Test / PI',
    fees = '17000 per semester',
    academic_year = '2026-27'
WHERE id IN (40,52,53,54,55);

UPDATE courses SET
    duration = '2 Years [4 Semesters]',
    seats = 30,
    eligibility = 'Graduate in Arts, Social Sciences or Humanities with English as an elective subject',
    admission_mode = 'Entrance Test',
    fees = '17000 per semester',
    academic_year = '2026-27'
WHERE id = 41;

UPDATE courses SET
    duration = '2 Years [4 Semesters]',
    seats = 15,
    eligibility = 'Graduation in any discipline',
    admission_mode = 'Entrance Test',
    fees = '17000 per semester',
    academic_year = '2026-27'
WHERE id = 42;

UPDATE courses SET
    duration = '2 Years [4 Semesters]',
    seats = 20,
    eligibility = 'Graduation in any discipline',
    admission_mode = 'Entrance Test',
    fees = '17000 per semester',
    academic_year = '2026-27'
WHERE id = 43;

UPDATE courses SET
    duration = '2 Years [4 Semesters]',
    seats = 15,
    eligibility = 'Graduation (B.A. / B.Sc.)',
    admission_mode = 'Entrance Test',
    fees = '17000 per semester',
    academic_year = '2026-27'
WHERE id = 44;

UPDATE courses SET
    duration = '2 Years [4 Semesters]',
    seats = 20,
    eligibility = 'Graduation with at least 50% marks in social sciences/commerce/science',
    admission_mode = 'Entrance Test',
    fees = '17000 per semester',
    academic_year = '2026-27'
WHERE id = 45;

UPDATE courses SET
    duration = '2 Years [4 Semesters]',
    seats = 30,
    eligibility = 'Graduate in any subject',
    admission_mode = 'Entrance Test',
    fees = '25000 per semester',
    academic_year = '2026-27'
WHERE id = 46;

UPDATE courses SET
    duration = '2 Years [4 Semesters]',
    seats = 30,
    eligibility = 'Graduation (B.A./B.Sc.) with Geography or related discipline',
    admission_mode = 'Entrance Test',
    fees = '20000 per semester',
    academic_year = '2026-27'
WHERE id = 47;

UPDATE courses SET
    duration = '2 Years [4 Semesters]',
    seats = 20,
    eligibility = 'Graduation (B.Sc.) with Geology or related discipline',
    admission_mode = 'Entrance Test',
    fees = '20000 per semester',
    academic_year = '2026-27'
WHERE id = 48;

UPDATE courses SET
    duration = '2 Years [4 Semesters]',
    seats = 20,
    eligibility = 'Graduate in any stream of Arts, Social Sciences, Sciences or Humanities',
    admission_mode = 'Merit / PI',
    fees = '17000 per semester',
    academic_year = '2026-27'
WHERE id = 49;

UPDATE courses SET
    duration = '2 Years [4 Semesters]',
    seats = 20,
    eligibility = 'Graduation in basic or applied sciences',
    admission_mode = 'Entrance Test',
    fees = '20000 per semester',
    academic_year = '2026-27'
WHERE id = 50;

UPDATE courses SET
    duration = '2 Years [4 Semesters] (Weekend Program)',
    seats = 25,
    eligibility = 'Bachelor Degree and 3 years of managerial/entrepreneurial/professional experience after graduation',
    admission_mode = 'PI',
    fees = '25000 per semester',
    academic_year = '2026-27'
WHERE id = 51;

UPDATE courses SET
    duration = '2 Years [4 Semesters]',
    seats = 25,
    eligibility = 'Graduation in any discipline',
    admission_mode = 'Merit / PI',
    fees = '35000 per semester',
    academic_year = '2026-27'
WHERE id = 56;

UPDATE courses SET
    duration = '2 Years [4 Semesters]',
    seats = 20,
    eligibility = 'Graduation with at least 50% marks',
    admission_mode = 'Entrance Test',
    fees = '17000 per semester',
    academic_year = '2026-27'
WHERE id = 57;


-- ============================================================
-- PhD PROGRAMMES
-- ============================================================

UPDATE courses SET
    duration = 'Full Time',
    eligibility = 'As per UGC regulations',
    admission_mode = 'As per official university PhD admission notification',
    academic_year = '2026-27'
WHERE level = 'PhD';

UPDATE courses SET
    school = 'School of Physical Sciences'
WHERE id IN (58,62,64);

UPDATE courses SET
    school = 'School of Technology'
WHERE id = 59;

UPDATE courses SET
    school = 'School of Languages'
WHERE id IN (60,63,71);

UPDATE courses SET
    school = 'School of Management'
WHERE id = 61;

UPDATE courses SET
    school = 'School of Environment & Natural Resources'
WHERE id = 65;

UPDATE courses SET
    school = 'School of Media & Communication Studies'
WHERE id = 66;

UPDATE courses SET
    school = 'School of Social Sciences'
WHERE id IN (67,68);

UPDATE courses SET
    school = 'Nityanand Himalayan Research and Study Centre'
WHERE id IN (69,70);


-- ============================================================
-- CERTIFICATE PROGRAMMES
-- ============================================================

UPDATE courses SET
    duration = '1 Year',
    seats = 100,
    eligibility = '10+2 level and other professionals/persons serving in Private/Government/Corporate Sector',
    admission_mode = 'Entrance test at concerned department level',
    fees = '15000 total',
    academic_year = '2026-27'
WHERE id IN (72,73,74,75,76);

UPDATE courses SET
    duration = '1 Year',
    seats = 30,
    eligibility = 'For persons interested in learning Sanskrit',
    admission_mode = 'Direct application',
    fees = '15000 total',
    academic_year = '2026-27'
WHERE id = 77;

UPDATE courses SET
    duration = '1 Year',
    seats = 20,
    eligibility = 'As per official university requirements',
    admission_mode = 'Merit',
    fees = '15000 total',
    academic_year = '2026-27'
WHERE id IN (78,79,80);


-- ============================================================
-- ADD MISSING OFFICIAL 2026-27 PROGRAMMES
-- ============================================================

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.Des. (Master of Design)',
'Design',
'2 Years [4 Semesters]',
15,
'A Bachelor’s degree in Design, Architecture, Engineering, Technology, or Fine Arts with a minimum of 50% marks from a recognized university or institute in a relevant discipline.',
'Under graduation marks (40%) + Portfolio submission (40%) + Interview (20%)',
'37000 per semester',
'PG',
'School of Design',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses
    WHERE name = 'M.Des. (Master of Design)'
      AND duration = '2 Years [4 Semesters]'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.Des. (Master of Design) - 1 Year',
'Design',
'1 Year [2 Semesters]',
10,
'A four-year B.Des. degree (NEP) with a minimum CGPA of 6.5 (6.0 CGPA for SC/ST from Uttarakhand).',
'B.Des. marks (40%) + Portfolio submission (40%) + Interview (20%)',
'37000 per semester',
'PG',
'School of Design',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses
    WHERE name = 'M.Des. (Master of Design) - 1 Year'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.Sc. Material Science',
'Material Science',
'1 Year [2 Semesters]',
10,
'Four year graduation with Chemistry or Physics as major subject or B.Tech in Chemical Engineering degree',
'Merit / PI',
'30000 per semester',
'PG',
'School of Physical Sciences',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses
    WHERE name = 'M.Sc. Material Science'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.Sc. Economics',
'Economics',
'2 Years [4 Semesters]',
20,
'Graduation from a recognized University in social sciences/commerce/science',
'Entrance Test',
'17000 per semester',
'PG',
'School of Social Sciences',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses
    WHERE name = 'M.Sc. Economics'
      AND duration = '2 Years [4 Semesters]'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'Master of Library and Information Science (MLISc)',
'Library and Information Science',
'2 Years [4 Semesters]',
15,
'Graduation in any discipline',
'Merit / PI',
'14000 per semester',
'PG',
'School of Social Sciences',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses
    WHERE name = 'Master of Library and Information Science (MLISc)'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.Sc. Biological Sciences',
'Biological Sciences',
'2 Years [4 Semesters]',
15,
'Graduate with Biological Sciences/Life Sciences as one of the subjects',
'Entrance Test',
'20000 per semester',
'PG',
'School of Biological Sciences',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses
    WHERE name = 'M.Sc. Biological Sciences'
      AND duration = '2 Years [4 Semesters]'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'PG Diploma in GIS (Geographic Information System)',
'Geography',
'1 Year [2 Semesters]',
25,
'Graduation in any discipline',
'Merit / PI',
'25000 per semester',
'PG Diploma',
'Nityanand Himalayan Research and Study Centre',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses
    WHERE name = 'PG Diploma in GIS (Geographic Information System)'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'PhD or DPhil (German)',
'German',
'Full Time',
NULL,
'As per UGC regulations',
'As per official university PhD admission notification',
NULL,
'PhD',
'School of Languages',
'2026-27',
7
WHERE NOT EXISTS (
    SELECT 1 FROM courses
    WHERE name = 'PhD or DPhil (German)'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'PhD or DPhil (Japanese)',
'Japanese',
'Full Time',
NULL,
'As per UGC regulations',
'As per official university PhD admission notification',
NULL,
'PhD',
'School of Languages',
'2026-27',
7
WHERE NOT EXISTS (
    SELECT 1 FROM courses
    WHERE name = 'PhD or DPhil (Japanese)'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'PhD or DPhil (Design)',
'Design',
'Full Time',
NULL,
'Master’s degree with at least 55% marks (50% for reserved categories) in Design, Architecture, Engineering, Fine Arts or related disciplines OR 4-year Bachelor’s degree with minimum 75% marks in Design, Architecture, Engineering, Fine Arts or related disciplines.',
'As per official university PhD admission procedure',
NULL,
'PhD',
'School of Design',
'2026-27',
7
WHERE NOT EXISTS (
    SELECT 1 FROM courses
    WHERE name = 'PhD or DPhil (Design)'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'Diploma in Theatre Arts',
'Theatre',
'1 Year',
20,
'As per official university requirements',
'Merit',
NULL,
'Certificate',
'Nityanand Himalayan Research and Study Centre',
'2026-27',
8
WHERE NOT EXISTS (
    SELECT 1 FROM courses
    WHERE name = 'Diploma in Theatre Arts'
);


-- ============================================================
-- 1-YEAR PG PROGRAMMES
-- ============================================================

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.Sc. Physics - 1 Year',
'Physics',
'1 Year [2 Semesters]',
10,
'Four year graduation in Science from a recognized University with Physics as a major subject',
'Merit / PI',
'20000 per semester',
'PG',
'School of Physical Sciences',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses WHERE name = 'M.Sc. Physics - 1 Year'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.Sc. Mathematics - 1 Year',
'Mathematics',
'1 Year [2 Semesters]',
10,
'Four year graduation with Mathematics as major subject',
'Merit / PI',
'20000 per semester',
'PG',
'School of Physical Sciences',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses WHERE name = 'M.Sc. Mathematics - 1 Year'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.Sc. Chemistry - 1 Year',
'Chemistry',
'1 Year [2 Semesters]',
10,
'Four year graduation with Chemistry as major subject',
'Merit / PI',
'20000 per semester',
'PG',
'School of Physical Sciences',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses WHERE name = 'M.Sc. Chemistry - 1 Year'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.Sc. Computer Science - 1 Year',
'Computer Science',
'1 Year [2 Semesters]',
10,
'Four year graduation with Computer Science as major subject',
'Entrance Test',
'20000 per semester',
'PG',
'School of Technology',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses WHERE name = 'M.Sc. Computer Science - 1 Year'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.Sc. Environmental Science - 1 Year',
'Environmental Science',
'1 Year [2 Semesters]',
10,
'Four year graduation with major in Environmental Science',
'Merit / PI',
'20000 per semester',
'PG',
'School of Environment & Natural Resources',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses WHERE name = 'M.Sc. Environmental Science - 1 Year'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.Sc. Environmental Science (NRM) - 1 Year',
'Environmental Science - Natural Resource Management',
'1 Year [2 Semesters]',
10,
'Four year graduation in basic or applied sciences',
'Merit / PI',
'20000 per semester',
'PG',
'School of Environment & Natural Resources',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses WHERE name = 'M.Sc. Environmental Science (NRM) - 1 Year'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.A. Media & Communication Studies - 1 Year',
'Media and Communication Studies',
'1 Year [2 Semesters]',
10,
'Four year graduation with major in Media and Communication Studies',
'Merit / PI',
'17000 per semester',
'PG',
'School of Media & Communication Studies',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses WHERE name = 'M.A. Media & Communication Studies - 1 Year'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.A. English - 1 Year',
'English',
'1 Year [2 Semesters]',
10,
'Four year graduation with major in English',
'Merit / PI',
'17000 per semester',
'PG',
'School of Languages',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses WHERE name = 'M.A. English - 1 Year'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.A. Spanish - 1 Year',
'Spanish',
'1 Year [2 Semesters]',
10,
'Four year graduation with major in Spanish',
'Merit / PI',
'17000 per semester',
'PG',
'School of Languages',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses WHERE name = 'M.A. Spanish - 1 Year'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.A. German - 1 Year',
'German',
'1 Year [2 Semesters]',
10,
'Four year graduation with major in German',
'Merit / PI',
'17000 per semester',
'PG',
'School of Languages',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses WHERE name = 'M.A. German - 1 Year'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.A. Chinese - 1 Year',
'Chinese',
'1 Year [2 Semesters]',
10,
'Four year graduation with major in Chinese',
'Merit / PI',
'17000 per semester',
'PG',
'School of Languages',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses WHERE name = 'M.A. Chinese - 1 Year'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.A. Japanese - 1 Year',
'Japanese',
'1 Year [2 Semesters]',
10,
'Four year graduation with major in Japanese',
'Merit / PI',
'17000 per semester',
'PG',
'School of Languages',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses WHERE name = 'M.A. Japanese - 1 Year'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.A. French - 1 Year',
'French',
'1 Year [2 Semesters]',
10,
'Four year graduation with major in French',
'Merit / PI',
'17000 per semester',
'PG',
'School of Languages',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses WHERE name = 'M.A. French - 1 Year'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.A. Economics - 1 Year',
'Economics',
'1 Year [2 Semesters]',
10,
'Four year graduation with major in Economics',
'Merit / PI',
'17000 per semester',
'PG',
'School of Social Sciences',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses WHERE name = 'M.A. Economics - 1 Year'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.Sc. Economics - 1 Year',
'Economics',
'1 Year [2 Semesters]',
10,
'Four year graduation with Economics as major subject',
'Merit / PI',
'17000 per semester',
'PG',
'School of Social Sciences',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses WHERE name = 'M.Sc. Economics - 1 Year'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.Sc. Applied Psychology - 1 Year',
'Applied Psychology',
'1 Year [2 Semesters]',
10,
'Four year graduation with major in Psychology',
'Merit / PI',
'17000 per semester',
'PG',
'School of Social Sciences',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses WHERE name = 'M.Sc. Applied Psychology - 1 Year'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.A. Social Work - 1 Year',
'Social Work',
'1 Year [2 Semesters]',
10,
'Four year graduation with major in Social Work',
'Merit / PI',
'17000 per semester',
'PG',
'School of Social Sciences',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses WHERE name = 'M.A. Social Work - 1 Year'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.A./M.Sc. Anthropology - 1 Year',
'Anthropology',
'1 Year [2 Semesters]',
10,
'Four year graduation with major in Anthropology',
'Merit / PI',
'17000 per semester',
'PG',
'School of Social Sciences',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses WHERE name = 'M.A./M.Sc. Anthropology - 1 Year'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.A. Hindu Studies - 1 Year',
'Hindu Studies',
'1 Year [2 Semesters]',
10,
'Four year graduation in any discipline',
'Merit / PI',
'17000 per semester',
'PG',
'Centre for Hindu Studies',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses WHERE name = 'M.A. Hindu Studies - 1 Year'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'MLISc after BLib.Sc/BLISc',
'Library and Information Science',
'1 Year [2 Semesters]',
10,
'01-year Bachelor of Library and Information Science; eligible candidates enrolled directly to MLISc third semester',
'Merit / PI',
'14000 per semester',
'PG',
'School of Social Sciences',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses WHERE name = 'MLISc after BLib.Sc/BLISc'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.Sc. Geography - 1 Year',
'Geography',
'1 Year [2 Semesters]',
10,
'Four year graduation (B.A./B.Sc.) with Geography or related discipline',
'Merit / PI',
'20000 per semester',
'PG',
'Nityanand Himalayan Research and Study Centre',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses WHERE name = 'M.Sc. Geography - 1 Year'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.Sc. Geology - 1 Year',
'Geology',
'1 Year [2 Semesters]',
10,
'Four year graduation (B.Sc.) with Geology or related discipline',
'Merit / PI',
'20000 per semester',
'PG',
'Nityanand Himalayan Research and Study Centre',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses WHERE name = 'M.Sc. Geology - 1 Year'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.A. Theatre - 1 Year',
'Theatre',
'1 Year [2 Semesters]',
10,
'Four year graduation in any stream of Arts, Social Sciences, Sciences or Humanities',
'Merit / PI',
'17000 per semester',
'PG',
'Nityanand Himalayan Research and Study Centre',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses WHERE name = 'M.A. Theatre - 1 Year'
);

INSERT INTO courses
(name, department, duration, seats, eligibility, admission_mode, fees,
 level, school, academic_year, source_id)
SELECT
'M.Sc. Biological Sciences - 1 Year',
'Biological Sciences',
'1 Year [2 Semesters]',
10,
'Four year graduation with major in Biological Sciences/Life Sciences',
'Merit / PI',
'20000 per semester',
'PG',
'School of Biological Sciences',
'2026-27',
6
WHERE NOT EXISTS (
    SELECT 1 FROM courses WHERE name = 'M.Sc. Biological Sciences - 1 Year'
);


COMMIT;

-- ============================================================
-- END OF OFFICIAL 2026-27 UPDATE
-- ============================================================