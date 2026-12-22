# Advanced Database Systems (CSC316)

Start here: [exam guide, theory + lab, from zero](../advanced-database/EXAM-GUIDE.md). Full prep: [lab final prep](../advanced-database/lab-final-prep.md) and [theory final prep](../advanced-database/theory-final-prep.md). This page only lists dates and sources.

- **Teacher:** Samra Siddiqui. Theory + lab, 3 credits. Attendance 80% (theory) / 92% (lab).
- **Lab final:** Tuesday 22 Dec 2026 (CR in the Discussion & Study Group, 20 Dec). The teacher had said she would tell the class what is included; that wasn't readable in what synced.
- **ADB Assignment 4:** due 22 Dec 2026, 5:26 PM on the portal.
- **Theory final:** not announced yet.

## Materials

| Material | Where |
|---|---|
| Lecture 1–6, ADB Lecture 07, Lecture 8, 9, 10, 11 | Portal → Learning Resources |
| Lab 9, Lab 10, Lab 11, Lab 13 manuals (uploaded 21 Dec) | Portal → Learning Resources |
| CSC316_ADB_Syllabus_V3.1.pdf | Classmate Drive → Advance Database Systems |
| Lecture 1–13_ADB (senior set) | Classmate Drive → Advance Database Systems → Lectures |
| Lab-1 … Lab-10 (dated folders), Lab Mids | Classmate Drive → Advance Database Systems → Lab |
| Assignments, Project | Classmate Drive → Advance Database Systems |

## Class WhatsApp log ("Advance Database", 1–21 Dec 2026)

- 21 Dec (teacher, forwarded): "Before Mids 1 lab of Procedures is included" in the lab final.
- Project viva: groups 8 and 16 on Mon 21 Dec 10:30–11; all other groups on Tue 22 Dec in the lab, after the lab final. Bring laptops.
- 21 Dec: Assignment 4 (group assignment) uploaded on the portal.
- 9 Dec (teacher, forwarded): the project and presentation must include frequently accessed queries, indexes, database design, the schema subset pattern and collections; presentation slides: introduction, class diagram, functionalities, contributions.
- 1 Dec: class quiz on lecture slides 7 and 8. Assignment 3: upload on the portal and hand in a printed copy.

## Post-mid lab manuals on the portal (read 21 Dec 2026)

- **Lab 9 (Hackolade):** transforming relational schemas to NoSQL document models. E-commerce Q1–Q6 (SQL model → Orders document with nested customer and address and an items array → mapping → visualization → forward engineering to JSON Schema → reverse engineering from JSON) and hospital Tasks 1–8 (embed vs reference decisions, JSON Schema / MongoDB validation).
- **Lab 10:** SQL to NoSQL transformation with index optimization: index types (single, compound, multikey, text, geospatial, hashed), index properties (unique, sparse, TTL, partial), mapping rules (table→collection, row→document, PK→_id, FK→reference, JOIN→embedding or referencing).
- **Lab 11 (MongoDB):** query optimization and indexing: COLLSCAN, IXSCAN, FETCH, SORT stages; `explain("executionStats")` (winningPlan, rejectedPlans, executionTimeMillis, totalDocsExamined, totalKeysExamined); compound indexes for equality + sort; Bucket pattern; Subset pattern. Eight lab tasks (ride-hailing trips, social posts, IoT hourly buckets, food delivery, HR profiles, news articles, a slow range+sort query, logistics daily buckets).
- **Lab 13 (file titled "Lab 9 Solution Manual"):** full solutions to Lab 9, plus four new tasks: a university SQL→document transformation; embed vs reference for courses and instructors; reverse engineering a nested library-member JSON; schema constraints with five test documents.
- The lab final also includes one pre-mid lab: Procedures.

