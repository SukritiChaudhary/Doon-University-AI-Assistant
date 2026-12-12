-- ============================================================
-- PHASE 3A: VERIFIED UNIVERSITY INFORMATION
-- Sources: Official Doon University website, retrieved 2026-09-03
-- ============================================================

BEGIN TRANSACTION;

INSERT INTO information_sources (title, url, source_type, last_updated)
SELECT
    'Doon University Official Admissions Information',
    'https://doonuniversity.ac.in/admissions/admission_procedure',
    'Official University Website',
    '2026-09-03'
WHERE NOT EXISTS (
    SELECT 1
    FROM information_sources
    WHERE url = 'https://doonuniversity.ac.in/admissions/admission_procedure'
);

INSERT INTO information_sources (title, url, source_type, last_updated)
SELECT
    'Doon University Official Facilities Information',
    'https://www.doonuniversity.ac.in/index.php/facilities/guest_house',
    'Official University Website',
    '2026-09-03'
WHERE NOT EXISTS (
    SELECT 1
    FROM information_sources
    WHERE url = 'https://www.doonuniversity.ac.in/index.php/facilities/guest_house'
);

INSERT INTO information_sources (title, url, source_type, last_updated)
SELECT
    'Doon University Official Central Library Information',
    'https://www.doonuniversity.ac.in/library/about-us/about/',
    'Official University Website',
    '2026-09-03'
WHERE NOT EXISTS (
    SELECT 1
    FROM information_sources
    WHERE url = 'https://www.doonuniversity.ac.in/library/about-us/about/'
);

INSERT INTO information_sources (title, url, source_type, last_updated)
SELECT
    'Doon University Official Hostel and Sports Information',
    'https://www.doonuniversity.ac.in/index.php/facilities/hostel',
    'Official University Website',
    '2026-09-03'
WHERE NOT EXISTS (
    SELECT 1
    FROM information_sources
    WHERE url = 'https://www.doonuniversity.ac.in/index.php/facilities/hostel'
);

INSERT INTO information_sources (title, url, source_type, last_updated)
SELECT
    'Doon University Official Home Page',
    'https://www.doonuniversity.ac.in/',
    'Official University Website',
    '2026-09-03'
WHERE NOT EXISTS (
    SELECT 1
    FROM information_sources
    WHERE url = 'https://www.doonuniversity.ac.in/'
);

INSERT INTO university_info (category, title, information, source_id, last_updated)
SELECT
    'Admissions',
    'Admission Information',
    'For admission-related information, please refer to the official Doon University Admissions page. It provides links to eligibility criteria, rules for admission, the prospectus, fee-deposit information, online application options and sample papers.',
    id,
    '2026-09-03'
FROM information_sources
WHERE url = 'https://doonuniversity.ac.in/admissions/admission_procedure'
  AND NOT EXISTS (
      SELECT 1 FROM university_info WHERE title = 'Admission Information'
  )
ORDER BY id DESC
LIMIT 1;

INSERT INTO university_info (category, title, information, source_id, last_updated)
SELECT
    'Facilities',
    'University Facilities',
    'The official university facilities section lists Central Library, hostels, banking facilities, medical aid, sports, guest house, career counselling, training and placement cell, and disability support.',
    id,
    '2026-09-03'
FROM information_sources
WHERE url = 'https://www.doonuniversity.ac.in/index.php/facilities/guest_house'
  AND NOT EXISTS (
      SELECT 1 FROM university_info WHERE title = 'University Facilities'
  )
ORDER BY id DESC
LIMIT 1;

INSERT INTO university_info (category, title, information, source_id, last_updated)
SELECT
    'Library',
    'Central Library',
    'The Central Library of Doon University was established in 2009 to support teaching and learning. Its four sections are the Textbook Section, Periodical Section, Book Bank Section and Reference Section, with printed learning resources for the university community.',
    id,
    '2026-09-03'
FROM information_sources
WHERE url = 'https://www.doonuniversity.ac.in/library/about-us/about/'
  AND NOT EXISTS (
      SELECT 1 FROM university_info WHERE title = 'Central Library'
  )
ORDER BY id DESC
LIMIT 1;

INSERT INTO university_info (category, title, information, source_id, last_updated)
SELECT
    'Hostels',
    'Hostel Facilities',
    'Doon University describes itself as a fully residential university. It provides separate hostel accommodation for boys and girls, with Shiwalik Boys Hostel, Alaknanda Girls Hostel and Mandakini Girls Hostel listed on the official hostel page.',
    id,
    '2026-09-03'
FROM information_sources
WHERE url = 'https://www.doonuniversity.ac.in/index.php/facilities/hostel'
  AND NOT EXISTS (
      SELECT 1 FROM university_info WHERE title = 'Hostel Facilities'
  )
ORDER BY id DESC
LIMIT 1;

INSERT INTO university_info (category, title, information, source_id, last_updated)
SELECT
    'Sports',
    'Sports and Extracurricular Activities',
    'Doon University encourages students to participate in sports, games and extracurricular activities. The official hostel page states that the campus offers sports facilities and organizes literary, cultural, social and film-related events.',
    id,
    '2026-09-03'
FROM information_sources
WHERE url = 'https://www.doonuniversity.ac.in/index.php/facilities/hostel'
  AND NOT EXISTS (
      SELECT 1 FROM university_info WHERE title = 'Sports and Extracurricular Activities'
  )
ORDER BY id DESC
LIMIT 1;

INSERT INTO university_info (category, title, information, source_id, last_updated)
SELECT
    'Campus',
    'Campus Facilities',
    'Doon University describes itself as a unitary and residential university on the outskirts of Dehradun, with a scenic campus, state-of-the-art infrastructure, distinctive architecture and a conducive environment.',
    id,
    '2026-09-03'
FROM information_sources
WHERE url = 'https://www.doonuniversity.ac.in/'
  AND NOT EXISTS (
      SELECT 1 FROM university_info WHERE title = 'Campus Facilities'
  )
ORDER BY id DESC
LIMIT 1;

COMMIT;
