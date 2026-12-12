-- ============================================================
-- DOON UNIVERSITY CHATBOT
-- PROGRAMME INFORMATION UPDATE
-- ACADEMIC YEAR: 2026-27
-- ============================================================

BEGIN TRANSACTION;


-- ============================================================
-- UG PROGRAMMES
-- ============================================================

UPDATE courses
SET
    duration = '4 Years [8 Semesters]',
    seats = 40,
    admission_mode = 'Entrance Test'
WHERE id = 11
AND name = 'B.Sc. (with research Biological Sciences)';


UPDATE courses
SET
    duration = '4 Years [8 Semesters]',
    seats = 50,
    admission_mode = 'Entrance Test'
WHERE id = 13
AND name = 'B.Sc in Applied Psychology (Hons/ with Research)';


UPDATE courses
SET
    duration = '4 Years [8 Semesters]',
    seats = 40,
    admission_mode = 'Entrance Test'
WHERE id = 22
AND name = 'B.Sc. (Hons/ with Research) Physics';


UPDATE courses
SET
    duration = '4 Years [8 Semesters]',
    seats = 40,
    admission_mode = 'Entrance Test'
WHERE id = 23
AND name = 'B.Sc. (Hons/ with Research) Chemistry';


UPDATE courses
SET
    duration = '4 Years [8 Semesters]',
    seats = 40,
    admission_mode = 'Entrance Test'
WHERE id = 24
AND name = 'B.Sc. (Hons/ with Research) Mathematics';


UPDATE courses
SET
    duration = '4 Years [8 Semesters]',
    seats = 40,
    admission_mode = 'Entrance Test'
WHERE id = 30
AND name = 'B.Sc. (Hons/ with Research) Computer Science';


UPDATE courses
SET
    duration = '4 Years',
    seats = 80,
    admission_mode = 'JEE Main Score'
WHERE id = 26
AND name = 'B.Tech. Computer Science & Engineering (Hons/ Hons with Research)';


-- ============================================================
-- CERTIFICATE PROGRAMMES
-- ============================================================

UPDATE courses
SET
    duration = '1 Year',
    seats = 100,
    eligibility = '10+2 level and other professionals/persons serving in Private/Government/Corporate Sector',
    admission_mode = 'Entrance test at concerned department level'
WHERE id = 72
AND name = 'Certificate Programme in Spanish';


UPDATE courses
SET
    duration = '1 Year',
    seats = 100,
    eligibility = '10+2 level and other professionals/persons serving in Private/Government/Corporate Sector',
    admission_mode = 'Entrance test at concerned department level'
WHERE id = 73
AND name = 'Certificate Programme in German';


UPDATE courses
SET
    duration = '1 Year',
    seats = 100,
    eligibility = '10+2 level and other professionals/persons serving in Private/Government/Corporate Sector',
    admission_mode = 'Entrance test at concerned department level'
WHERE id = 74
AND name = 'Certificate Programme in Chinese';


UPDATE courses
SET
    duration = '1 Year',
    seats = 100,
    eligibility = '10+2 level and other professionals/persons serving in Private/Government/Corporate Sector',
    admission_mode = 'Entrance test at concerned department level'
WHERE id = 75
AND name = 'Certificate Programme in Japanese';


UPDATE courses
SET
    duration = '1 Year',
    seats = 100,
    eligibility = '10+2 level and other professionals/persons serving in Private/Government/Corporate Sector',
    admission_mode = 'Entrance test at concerned department level'
WHERE id = 76
AND name = 'Certificate Programme in French';


UPDATE courses
SET
    duration = '1 Year',
    seats = 30,
    eligibility = 'For persons interested in learning Sanskrit',
    admission_mode = 'Direct application'
WHERE id = 77
AND name = 'संस्कृत भाषा में सर्टिफिकेट पाठ्यक्रम';


UPDATE courses
SET
    duration = '1 Year',
    seats = 20,
    eligibility = 'As per official university requirements',
    admission_mode = 'Merit'
WHERE id = 78
AND name = 'Certificate course in Garhwali Language';


UPDATE courses
SET
    duration = '1 Year',
    seats = 20,
    eligibility = 'As per official university requirements',
    admission_mode = 'Merit'
WHERE id = 79
AND name = 'Certificate course in Kumauni Language';


UPDATE courses
SET
    duration = '1 Year',
    seats = 20,
    eligibility = 'As per official university requirements',
    admission_mode = 'Merit'
WHERE id = 80
AND name = 'Certificate course in Jaunsari Language';


-- ============================================================
-- PhD PROGRAMMES
-- ============================================================

UPDATE courses
SET
    duration = 'Full Time',
    eligibility = 'As per UGC regulations',
    admission_mode = 'As per official university PhD admission notification'
WHERE level = 'PhD';


-- ============================================================
-- SAVE CHANGES
-- ============================================================

COMMIT;


-- ============================================================
-- VERIFY UPDATED DATA
-- ============================================================

SELECT
    id,
    name,
    level,
    duration,
    seats,
    eligibility,
    admission_mode
FROM courses
ORDER BY id;