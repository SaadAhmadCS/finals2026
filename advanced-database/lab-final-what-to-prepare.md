# ADB Lab Final — What to Prepare (short version)

**Lab final: Tuesday 22 December 2026.**
Topics: the labs after the mids (**Lab 9, Lab 10, Lab 11, Lab 13**) plus **one lab from before the mids: Lab 7, Stored Procedures, Exception Handling and Triggers**.
Source: the BCS 6 A › Advance Database WhatsApp group. On 21 Dec the class admin forwarded "Before Mids 1 lab of Procedures is included" (5:33 PM) and then these five manuals (9:29 PM): ADB_Lab_7, Lab ADB 9, ADB Lab 10, ADB Lab 11, Lab 13_Manual. There is no separate syllabus PDF — these five labs are the syllabus.

> **Want to go manual by manual?** [lab-final-guide-by-lab.md](lab-final-guide-by-lab.md) follows the five PDFs in order (Lab 7, 9, 10, 11, 13): what each manual teaches, every task in it with a full answer and the output you should see, and how the exam could change it.

Learn the 6 topics below. For each one, be able to write the 2–3 things listed. Each has one example to copy-practise, and a link to the full worked answers in [lab-final-prep.md](lab-final-prep.md).

---

## 1. Stored procedures with error handling (Oracle APEX) — Lab 7
Be able to write:
- a procedure with `IN` parameters that inserts or updates a row,
- a check that stops bad input with `RAISE_APPLICATION_ERROR(-20001, 'message')`,
- an `EXCEPTION WHEN NO_DATA_FOUND` block, and how to run it with `BEGIN ... END;`.

```sql
CREATE OR REPLACE PROCEDURE increase_salary (p_emp_id IN NUMBER, p_pct IN NUMBER) AS
BEGIN
  IF p_pct < 0 OR p_pct > 20 THEN
    RAISE_APPLICATION_ERROR(-20001, 'Percentage must be between 0 and 20.');
  END IF;
  UPDATE employee SET salary = salary + salary * p_pct / 100 WHERE emp_id = p_emp_id;
  IF SQL%ROWCOUNT = 0 THEN
    RAISE_APPLICATION_ERROR(-20002, 'Employee not found.');
  END IF;
END;
/
BEGIN increase_salary(1, 10); END;
/
```
Full practice: [section 9.2](lab-final-prep.md#92-stored-procedures--exceptions-lab-7) (all 4 Task Set 1 procedures solved).

## 1b. Triggers (Oracle APEX) — same Lab 7
Lab 7's manual also has triggers, so they're in scope. Be able to write:
- a `BEFORE INSERT OR UPDATE ... FOR EACH ROW` trigger that blocks bad data using `:NEW`,
- an audit trigger that copies `:OLD` / `:NEW` values into an audit table,
- `ALTER TRIGGER name DISABLE;` / `ENABLE;` and `DROP TRIGGER name;`.

```sql
CREATE OR REPLACE TRIGGER trg_salary_nonnegative
BEFORE INSERT OR UPDATE OF salary ON employee
FOR EACH ROW
BEGIN
  IF :NEW.salary < 0 THEN
    RAISE_APPLICATION_ERROR(-20011, 'Salary cannot be negative.');
  END IF;
END;
/
```
Full practice: [section 9.3](lab-final-prep.md#93-triggers-lab-7) (all 5 trigger tasks solved: negative salary, salary audit, lock course number, patient delete audit, credit hours 1–6).

## 2. SQL tables → MongoDB documents (Hackolade) — Labs 9 and 13
Be able to:
- turn related SQL tables into one MongoDB document (customer and address as **nested objects**, order items as an **array**),
- say when to **embed** (small, read together) and when to **reference** (big, shared, grows forever),
- write a `$jsonSchema` validator, and know the Hackolade steps (New Model → add fields → Forward-Engineering → JSON Schema; Reverse-Engineering → JSON file).

```json
{ "order_id": 1001, "order_date": "2026-12-20",
  "customer": { "customer_id": 10, "name": "Ali" },
  "address":  { "city": "Wah Cantt", "zip": "47040" },
  "items": [ { "product_id": 101, "name": "Laptop", "price": 150000, "quantity": 1 } ] }
```
Full practice: [section 7a, Lab 9 / 13](lab-final-prep.md#7a-post-mid-labs-from-the-portal-lab-9--lab-13-hackolade-and-lab-11-optimization--patterns) (e-commerce, hospital, university, library — all solved).

## 3. SQL → NoSQL design with indexes — Lab 10
Be able to:
- map Table → Collection, Row → Document, Column → Field, Primary key → `_id`, Foreign key → reference, JOIN → embed or reference,
- create the main index types: single, compound, multikey (array), text, unique, sparse, TTL,
- check an index is used with `.explain("executionStats")` (look for **IXSCAN**, not COLLSCAN).

```js
db.transactions.createIndex({ account_no: 1, date: -1 })        // compound
db.products.createIndex({ name: "text" })                        // text search
db.readings.createIndex({ timestamp: 1 }, { expireAfterSeconds: 604800 })  // TTL
db.transactions.find({ amount: { $gt: 10000 } }).explain("executionStats")
```
Full practice: [section 7](lab-final-prep.md#7-data-modelling-and-indexes-lab-10) (banking, e-commerce, healthcare case studies solved).

## 4. Query optimization and index order — Lab 11
Be able to:
- read `explain()`: COLLSCAN (bad), IXSCAN (good), FETCH, SORT (in-memory sort, avoid),
- put compound index fields in the right order: **Equality → Sort → Range**,
- explain why a query is still slow (range field before the sort field → SORT stage).

```js
// Lahore trips in May, most expensive first
db.trips.createIndex({ city: 1, fare: -1, tripDate: 1 })   // equality, sort, range
db.trips.find({ city: "Lahore", tripDate: { $gte: ISODate("2026-05-01"), $lte: ISODate("2026-05-31") } })
        .sort({ fare: -1 }).explain("executionStats")
```
Full practice: [section 7a, Lab 11](lab-final-prep.md#lab-11--query-optimization-access-paths-bucket--subset-patterns) (8 tasks solved).

## 5. Bucket and subset patterns — Lab 11
Be able to:
- **Bucket:** group many small readings into one document per hour/day/month (IoT, transactions, logistics),
- **Subset:** keep only the often-used fields in the main document and move big arrays (comments, reviews, history) to another collection.

```js
// Bucket: one document per device per hour
{ device_id: "D17", hour: ISODate("2026-12-21T10:00:00Z"), readings: [ { t: ISODate("2026-12-21T10:00:01Z"), value: 23.4 } ], count: 1 }
// Subset: light main document + separate details
{ courseId: "C101", title: "DBMS", instructor: "Dr Ahmed" }
{ courseId: "C101", reviews: [ ... ], videos: [ ... ] }
```
Full practice: [section 7a, Lab 11 tasks 2, 3, 5, 8](lab-final-prep.md#lab-11--query-optimization-access-paths-bucket--subset-patterns).

---

## Every task in the 5 lab PDFs → where its answer is
| PDF | Task | Answer (in lab-final-prep.md) |
|---|---|---|
| Lab 7 | Solved examples 1–10 (malaria patients, pocket money, distinction, add_employee, delete by gender, divide, salary triggers, course audit, compound trigger) | [9.2](lab-final-prep.md#92-stored-procedures--exceptions-lab-7) and [9.3](lab-final-prep.md#93-triggers-lab-7) |
| Lab 7 | Task Set 1: 1 add_doctor · 2 show patient · 3 count by diagnosis · 4 increase salary 0–20% | [9.2 → Task Set 1](lab-final-prep.md#92-stored-procedures--exceptions-lab-7) |
| Lab 7 | Task 2: 5 negative salary · 6 salary audit · 7 lock course number · 8 patient delete audit · 9 credit hours 1–6 | [9.3 → Task 2](lab-final-prep.md#93-triggers-lab-7) |
| Lab 9 | Scenario 1 Q1 SQL model (6 tables, 5 relationships) | [SQL DDL](lab-final-prep.md#code-for-every-remaining-task-labs-9-10-13) |
| Lab 9 | Scenario 1 Q2 Orders document · Q3 mapping · Q4 visualize · Q5 forward-engineer JSON Schema · Q6 reverse-engineer JSON | [Lab 9 / 13 → Scenario 1](lab-final-prep.md#lab-9--13--relational--document-model-in-hackolade) |
| Lab 9 | Scenario 2 Tasks 1–6 (appointments, doctor schedule, prescriptions, lab reports, billing, departments) | decisions: [Scenario 2 table](lab-final-prep.md#lab-9--13--relational--document-model-in-hackolade); documents: [sample documents](lab-final-prep.md#code-for-every-remaining-task-labs-9-10-13) |
| Lab 9 | Scenario 2 Task 7 reverse engineering · Task 8 JSON Schema | [Scenario 2](lab-final-prep.md#lab-9--13--relational--document-model-in-hackolade) + `hospital_export` in [sample documents](lab-final-prep.md#code-for-every-remaining-task-labs-9-10-13) |
| Lab 10 | Task 1 Banking (collections, embed vs reference, 4+ indexes, >10,000 query, last 10, explain) | [Lab 10 tasks](lab-final-prep.md#lab-10-tasks--model-answers) + customer/transactions documents in [sample documents](lab-final-prep.md#code-for-every-remaining-task-labs-9-10-13) |
| Lab 10 | Task 2 E-commerce (schema, text/compound/multikey indexes, keyword/price/history queries, trade-offs) | [Lab 10 tasks](lab-final-prep.md#lab-10-tasks--model-answers) + documents in [sample documents](lab-final-prep.md#code-for-every-remaining-task-labs-9-10-13) |
| Lab 10 | Task 3 Healthcare (records + time-series, TTL, compound patient_id+timestamp, latest/abnormal readings) | [Lab 10 tasks](lab-final-prep.md#lab-10-tasks--model-answers) + documents in [sample documents](lab-final-prep.md#code-for-every-remaining-task-labs-9-10-13) |
| Lab 11 | Worked case studies (university, e-commerce, hospital, banking bucket, course subset) | [Lab 11](lab-final-prep.md#lab-11--query-optimization-access-paths-bucket--subset-patterns) |
| Lab 11 | Tasks 1–8 (trips index, social subset, IoT bucket, food delivery index, HR subset, news index, slow price/rating query, logistics bucket) | [Lab 11 → tasks 1–8](lab-final-prep.md#lab-11--query-optimization-access-paths-bucket--subset-patterns) |
| Lab 13 | Solved Q1–Q6 and hospital Tasks 1–8 (same as Lab 9) | same rows as Lab 9 above |
| Lab 13 | New Task 1 University SQL → document | SQL DDL in [code](lab-final-prep.md#code-for-every-remaining-task-labs-9-10-13); document + mapping in [Lab 13 new tasks](lab-final-prep.md#lab-9--13--relational--document-model-in-hackolade) |
| Lab 13 | New Task 2 Courses ↔ Instructors embed vs reference · Task 3 library reverse engineering · Task 4 validation + 5 test documents | [Lab 13 new tasks](lab-final-prep.md#lab-9--13--relational--document-model-in-hackolade) |

---

## Order to study in the time left
1. **Procedures + triggers (1 hour):** write `increase_salary`, `add_doctor` and `show_patient` from memory, then the salary-audit and credit-hours triggers; check against sections 9.2 and 9.3.
2. **Index order + explain (45 min):** do Lab 11 tasks 1, 4, 6 and 7 on paper, then check.
3. **Bucket and subset (30 min):** do Lab 11 tasks 2 and 3.
4. **SQL → document + $jsonSchema (45 min):** do the e-commerce Orders document and its validator, then the Lab 13 university task.
5. **Lab 10 indexes (30 min):** create one of each index type and read one `explain()` output.
6. **Last 15 min:** the "Common mistakes" list in [section 10](lab-final-prep.md#10-common-mistakes-check-before-you-submit).

You can skip for now: Labs 1–5 as separate topics (basic `find`, aggregation, APEX basics, functions). You still use their syntax inside the tasks above.

After the lab: your group's project viva (if not done yet) — bring your laptop and be ready to show your collections, subset pattern, frequent queries and their indexes.
