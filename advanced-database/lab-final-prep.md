# Advanced Database Systems (CSC316) — Lab Final Prep

> **Lab by lab:** [lab-final-guide-by-lab.md](lab-final-guide-by-lab.md) follows the five lab-final PDFs one by one, with every task answered.
>
> **Short on time? Start with [lab-final-what-to-prepare.md](lab-final-what-to-prepare.md)** — the 5 lab-final topics, what to be able to write for each, one example each, and a study order. This long file has the full worked answers.

Lab final: **Tuesday 22 December 2026**. This file covers every lab that was taught this semester, with the exact syntax, solved examples, all the lab-manual tasks solved, a practice paper with expected outputs, and the mistakes that cost marks.

**What the labs covered (from the lab manuals in the shared Drive):**

| Lab | Topic | Tool |
|---|---|---|
| 1 | JSON, mongo shell basics, `find()` with comparison/logical operators, `updateOne/updateMany` | mongosh / Compass / OneCompiler |
| 2 | Queries: projection, sort, limit, skip, regex, arrays (`$all`, `$in`, `$size`), nested fields, `$exists` | mongosh / Compass |
| 3 | Aggregation pipeline: `$match`, `$group`, `$project`, `$sort`, `$limit`, `$skip`, `$unwind`, `$count`, `$addFields` | mongosh |
| 4 | Oracle APEX SQL Workshop: CREATE/INSERT/CRUD, concatenation, arithmetic, DESC, DISTINCT, q-quote, IN, BETWEEN | Oracle APEX |
| 5 | Functions: scalar functions, table functions (object type + collection type + `TABLE()`), SQL Server/MySQL versions | Oracle APEX (+ SQL Server) |
| 7/8 | Stored procedures, exception handling, triggers (`:OLD`/`:NEW`, audit tables, compound trigger) | Oracle APEX |
| 9 / 13 | Relational → document model transformation, forward/reverse engineering, JSON Schema validation | Hackolade + MongoDB |
| 10 | SQL → NoSQL transformation, embedding vs referencing, indexes, `.explain()` | mongosh |
| 11 | Query optimization (COLLSCAN/IXSCAN/FETCH/SORT), index field order, bucket and subset patterns | mongosh |

### Announcements in the class "BCS 6 A › Advance Database" WhatsApp group (read 21 Dec 2026)
- **21 Dec, 5:33 PM (forwarded by the class admin):** "Before Mids 1 lab of Procedures is included." So the lab final covers the **labs after the mids plus the Stored Procedures lab (Lab 7)** from before the mids. Labs 1–5 (basic MongoDB queries, aggregation, APEX basics, functions) are not listed as separate topics, but post-mid tasks still use their syntax.
- **20 Dec:** groups 8 and 16 have the project viva on Monday 10:30–11; **all remaining groups have the project viva on Tuesday in the lab, after the final lab**.
- **21 Dec, 12:35 PM:** groups with a viva bring their laptop; remaining groups' viva is after the final lab.
- **21 Dec, 12:34 PM:** Assignment 4 (group assignment) is uploaded on the portal.
- No message in the group gives the exact time, venue or tool for the lab final. Ask your CR if you're unsure.

**Priority for tonight, from that announcement:**
1. **Section 9.2 — stored procedures + exception handling** (Lab 7). Write all four Task Set 1 procedures from memory; the triggers in 9.3 come from the same lab, so revise them too.
2. **Sections 7 and 7a — the post-mid labs:** Lab 9/13 (relational → document model in Hackolade, JSON Schema validation), Lab 10 (SQL→NoSQL, indexes, `explain()`) and Lab 11 (index field order, bucket and subset patterns). Practise one full case study end to end, and know the Hackolade steps.
3. Sections 2–4 (find, update, aggregation), because post-mid tasks are written with them.
4. Your project viva is right after the lab. On 9 Dec the teacher (forwarded in the group) listed what the project and presentation must show: **database design and collections, the schema subset pattern, frequently accessed queries, and the indexes for them**; slides: introduction, class diagram, functionalities, each member's contribution. Be ready to explain why each index serves which query (ESR rule) and show before/after `explain("executionStats")` numbers (docs examined, time).

Earlier in the group: 1 Dec class quiz was on lecture slides 7 and 8 (Cosmos DB, DynamoDB, Firestore, Hadoop) — those lectures are covered in the theory notes.

The lab final is very likely a **case study** (like every manual): a scenario, then 5–10 tasks. Expect a **MongoDB part** (modelling, indexes, queries, aggregation) and an **Oracle PL/SQL part** (procedures with exception handling; possibly triggers). Practise writing both from memory.

> Your lab mid was 18.5/30. The marks usually go on (1) syntax slips (missing `$`, quotes, brackets, `/` after PL/SQL), (2) wrong operator for arrays, and (3) not showing the output. Section 10 lists these.

---

## 1. MongoDB shell basics (Lab 1)

```js
show dbs                 // list databases (an empty DB is NOT shown until it has a document)
use UniversityDB         // switch / create database
db                       // show current database
show collections
db.createCollection("students")
db.students.drop()       // delete collection
db.dropDatabase()        // delete current database
```

Start the local server on Windows (from the Lab 2 manual): `cmd` → Run as administrator → `net start MongoDB`; check with `sc query mongodb`.

**In Compass** you only type the **filter** part, e.g. `{ city: "Lahore" }`, not `db.users.find(...)`. Projection and sort go in their own boxes (Options).

### JSON / document rules
- Document = `{ key: value, ... }`; array = `[ ... ]`; nested document = `{ address: { area: "DHA", zip: 54000 } }`.
- Strings in quotes, numbers without quotes (`"100"` is a string, `100` is a number — `{likes: {$gt: 50}}` will not match `"100"`).
- Every document gets `_id` (ObjectId) automatically unless you give one; `_id` must be unique.

### Insert
```js
db.students.insertOne({ student_id: 101, name: "Ali Khan", department: "CS", semester: 6, cgpa: 3.45 })
db.students.insertMany([ {...}, {...} ])
```

---

## 2. Reading data: `find()` (Labs 1–2)

```js
db.coll.find(filter, projection).sort({...}).skip(n).limit(n)
db.coll.findOne(filter)
db.coll.countDocuments(filter)
db.coll.distinct("city")              // unique values of a field
db.coll.find().pretty()
```

### Comparison operators
| Operator | Meaning | Example |
|---|---|---|
| `$eq` | = | `{semester: {$eq: 6}}` (same as `{semester: 6}`) |
| `$ne` | ≠ | `{city: {$ne: "Lahore"}}` |
| `$gt` / `$gte` | > / ≥ | `{cgpa: {$gt: 3.5}}` |
| `$lt` / `$lte` | < / ≤ | `{age: {$lte: 22}}` |
| `$in` / `$nin` | in list / not in list | `{city: {$in: ["Lahore","Karachi"]}}` |

Range (between): `{ age: { $gte: 25, $lte: 35 } }` — both conditions inside ONE object.

### Logical operators
```js
// AND (implicit) — comma between conditions on different fields
db.students.find({ department: "CS", fee_status: "Paid" })
// AND (explicit) — needed when the same field appears twice or for readability
db.students.find({ $and: [ { age: { $gt: 25 } }, { city: "Lahore" } ] })
// OR
db.students.find({ $or: [ { name: "Clark" }, { dept: "Sales" } ] })
// NOR (neither condition true)
db.students.find({ $nor: [ { city: "Lahore" }, { fee_status: "Paid" } ] })
// NOT (wraps an operator expression)
db.students.find({ cgpa: { $not: { $gte: 2.5 } } })   // cgpa < 2.5 OR cgpa missing
// AND + OR combined
db.users.find({ $and: [ { age: { $gt: 20 } }, { $or: [ { name: /^A/ }, { name: /n$/ } ] } ] })
```

### Projection (choose fields)
```js
db.users.find({}, { name: 1, age: 1, _id: 0 })   // show only name, age; hide _id
db.users.find({}, { password: 0 })               // show everything except password
```
Rule: don't mix 1 and 0 in one projection, **except** `_id: 0`.

### Sort / limit / skip / pagination
```js
db.users.find().sort({ age: -1 })                // -1 descending, 1 ascending
db.users.find().sort({ age: 1, name: 1 })        // tie-break on name
db.users.find().limit(3)
db.users.find().sort({ age: 1 }).skip(2).limit(3)
// Page p with k per page:  skip((p-1)*k).limit(k)   → page 3, 4 per page = skip(8).limit(4)
```

### Arrays
```js
{ skills: "MongoDB" }                          // array CONTAINS "MongoDB"
{ skills: { $all: ["MongoDB", "Python"] } }    // contains BOTH (any order)
{ skills: { $in: ["MongoDB", "Python"] } }     // contains AT LEAST ONE
{ skills: { $ne: "MongoDB" } }                 // does NOT contain MongoDB
{ skills: { $nin: ["Java", "C++"] } }          // contains none of these
{ skills: { $size: 3 } }                       // exactly 3 elements ($size takes only an exact number)
{ "skills.1": { $exists: true } }              // at least 2 elements (index 1 exists)
{ "skills.0": "Python" }                       // first element is Python
{ $expr: { $gt: [ { $size: "$skills" }, 1 ] } } // more than 1 element (alternative)
{ enrollments: { $elemMatch: { course_id: 101, grade: "A" } } } // ONE element matches both
```

### Nested (embedded) fields — use dot notation **in quotes**
```js
db.users.find({ "address.area": "DHA" })
db.users.find({ "address.zip": { $exists: true } })
```

### Regex (pattern match)
```js
{ name: /^A/ }                     // starts with A
{ name: /n$/ }                     // ends with n
{ title: /man/i }                  // contains "man", case-insensitive
{ title: { $regex: "man", $options: "i" } }   // same thing, string form
```

### Field existence / type
```js
{ zip: { $exists: true } }   { zip: { $exists: false } }   { zip: null }  // null OR missing
{ age: { $type: "number" } }
```

---

## 3. Update and delete (Lab 1 Activity 8)

```js
db.listings.updateOne({ name: "Beautiful Apartment 1" }, { $set: { bedrooms: 3, beds: 4 } })
db.listings.updateMany({ property_type: "Apartment" }, { $set: { property_type: "Home" } })

// Lab 1 Task 6: Student ID 125 moved from Islamabad to Rawalpindi
db.students.updateOne({ student_id: 125 }, { $set: { city: "Rawalpindi" } })
```

| Operator | Use |
|---|---|
| `$set` | set/overwrite a field (creates it if missing) |
| `$unset` | remove field: `{ $unset: { fee_status: "" } }` |
| `$inc` | add: `{ $inc: { likes: 1 } }`, subtract: `{ $inc: { stock: -2 } }` |
| `$mul` | multiply: `{ $mul: { salary: 1.1 } }` |
| `$rename` | `{ $rename: { "fname": "first_name" } }` |
| `$push` | add to array: `{ $push: { skills: "Go" } }` |
| `$addToSet` | add only if not already present |
| `$pull` | remove matching values: `{ $pull: { skills: "Java" } }` |
| `$pop` | remove last (1) / first (-1) element |

```js
db.students.updateMany({}, { $set: { status: "Active" } })             // add field to all
db.students.updateOne({ student_id: 999 }, { $set: { name: "New" } }, { upsert: true }) // insert if not found
db.students.replaceOne({ student_id: 101 }, { student_id: 101, name: "Ali K." })     // replaces whole doc
db.students.deleteOne({ student_id: 107 })
db.students.deleteMany({ fee_status: "Unpaid" })
db.students.deleteMany({})        // delete all documents (collection stays)
```
Shell result to quote in the answer: `{ acknowledged: true, matchedCount: 1, modifiedCount: 1 }` / `{ acknowledged: true, deletedCount: 2 }`.

---

## 4. Aggregation pipeline (Lab 3)

```js
db.collection.aggregate([ { stage1 }, { stage2 }, ... ])
```
Documents flow top to bottom; the output of each stage is the input of the next. **Field references inside stages need `$`**: `"$cgpa"`, but the *new* field names you create don't.

| Stage | SQL equivalent | Example |
|---|---|---|
| `$match` | WHERE (before group) / HAVING (after group) | `{ $match: { semester: 6 } }` |
| `$group` | GROUP BY | `{ $group: { _id: "$department", total: { $sum: 1 } } }` |
| `$project` | SELECT columns / computed columns | `{ $project: { _id: 0, name: 1, annual: { $multiply: ["$salary", 12] } } }` |
| `$addFields` | add computed column, keep all others | `{ $addFields: { status: "Active" } }` |
| `$sort` | ORDER BY | `{ $sort: { total: -1 } }` |
| `$limit` / `$skip` | LIMIT / OFFSET | `{ $limit: 5 }` |
| `$unwind` | flatten an array (one doc per element) | `{ $unwind: "$skills" }` |
| `$count` | COUNT(*) → single doc | `{ $count: "totalStudents" }` |
| `$lookup` | LEFT JOIN | see below |

**Accumulators inside `$group`:** `$sum` (`$sum: 1` counts, `$sum: "$field"` totals), `$avg`, `$min`, `$max`, `$push` (list incl. duplicates), `$addToSet` (unique list), `$first`, `$last`.

`_id: null` groups the whole collection into one result:
```js
db.students.aggregate([ { $group: { _id: null, avgCgpa: { $avg: "$cgpa" }, n: { $sum: 1 } } } ])
```
Group by two fields:
```js
{ $group: { _id: { dept: "$department", sem: "$semester" }, n: { $sum: 1 } } }
```
Conditional field (`$cond`) — Lab 3 task "add status field based on CGPA":
```js
db.students.aggregate([
  { $addFields: { status: { $cond: [ { $gte: ["$cgpa", 3.5] }, "Excellent",
                     { $cond: [ { $gte: ["$cgpa", 2.5] }, "Good", "Probation" ] } ] } } }
])
// $switch version
{ $addFields: { status: { $switch: { branches: [
    { case: { $gte: ["$cgpa", 3.5] }, then: "Excellent" },
    { case: { $gte: ["$cgpa", 2.5] }, then: "Good" } ], default: "Probation" } } } }
```
To **save** the new field permanently (not just in the output), use an update with a pipeline:
```js
db.students.updateMany({}, [ { $set: { status: { $cond: [ { $gte: ["$cgpa", 3.5] }, "Excellent", "Regular" ] } } } ])
```
Join (`$lookup`):
```js
db.orders.aggregate([
  { $lookup: { from: "customers", localField: "customer_id", foreignField: "_id", as: "customer" } },
  { $unwind: "$customer" }
])
```
Useful expression operators: `$multiply`, `$add`, `$subtract`, `$divide`, `$round: ["$x", 2]`, `$concat: ["$first", " ", "$last"]`, `$size: "$skills"`, `$toUpper`, `$year: "$date"`.

### Lab 3 graded tasks — solved
```js
// 1. Collection with 20+ documents, 7-8 fields (sample of the shape)
db.students.insertMany([
  { name: "Ali", semester: 1, cgpa: 3.6, age: 19, city: "Islamabad", gender: "M", skills: ["Python","SQL"] },
  { name: "Sara", semester: 3, cgpa: 3.2, age: 20, city: "Wah", gender: "F", skills: ["MongoDB"] },
  // ... 18 more
])
// 2a. Students in Semester 1
db.students.aggregate([ { $match: { semester: 1 } } ])
// 2b. CGPA > 3.5
db.students.aggregate([ { $match: { cgpa: { $gt: 3.5 } } } ])
// 2c. From Islamabad
db.students.aggregate([ { $match: { city: "Islamabad" } } ])
// 3. Skills per semester
db.students.aggregate([ { $unwind: "$skills" },
  { $group: { _id: "$semester", skills: { $addToSet: "$skills" } } }, { $sort: { _id: 1 } } ])
// 4. Number of students in each skill
db.students.aggregate([ { $unwind: "$skills" },
  { $group: { _id: "$skills", totalStudents: { $sum: 1 } } }, { $sort: { totalStudents: -1 } } ])
// 5. Average age in each group (e.g. each semester)
db.students.aggregate([ { $group: { _id: "$semester", avgAge: { $avg: "$age" } } } ])
// 6. $addFields status based on CGPA → see $cond above
```

---

## 5. Lab 2 tasks — solved

**Movies** `{ title, genre[], rating, awards, year }`
```js
db.movies.find({ rating: { $gte: 8.5 } })                                        // 1
db.movies.find({}, { title: 1, rating: 1, _id: 0 })                              // 2
db.movies.find({ year: { $gt: 2010 } }).sort({ rating: -1 })                     // 3
db.movies.find({ genre: { $all: ["Sci-Fi", "Thriller"] } })                      // 4
db.movies.find({ rating: { $gt: 8 }, awards: { $gt: 30 } })                      // 5
db.movies.find().sort({ rating: -1 }).skip(2).limit(5)                           // 6
db.movies.find({ year: { $gte: 2000, $lte: 2015 }, rating: { $gt: 7.5 } })       // 7
db.movies.find({ "genre.1": { $exists: true } })                                 // 8 more than one genre
db.movies.find({ genre: { $ne: "Comedy" }, rating: { $gte: 8, $lte: 9 }, awards: { $gt: 20 } }) // 9
db.movies.find({ title: /man/i })                                                // 10
db.movies.find().sort({ year: 1 }).skip(8).limit(4)                              // 11 page 3, 4 per page
db.movies.find({ rating: { $gt: 8 }, awards: { $gt: 10 } }).sort({ year: 1 }).limit(3) // 12
```
**Patients** `{ name, age, gender, diseases[], visits, location{city, hospital} }`
```js
db.patients.find({ age: { $gte: 40, $lte: 60 }, "location.city": { $in: ["Karachi","Lahore"] }, diseases: "Diabetes" }) // 1
db.patients.find({ "diseases.1": { $exists: true } })                                         // 2
db.patients.find({ diseases: { $ne: "Hypertension" }, visits: { $gt: 5 } })                    // 3
db.patients.find({ age: { $gt: 30 }, "location.city": "Karachi", diseases: { $in: ["Diabetes","Heart Disease"] } }) // 4
db.patients.find().sort({ visits: -1 }).skip(3).limit(5)                                       // 5
```

## 6. Lab 1 tasks — solved

**Task 1 (blog):** ERD: `Blog(title PK, created_at, description, url, blogger_name, likes)` 1—* `Comment(commenter_name, text, datetime, likes)`; Blog *—* Tag. In a document model, everything goes in **one** collection with comments and tags **embedded** (they're always read with the blog):
```js
db.blogs.insertOne({
  title: "Intro to MongoDB",            // unique → could also be _id
  created_at: ISODate("2026-12-01T10:00:00Z"),
  description: "Basics of document databases",
  url: "https://example.com/intro-mongodb",
  tags: ["mongodb", "nosql", "database"],
  blogger: "Ali",
  likes: 120,
  comments: [
    { name: "Sara", text: "Great post!", datetime: ISODate("2026-12-02T09:00:00Z"), likes: 5 },
    { name: "Usman", text: "Very clear", datetime: ISODate("2026-12-02T11:30:00Z"), likes: 2 }
  ]
})
db.blogs.createIndex({ title: 1 }, { unique: true })   // enforce unique title
```
**Task 2 (AirBnB listings):**
```js
db.listingsAndReviews.find({ property_type: "House" }).count()   // or countDocuments({...})
db.listingsAndReviews.find({ number_of_reviews: { $gt: 100 } })
db.listingsAndReviews.countDocuments({ beds: 8 })
db.listingsAndReviews.countDocuments({ bedrooms: 3, "review_scores.review_scores_rating": { $gt: 80 } })
db.listingsAndReviews.find({ amenities: "Cable TV", accommodates: { $gt: 6 }, cancellation_policy: "moderate" })
```
**Task 3 (UniversityDB):**
```js
db.students.find({ department: "Computer Science" })                               // 1
db.students.find({ cgpa: { $gt: 3.50 } })                                          // 2
db.students.find({ cgpa: { $lt: 2.50 }, semester: { $gt: 4 } })                   // 3
db.students.find({ semester: { $eq: 6 } })                                         // 4
db.students.find({ department: "Computer Science", fee_status: "Paid" },
                 { _id: 0, student_id: 1, name: 1, department: 1, cgpa: 1, fee_status: 1 }) // 5
db.students.updateOne({ student_id: 125 }, { $set: { city: "Rawalpindi" } })       // 6
```

---

## 7. Data modelling and indexes (Lab 10)

### SQL → MongoDB mapping
| SQL | MongoDB |
|---|---|
| Database | Database |
| Table | Collection |
| Row | Document |
| Column | Field |
| Primary key | `_id` |
| Foreign key | Reference (store the other document's `_id`) |
| JOIN | Embedding, or referencing + `$lookup` |

### Embed or reference?
| Embed when… | Reference when… |
|---|---|
| one-to-one or one-to-few | one-to-many with **unbounded** growth (e.g. transactions, sensor readings, logs) |
| data is always read together | data is shared/reused by many parents (instructor, product, author) |
| child has no meaning on its own | many-to-many relationships |
| read-heavy, need speed (no joins) | child is updated often on its own, or document would get too big (16 MB limit) |

Many-to-many = break into two one-to-many: e.g. `students.course_ids: [101, 102]` (reference) or embed a small summary.

### Index syntax (the manual's shorthand like `createindex('src','dst')` is NOT valid — use this)
```js
db.students.createIndex({ name: 1 })                                   // single field
db.students.createIndex({ "enrollments.course_id": 1, "enrollments.semester": 1 }) // compound (+multikey)
db.students.createIndex({ skills: 1 })                                 // multikey (array field → automatic)
db.students.createIndex({ "address.city": 1 })                         // nested field
db.products.createIndex({ name: "text", description: "text" })         // text (one per collection)
db.users.createIndex({ email: 1 }, { unique: true })                   // unique
db.students.createIndex({ "enrollments.grade": 1 }, { sparse: true })  // sparse: only docs having the field
db.sensor_data.createIndex({ createdAt: 1 }, { expireAfterSeconds: 2592000 }) // TTL: delete after 30 days (field must be a Date)
db.orders.createIndex({ amount: 1 }, { partialFilterExpression: { amount: { $gt: 10000 } } }) // partial
db.users.createIndex({ user_id: "hashed" })                            // hashed (for hashed sharding)
db.places.createIndex({ location: "2dsphere" })                        // geospatial
db.coll.getIndexes()
db.coll.dropIndex("name_1")
db.coll.find({ $text: { $search: "laptop" } })                          // uses the text index
```
**Compound index rule — ESR:** put **E**quality fields first, then **S**ort fields, then **R**ange fields. **Prefix rule:** index `{a:1, b:1, c:1}` supports queries on `a`, `a+b`, `a+b+c`, not on `b` alone.

### `.explain()`
```js
db.students.find({ "enrollments.course_id": 101 }).explain("executionStats")
```
Read these lines: `winningPlan.stage` — **IXSCAN** (index used) vs **COLLSCAN** (full scan, no index); `nReturned`; `totalKeysExamined`; `totalDocsExamined`; `executionTimeMillis`. A good index gives `totalDocsExamined ≈ nReturned`.

### Lab 10 tasks — model answers
**Task 1 Banking.** `customers` (embed small, bounded `accounts` summary: account_no, type, balance) and a **separate** `transactions` collection referencing `account_no` + `customer_id` (unbounded, high write volume → must be referenced; embedding would grow past 16 MB).
```js
db.transactions.insertOne({ account_no: "PK001", customer_id: 1, type: "deposit", amount: 15000, date: ISODate("2026-12-01T10:00:00Z") })
db.transactions.createIndex({ account_no: 1, date: -1 })   // compound: history of an account, newest first
db.transactions.createIndex({ amount: 1 })                 // range: amount > 10000
db.transactions.createIndex({ date: 1 })                   // range: monthly summaries
db.transactions.createIndex({ customer_id: 1, date: -1 })  // last 10 of a user
db.transactions.find({ amount: { $gt: 10000 } })
db.transactions.find({ customer_id: 1 }).sort({ date: -1 }).limit(10)
db.transactions.aggregate([ { $group: { _id: { m: { $month: "$date" }, y: { $year: "$date" } }, total: { $sum: "$amount" }, n: { $sum: 1 } } } ])
db.transactions.find({ amount: { $gt: 10000 } }).explain("executionStats")
```
**Task 2 E-commerce.** `users`, `products` (referenced — shared by millions of orders), `orders` with embedded `items: [{ product_id, name, price, qty }]` (snapshot of price at order time), `reviews` referencing `product_id` + `user_id`.
```js
db.products.createIndex({ name: "text", description: "text" })
db.products.createIndex({ category: 1, price: 1 })          // equality (category) then range (price)
db.orders.createIndex({ "items.product_id": 1 })            // multikey
db.orders.createIndex({ user_id: 1, order_date: -1 })
db.products.find({ $text: { $search: "wireless headphones" } })
db.products.find({ category: "Electronics", price: { $gte: 5000, $lte: 20000 } })
db.orders.find({ user_id: 7 }).sort({ order_date: -1 })
db.orders.aggregate([ { $unwind: "$items" }, { $group: { _id: "$items.product_id", sold: { $sum: "$items.qty" } } }, { $sort: { sold: -1 } }, { $limit: 5 } ])
```
Trade-off: every index speeds reads but slows inserts/updates and uses RAM.

**Task 3 Healthcare.** `patients` (embed a few recent visits/prescriptions or reference them), `readings` time-series collection `{ patient_id, timestamp, heart_rate, bp_sys, bp_dia }` (referenced: continuous growth).
```js
db.readings.createIndex({ patient_id: 1, timestamp: -1 })              // latest readings per patient
db.readings.createIndex({ timestamp: 1 }, { expireAfterSeconds: 604800 }) // TTL: auto-delete after 7 days
db.readings.find({ patient_id: 12 }).sort({ timestamp: -1 }).limit(1)
db.readings.find({ $or: [ { heart_rate: { $gt: 120 } }, { heart_rate: { $lt: 50 } }, { bp_sys: { $gt: 140 } } ] })
```
Why the order matters: `{patient_id, timestamp}` first narrows to one patient (equality) and the entries are already sorted by time, so "latest" needs no in-memory sort. `{timestamp, patient_id}` would not.

## 7a. Post-mid labs from the portal: Lab 9 / Lab 13 (Hackolade) and Lab 11 (optimization + patterns)

These three manuals were uploaded to the portal's Learning Resources on 21 Dec. The portal's "Lab 13" PDF is titled "Lab 9 Solution Manual": it solves Lab 9 and adds four new tasks. **Together with Lab 10 and the Procedures lab, this is the lab-final syllabus.**

### Lab 9 / 13 — Relational → document model in Hackolade
**Tool:** Hackolade Studio (studio.hackolade.com). You build an SQL model, a MongoDB model, map one to the other, then forward-engineer (model → JSON Schema / MongoDB script) and reverse-engineer (JSON file → model).

**Hackolade steps to know by heart**
1. *File → New Model* → target **MySQL/PostgreSQL** (SQL model) or **MongoDB** (NoSQL model); name it (e.g. `Ecommerce_SQL`, `Ecommerce_NoSQL`).
2. Add entities/collections and attributes; set data types; tick **Required**; set **PK**; draw **relationships** (choose cardinality one-to-many) for FKs.
3. In a MongoDB collection, add a field of type **object** (nested document) or **array** (then add an object inside the array for "array of objects").
4. View the **JSON Schema / JSON preview (Sample)** tab in the Properties pane; arrange the canvas and expand nested objects for screenshots.
5. **Forward-Engineering → JSON Schema** or **MongoDB script** → save e.g. `orders_schema.json`; **Tools → Documentation** → PDF/HTML.
6. **Reverse-Engineering → JSON file** (or from a live MongoDB) → Hackolade infers collections, nested objects and arrays; then fix types (date strings → date, numbers → int32), tick required, add descriptions.

**Transformation rules (memorise):** Row → Document · Table → Collection · JOIN → embedding or referencing · FK → nested object, array of objects, or array of ids · 1:1 → nested object · 1:N → embedded array (small, read together) or reference (large/independent) · M:N → embedded array or array of ids. *Embed what is read together and grows bounded; reference what is large, shared or changes independently.*

**Scenario 1 (e-commerce) — model answer**
SQL: Customers(customer_id PK, name, email, phone), Addresses(address_id PK, customer_id FK, city, zip, country), Categories(category_id PK, category_name), Products(product_id PK, name, price, category_id FK), Orders(order_id PK, customer_id FK, order_date), OrderItems(order_item_id PK, order_id FK, product_id FK, quantity). Relationships (all 1:M): Customers→Orders, Customers→Addresses, Orders→OrderItems, Products→OrderItems, Categories→Products. OrderItems makes Orders–Products many-to-many.

NoSQL `Orders` document:
```json
{
  "order_id": 1001,
  "order_date": { "$date": "2026-12-20T10:00:00Z" },
  "customer": { "customer_id": 10, "name": "Ali", "email": "ali@example.com", "phone": "0300-0000000" },
  "address":  { "city": "Wah Cantt", "zip": "47040", "country": "Pakistan" },
  "items": [
    { "product_id": 101, "name": "Laptop", "price": 150000, "quantity": 1, "category_name": "Electronics" },
    { "product_id": 205, "name": "Mouse",  "price": 1500,   "quantity": 2, "category_name": "Accessories" }
  ]
}
```
Mapping table (Q3): Orders → `Orders` collection · Customers → `customer` nested object (FK replaced by embedded object) · Addresses → `address` nested object (snapshot of the shipping address even if the customer moves later) · OrderItems → `items` array (order_id FK disappears) · Products → name, price copied into each item (price at time of order) · Categories → `category_name` copied into each item.
Comparison (Q4): SQL = 6 tables, 5 relationships, reading one order needs 4 joins, normalised (data stored once). NoSQL = 1 collection, one document read, denormalised (customer/product values copied, more storage, updates to a product name don't change old orders).
Forward engineering (Q5) produces a validator like:
```js
db.createCollection("Orders", { validator: { $jsonSchema: {
  bsonType: "object",
  required: ["order_id", "order_date", "customer", "items"],
  properties: {
    _id:        { bsonType: "objectId" },
    order_id:   { bsonType: "int" },
    order_date: { bsonType: "date" },
    customer:   { bsonType: "object", required: ["customer_id", "name"],
                  properties: { customer_id: { bsonType: "int" }, name: { bsonType: "string" }, email: { bsonType: "string" } } },
    address:    { bsonType: "object", properties: { city: { bsonType: "string" }, zip: { bsonType: "string" }, country: { bsonType: "string" } } },
    items:      { bsonType: "array", minItems: 1,
                  items: { bsonType: "object", required: ["product_id", "quantity"],
                           properties: { product_id: { bsonType: "int" }, name: { bsonType: "string" },
                                         price: { bsonType: ["double", "int", "decimal"], minimum: 0 },
                                         quantity: { bsonType: "int", minimum: 1 }, category_name: { bsonType: "string" } } } }
  } } },
  validationLevel: "strict", validationAction: "error" })
```
Reverse engineering (Q6): an `orders_sample.json` with one order → Hackolade creates collection `orders_sample` (rename to `Orders`), detects `customer` and `address` as objects and `items` as an array of objects; `order_date` comes in as **string** and must be changed to **date**.

**Scenario 2 (hospital) — design decisions to justify**
| Task | Decision | Why |
|---|---|---|
| 1 Patients + appointments | `appointments` array inside `patients` (appointment_id, date, status enum booked/completed/cancelled, reason, doctor{doctor_id,name}, department{department_id,name}) | read together with the patient; *trade-off:* grows with history — a big hospital would make `appointments` its own collection |
| 2 Doctor schedules | `schedule: [{ day, start_time, end_time }]` array of objects in `doctors` | several working days, each with its own times; small and bounded |
| 3 Prescriptions | separate `prescriptions` collection (patient_id, appointment_id, doctor_id refs) with `medicines: [{ medicine_name, dosage, quantity ≥ 1, days }]` embedded | prescriptions keep growing; medicines always read with their prescription |
| 4 Lab reports | separate `lab_reports` collection (report_id, patient_id, test_type, test_date, ordered_by, results array with reference_range object) | large, many per patient, accessed independently |
| 5 Billing | `bills` collection referencing patient; `charges` array and `payments` array nested in each bill; status enum unpaid/partial/paid | payments belong to one bill; bills are unbounded per patient |
| 6 Departments/doctors | `doctors` separate collection; `departments.doctor_ids: [...]` (or small `{doctor_id, name}` summaries) | doctors are shared and updated independently |
| 7 Reverse engineering | import `hospital_export.json` → nested objects/arrays detected; fix date strings, int32 ids, required fields | single sample can't show optional fields/variants |
| 8 Schema generation | forward-engineer `prescriptions` validator (below) and test valid/invalid documents | |
```js
db.createCollection("prescriptions", { validator: { $jsonSchema: {
  bsonType: "object", required: ["prescription_id", "patient_id", "medicines"],
  properties: {
    prescription_id: { bsonType: "int" }, patient_id: { bsonType: "int" }, issued_on: { bsonType: "date" },
    medicines: { bsonType: "array", items: { bsonType: "object", required: ["medicine_name", "quantity"],
      properties: { medicine_name: { bsonType: "string" }, dosage: { bsonType: "string" }, quantity: { bsonType: "int", minimum: 1 } } } }
  } } }, validationLevel: "strict", validationAction: "error" })
```

**Lab 13 new tasks — model answers**
1. *University transformation.* SQL: Students(student_id PK, name, email), Departments(dept_id PK, dept_name), Courses(course_id PK, title, credit_hours, dept_id FK), Enrollments(enrollment_id PK, student_id FK, course_id FK, semester, grade), Addresses(address_id PK, student_id FK, city, zip). NoSQL `Students`:
   ```json
   { "student_id": 52, "name": "Saad", "email": "saad@example.com",
     "address": { "city": "Wah Cantt", "zip": "47040" },
     "enrollments": [ { "course_id": 316, "title": "Advanced Database Systems", "credit_hours": 3, "semester": "FA26", "grade": "A" } ] }
   ```
   Mapping: Students → collection · Addresses → `address` object · Enrollments → `enrollments` array (student_id FK disappears) · Courses → title, credit_hours copied into each enrollment · Departments → either `dept_name` copied into each enrollment or a separate `departments` collection referenced by `dept_id`.
2. *Embed or reference (Courses ↔ Instructors, many-to-many).*
   Embedded: `{ course_id: 316, title: "ADB", instructors: [ { instructor_id: 7, name: "Dr. Samra" }, { instructor_id: 9, name: "Mr. X" } ] }` — one read shows a course with its instructors; instructor data duplicated in every course and must be updated everywhere.
   Referenced: `{ course_id: 316, title: "ADB", instructor_ids: [7, 9] }` + `instructors: { _id: 7, name: "Dr. Samra", email: ... }` — no duplication, instructor updated once; needs a second query or `$lookup`. Choose referencing when instructor details are large or change often, embedding (small summary) when the course page must load in one read.
3. *Reverse engineering a library member (≥3 nesting levels):*
   ```json
   { "member_id": 1, "name": "Ayesha",
     "membership": { "type": "Student", "valid_until": "2027-06-30" },
     "borrowed_books": [ { "isbn": "978-0073523323", "title": "Database System Concepts", "borrowed_on": "2026-12-01", "due_on": "2026-12-15" } ],
     "fines": [ { "fine_id": 11, "amount": 200, "reason": "late return",
                  "payments": [ { "paid_on": "2026-12-18", "amount": 100, "method": "cash" } ] } ] }
   ```
   Detected: `membership` object; `borrowed_books` array of objects; `fines` array of objects; `fines.payments` array of objects (level 3). Fix: dates detected as **strings** → change to date; ids/amounts to int32/double; mark member_id, name required. **Limitation of one sample:** Hackolade infers only what that document shows — optional fields that are missing, alternative types, enum values and array variety are invisible, so the model may be incomplete or wrong (use several samples or a live collection).
4. *Schema validation with constraints + 5 test documents.* Constraints: required `student_id`, `name`; enum `enrollments.semester` ∈ ["FA26","SP27"]; `enrollments.credit_hours` minimum 1, maximum 4.
   ```js
   db.createCollection("Students", { validator: { $jsonSchema: {
     bsonType: "object", required: ["student_id", "name"],
     properties: {
       student_id: { bsonType: "int" }, name: { bsonType: "string" },
       enrollments: { bsonType: "array", items: { bsonType: "object", required: ["course_id", "semester"],
         properties: { course_id: { bsonType: "int" }, semester: { enum: ["FA26", "SP27"] },
                       credit_hours: { bsonType: "int", minimum: 1, maximum: 4 } } } } } } },
     validationAction: "error" })
   ```
   | # | Document | Result | Reason |
   |---|---|---|---|
   | 1 | `{ student_id: 1, name: "Ali" }` | accepted | required fields present |
   | 2 | `{ student_id: 2, name: "Sara", enrollments: [ { course_id: 316, semester: "FA26", credit_hours: 3 } ] }` | accepted | all constraints met |
   | 3 | `{ student_id: 3, name: "Usman", enrollments: [] }` | accepted | empty array has no items to check |
   | 4 | `{ name: "Hamza" }` | **rejected** | `student_id` is required |
   | 5 | `{ student_id: 5, name: "Zara", enrollments: [ { course_id: 316, semester: "Winter", credit_hours: 6 } ] }` | **rejected** | semester not in enum; credit_hours > 4 |
   Insert error to quote: `MongoServerError: Document failed validation`. (In mongosh whole numbers are stored as int32, so `bsonType: "int"` accepts `1`; in the old `mongo` shell numbers are doubles — use `NumberInt(1)` there, or `bsonType: "number"` in the schema.)

### Lab 11 — Query optimization, access paths, bucket & subset patterns
Key facts: the optimizer chooses a plan from indexes, predicates, sort and statistics. Stages: **COLLSCAN** (no usable index), **IXSCAN** (walks the index), **FETCH** (loads documents after the index — absent in a covered query), **SORT** (in-memory sort — avoid by indexing the sort field after the equality fields). `explain("executionStats")` → winningPlan, rejectedPlans, executionTimeMillis, totalDocsExamined, totalKeysExamined.
**Index field order rule (ESR): Equality fields → Sort field → Range fields.** Put a range field before the sort field and MongoDB can't use the index order → in-memory SORT.

Worked answers in the manual: `find({department:"CS", city:"Lahore"}).sort({cgpa:-1})` → `createIndex({department:1, city:1, cgpa:-1})`; covered query `find({department:"CS"},{studentId:1, name:1, _id:0})` → `createIndex({department:1, studentId:1, name:1})`; `find({stock:{$lt:10}})` → `createIndex({stock:1})`; `find({disease:"Diabetes", city:"Islamabad"}).sort({admissionDate:-1})` → `createIndex({disease:1, city:1, admissionDate:-1})`; banking buckets `{accountId:"A101", month:"2026-05", transactions:[...]}` + `createIndex({accountId:1, month:1})`; course subset: main `{courseId, title, instructor}`, details `{courseId, reviews, videos, notes}`.

**Lab 11 tasks — model answers**
1. *Ride-hailing, Lahore trips in a date range sorted by fare.*
   ```js
   db.trips.createIndex({ city: 1, fare: -1, tripDate: 1 })      // E (city) → S (fare) → R (tripDate)
   db.trips.find({ city: "Lahore", tripDate: { $gte: ISODate("2026-05-01"), $lte: ISODate("2026-05-31") } })
           .sort({ fare: -1 }).explain("executionStats")
   ```
   Plan: IXSCAN → FETCH, **no SORT stage**. If the task says *completed* trips, add the equality field first: `{ city: 1, status: 1, fare: -1, tripDate: 1 }`. Trade-off: `{city:1, tripDate:1}` examines fewer keys when the date range is very narrow but forces an in-memory SORT; compare `totalKeysExamined` and `executionTimeMillis` of both.
2. *Social media posts (unbounded comments/likes) → subset pattern.*
   `posts: { _id, author, text, media_url, createdAt, likeCount, commentCount, recentComments: [last 3] }` (homepage reads only this) · `comments: { post_id, user, text, createdAt }` with `createIndex({ post_id: 1, createdAt: -1 })` (detail page loads them separately, paginated) · `likes: { post_id, user_id }` with `createIndex({ post_id: 1, user_id: 1 }, { unique: true })`. Keep counters in sync with `$inc` when a like/comment is added.
3. *IoT, 1 reading/second × 5000 devices → hourly buckets.*
   `{ device_id: "D17", hour: ISODate("2026-12-21T10:00:00Z"), readings: [ { t: ISODate(...), value: 23.4 } ], count: 3600, min: 21.0, max: 25.2, sum: 84240 }` + `createIndex({ device_id: 1, hour: 1 })`. Documents per day: 5,000 × 24 = **120,000** instead of 5,000 × 86,400 = **432,000,000**. Insert with `updateOne({ device_id, hour }, { $push: { readings: r }, $inc: { count: 1, sum: r.value }, $min: { min: r.value }, $max: { max: r.value } }, { upsert: true })`.
4. *Food delivery.* `db.orders.createIndex({ city: 1, restaurant: 1, status: 1, deliveryTime: -1 })` — the three equality fields first (any order among them; put the most selective first), then the sort field, so the index returns results already sorted (no SORT stage).
5. *HR subset.* `employees: { emp_id, name, designation, department, email, phone, photo_url }` (homepage) and `employee_details: { emp_id, resume, certifications: [...], payroll_history: [...] }`; attendance logs grow forever → their own collection (bucket per employee per month) with `createIndex({ emp_id: 1, month: 1 })`.
6. *News.* `db.articles.createIndex({ category: 1, publishDate: -1 })` → `find({ category: "Technology" }).sort({ publishDate: -1 })` uses IXSCAN with no SORT; add `.limit(20)` for the page; keep comments out of the article document (subset).
7. *Why `find({ price: { $gt: 1000 } }).sort({ rating: -1 })` is slow:* with `{ price: 1 }` or `{ price: 1, rating: -1 }` the range on price comes first, so results aren't in rating order and MongoDB adds an in-memory **SORT** (expensive, memory-limited). Better index per ESR: `{ rating: -1, price: 1 }` → walks the index in rating order and filters price on the index keys (no SORT). Check with `explain` that the SORT stage disappeared.
8. *Logistics, a scan every minute per shipment → daily buckets.* `{ shipment_id: "SH9", day: "2026-12-21", scans: [ { t: ISODate(...), location: "Rawalpindi Hub", status: "In transit" } ], count: 1440, lastStatus: "In transit" }` + `createIndex({ shipment_id: 1, day: 1 })` — max 1,440 scans per document, one read per shipment per day, `lastStatus` gives the current status without reading the array.

### Code for every remaining task (Labs 9, 10, 13)
These fill in the parts above that were described in words. The SQL was checked by creating the tables in a test database; the MongoDB code was syntax-checked.

**Lab 9 Scenario 1 Q1 — SQL model** (in Hackolade: target MySQL; or Forward-Engineering → DDL script produces this):
```sql
CREATE TABLE Customers (
  customer_id INT PRIMARY KEY,
  name        VARCHAR(100) NOT NULL,
  email       VARCHAR(100),
  phone       VARCHAR(20)
);
CREATE TABLE Addresses (
  address_id  INT PRIMARY KEY,
  customer_id INT NOT NULL,
  city        VARCHAR(50),
  zip         VARCHAR(10),
  country     VARCHAR(50),
  FOREIGN KEY (customer_id) REFERENCES Customers(customer_id)
);
CREATE TABLE Categories (
  category_id   INT PRIMARY KEY,
  category_name VARCHAR(50) NOT NULL
);
CREATE TABLE Products (
  product_id  INT PRIMARY KEY,
  name        VARCHAR(100) NOT NULL,
  price       DECIMAL(10,2) NOT NULL,
  category_id INT NOT NULL,
  FOREIGN KEY (category_id) REFERENCES Categories(category_id)
);
CREATE TABLE Orders (
  order_id    INT PRIMARY KEY,
  customer_id INT NOT NULL,
  order_date  DATE NOT NULL,
  FOREIGN KEY (customer_id) REFERENCES Customers(customer_id)
);
CREATE TABLE OrderItems (
  order_item_id INT PRIMARY KEY,
  order_id      INT NOT NULL,
  product_id    INT NOT NULL,
  quantity      INT NOT NULL CHECK (quantity >= 1),
  FOREIGN KEY (order_id)   REFERENCES Orders(order_id),
  FOREIGN KEY (product_id) REFERENCES Products(product_id)
);
```

**Lab 13 Task 1 — University SQL model:**
```sql
CREATE TABLE Departments (
  dept_id   INT PRIMARY KEY,
  dept_name VARCHAR(50) NOT NULL
);
CREATE TABLE Students (
  student_id INT PRIMARY KEY,
  name       VARCHAR(100) NOT NULL,
  email      VARCHAR(100)
);
CREATE TABLE Courses (
  course_id    INT PRIMARY KEY,
  title        VARCHAR(100) NOT NULL,
  credit_hours INT NOT NULL,
  dept_id      INT NOT NULL,
  FOREIGN KEY (dept_id) REFERENCES Departments(dept_id)
);
CREATE TABLE Enrollments (
  enrollment_id INT PRIMARY KEY,
  student_id    INT NOT NULL,
  course_id     INT NOT NULL,
  semester      VARCHAR(10) NOT NULL,
  grade         VARCHAR(2),
  FOREIGN KEY (student_id) REFERENCES Students(student_id),
  FOREIGN KEY (course_id)  REFERENCES Courses(course_id)
);
CREATE TABLE Addresses (
  address_id INT PRIMARY KEY,
  student_id INT NOT NULL,
  city       VARCHAR(50),
  zip        VARCHAR(10),
  FOREIGN KEY (student_id) REFERENCES Students(student_id)
);
```

**Lab 9 Scenario 2 Tasks 1–7 and Lab 10 Tasks 1–3 — sample documents and queries:**
```js
// ---- Lab 9 Scenario 2 (hospital) ----
// Task 1: patient with embedded appointments
db.patients.insertOne({
  patient_id: 1, name: "Ayesha Khan", date_of_birth: ISODate("1998-04-12"), gender: "female", phone: "0300-1111111",
  address: { city: "Wah Cantt", zip: "47040" },
  appointments: [
    { appointment_id: 501, appointment_date: ISODate("2026-12-20T10:00:00Z"), status: "completed", reason: "Fever",
      doctor: { doctor_id: 11, name: "Dr. Hamid" }, department: { department_id: 1, name: "General Medicine" } },
    { appointment_id: 502, appointment_date: ISODate("2026-12-28T11:30:00Z"), status: "booked", reason: "Skin rash",
      doctor: { doctor_id: 12, name: "Dr. Sana" }, department: { department_id: 2, name: "Dermatology" } }
  ]
})
// Task 2: doctor with weekly schedule (array of objects)
db.doctors.insertOne({
  doctor_id: 11, name: "Dr. Hamid", specialty: "General Medicine", department_id: 1,
  schedule: [ { day: "Mon", start_time: "09:00", end_time: "13:00" },
              { day: "Wed", start_time: "14:00", end_time: "18:00" } ]
})
// Task 3: prescriptions referenced, medicines embedded
db.prescriptions.insertOne({
  prescription_id: 9001, patient_id: 1, appointment_id: 501, doctor_id: 11, issued_on: ISODate("2026-12-20"),
  medicines: [ { medicine_name: "Paracetamol", dosage: "500 mg twice a day", quantity: 10, days: 5 },
               { medicine_name: "ORS", dosage: "1 sachet after each loose motion", quantity: 6, days: 3 } ]
})
// Task 4: lab reports referenced
db.lab_reports.insertOne({
  report_id: 7001, patient_id: 1, test_type: "CBC", test_date: ISODate("2026-12-20"), ordered_by: 11,
  results: [ { parameter: "Hemoglobin", value: 12.1, unit: "g/dL", reference_range: { min: 12, max: 16 } },
             { parameter: "WBC", value: 11.5, unit: "x10^9/L", reference_range: { min: 4, max: 11 } } ]
})
// Task 5: bills referenced, charges + payments embedded in each bill
db.bills.insertOne({
  bill_id: 3001, patient_id: 1, issued_on: ISODate("2026-12-20"), status: "partial",
  charges:  [ { description: "Consultation", amount: 1500 }, { description: "CBC test", amount: 800 } ],
  payments: [ { payment_id: 1, paid_on: ISODate("2026-12-20"), amount: 1500, method: "cash" } ]
})
// Task 6: departments reference doctors
db.departments.insertOne({ department_id: 1, name: "General Medicine",
  doctor_ids: [11, 13], doctors: [ { doctor_id: 11, name: "Dr. Hamid" }, { doctor_id: 13, name: "Dr. Ali" } ] })
// Task 7: the JSON export to reverse-engineer (save as hospital_export.json, without "db.insertOne")
const hospital_export = {
  patient_id: 2, name: "Ali Ahmed", gender: "male",
  appointments: [ { appointment_id: 601, appointment_date: "2026-12-21", doctor: { doctor_id: 11, name: "Dr. Hamid" } } ],
  prescriptions: [ { prescription_id: 9002, medicines: [ { medicine_name: "Amoxicillin", dosage: "250 mg", quantity: 15 } ] } ],
  lab_reports: [ { report_id: 7002, test_type: "X-Ray", result: "Normal" } ],
  billing: { bills: [ { bill_id: 3002, total: 3000, payments: [ { amount: 3000, method: "card" } ] } ] }
};
// Useful queries on this model
db.patients.find({ "appointments.status": "booked" }, { name: 1, "appointments.$": 1 })
db.prescriptions.find({ patient_id: 1 }).sort({ issued_on: -1 })
db.bills.aggregate([ { $match: { patient_id: 1 } }, { $project: { bill_id: 1, total: { $sum: "$charges.amount" }, paid: { $sum: "$payments.amount" } } } ])

// ---- Lab 10 Task 1 (banking) ----
db.customers.insertOne({ _id: 1, name: "Ali Khan", cnic: "37405-0000000-1", phone: "0300-2222222",
  accounts: [ { account_no: "PK001", type: "savings", balance: 250000 }, { account_no: "PK002", type: "current", balance: 40000 } ] })
db.transactions.insertMany([
  { account_no: "PK001", customer_id: 1, type: "deposit",    amount: 15000, date: ISODate("2026-12-01T10:00:00Z") },
  { account_no: "PK001", customer_id: 1, type: "withdrawal", amount: 5000,  date: ISODate("2026-12-03T12:00:00Z") },
  { account_no: "PK002", customer_id: 1, type: "transfer",   amount: 20000, date: ISODate("2026-12-05T09:30:00Z"), to_account: "PK777" }
])
// ---- Lab 10 Task 2 (e-commerce) ----
db.users.insertOne({ _id: 7, name: "Sara", email: "sara@example.com", address: { city: "Lahore" } })
db.products.insertOne({ _id: 101, name: "Wireless Headphones", description: "Bluetooth over-ear headphones", category: "Electronics", price: 8500, avg_rating: 4.4, review_count: 2 })
db.orders.insertOne({ _id: 5001, user_id: 7, order_date: ISODate("2026-12-10"), status: "delivered",
  items: [ { product_id: 101, name: "Wireless Headphones", price: 8500, qty: 1 } ], total: 8500 })
db.reviews.insertOne({ product_id: 101, user_id: 7, rating: 5, text: "Great sound", date: ISODate("2026-12-12") })
db.reviews.aggregate([ { $group: { _id: "$product_id", reviews: { $sum: 1 } } }, { $sort: { reviews: -1 } }, { $limit: 5 } ]) // most reviewed
// ---- Lab 10 Task 3 (healthcare) ----
db.patients.insertOne({ _id: 12, name: "Usman", age: 54, assigned_doctor_id: 3,
  recent_visits: [ { date: ISODate("2026-12-15"), diagnosis: "Hypertension", doctor_id: 3 } ] })
db.readings.insertOne({ patient_id: 12, timestamp: ISODate("2026-12-22T02:00:00Z"), heart_rate: 128, bp_sys: 150, bp_dia: 95 })
db.patients.find({ assigned_doctor_id: 3 }, { name: 1 })                      // doctor-wise patient list
db.readings.find({ patient_id: 12 }).sort({ timestamp: -1 }).limit(5)          // latest readings
```

### 7b. Other post-mid MongoDB topics (in case a task uses them)
The Drive only has the manuals up to Lab 10, so these come from the post-mid lectures (11–13) rather than a manual.
```js
// $lookup (join) — Lecture 12
db.orders.aggregate([
  { $lookup: { from: "customers", localField: "customer_id", foreignField: "_id", as: "customer" } },
  { $unwind: "$customer" },
  { $project: { _id: 0, order_id: 1, amount: 1, "customer.name": 1 } }
])
// Schema validation ("checks") — Lecture 12
db.createCollection("contacts", { validator: { $jsonSchema: {
  bsonType: "object", required: ["name", "email"],
  properties: { name: { bsonType: "string" }, age: { bsonType: "number", minimum: 18 } } } },
  validationAction: "error" })
db.runCommand({ collMod: "contacts", validator: { $or: [ { phone: { $exists: true } }, { email: { $exists: true } } ] }, validationAction: "warn" })
// Bucket pattern — Lecture 13 (one document per sensor per hour)
db.readings.updateOne(
  { sensor_id: "S1", hour: ISODate("2026-12-21T10:00:00Z"), count: { $lt: 360 } },
  { $push: { measurements: { t: ISODate("2026-12-21T10:05:00Z"), temp: 24.1 } }, $inc: { count: 1, sum_temp: 24.1 } },
  { upsert: true })
// Subset pattern — keep only the latest 10 reviews inside the product
db.products.updateOne({ _id: 1 }, { $push: { recent_reviews: { $each: [ { user: "Ali", stars: 5 } ], $sort: { date: -1 }, $slice: 10 } } })
// Profiler / performance — Lecture 11
db.setProfilingLevel(1, 50)        // log operations slower than 50 ms
db.system.profile.find().sort({ ts: -1 }).limit(5)
db.students.find({ name: "Ali" }).explain("executionStats")
db.students.stats()                // collection + index sizes
// Optimistic concurrency (versioning) and atomic update
db.products.updateOne({ _id: 1, version: 7 }, { $set: { price: 950 }, $inc: { version: 1 } })
db.items.updateOne({ _id: 5, qty: { $gte: 1 } }, { $inc: { qty: -1 } })
// Multi-document transaction (needs a replica set / Atlas)
const s = db.getMongo().startSession();
s.startTransaction({ readConcern: { level: "snapshot" }, writeConcern: { w: "majority" } });
const acc = s.getDatabase("bank").accounts;
acc.updateOne({ _id: "A" }, { $inc: { balance: -500 } });
acc.updateOne({ _id: "B" }, { $inc: { balance: 500 } });
s.commitTransaction();             // or s.abortTransaction()
// Replication / sharding admin commands (Atlas or a local cluster)
rs.status(); rs.conf(); db.hello()
sh.enableSharding("shop"); sh.shardCollection("shop.orders", { customer_id: "hashed" }); sh.status()
// Read preference / write concern on a query
db.orders.find({}).readPref("secondaryPreferred")
db.orders.insertOne({ item: "pen" }, { writeConcern: { w: "majority", j: true } })
```

---

## 8. Oracle APEX SQL (Lab 4)

Open: `http://localhost:8080/ords` (or `/apex`) → workspace login → **SQL Workshop → SQL Commands**. Check tables in **Object Browser**.

```sql
CREATE TABLE Students (
  StudentID  NUMBER PRIMARY KEY,
  FirstName  VARCHAR2(30) NOT NULL,
  LastName   VARCHAR2(30),
  Class      VARCHAR2(10),
  Marks      NUMBER(5,2),
  GPA        NUMBER(3,2),
  Salary     NUMBER(10,2)          -- "currency" type in Oracle = NUMBER(p,2)
);
INSERT INTO Students VALUES (1, 'Ali', 'Khan', 'CS6A', 85, 3.45, 25000);
INSERT INTO Students (StudentID, FirstName, Marks) VALUES (2, 'Sara', 40);
COMMIT;

SELECT * FROM Students;                                   -- Read
UPDATE Students SET Marks = 90 WHERE StudentID = 1;       -- Update
DELETE FROM Students WHERE StudentID = 2;                 -- Delete
```
| Task | Correct Oracle syntax |
|---|---|
| Concatenation | `SELECT FirstName || ' ' || LastName AS FullName FROM Students;` or `CONCAT(FirstName, LastName)` (CONCAT takes exactly 2 args). The manual's `FirstName.concat(LastName)` is **not** valid Oracle. |
| Arithmetic | `SELECT Salary, Salary * 12 AS AnnualSalary FROM Employees;` |
| DESCRIBE | `DESC Students;` (or `DESCRIBE Students;`) |
| DISTINCT | `SELECT DISTINCT FirstName FROM Customers;` and count: `SELECT COUNT(DISTINCT FirstName) FROM Customers;` |
| q-quote | `SELECT q'["FirstName"]' AS Name FROM dual;` · `SELECT q'[Sara's book]' FROM dual;` (lets you use quotes inside text without escaping; escaping way: `'Sara''s'`) |
| IN | `SELECT * FROM Students WHERE Marks IN (10, 20, 30, 40, 50, 60, 65);` |
| BETWEEN | `SELECT * FROM Students WHERE Marks BETWEEN 79 AND 105;` (inclusive both ends) |
| Others | `LIKE 'A%'`, `IS NULL`, `ORDER BY Marks DESC`, `NVL(Marks, 0)`, `UPPER()`, `ROUND(x,2)`, `SYSDATE`, `FETCH FIRST 3 ROWS ONLY` |
| ALTER | `ALTER TABLE Students ADD (Email VARCHAR2(50));` `ALTER TABLE Students MODIFY (FirstName VARCHAR2(50));` `ALTER TABLE Students DROP COLUMN Email;` |

`dual` is Oracle's one-row dummy table — use it to test functions: `SELECT NetPay(100) FROM dual;`

---

## 9. PL/SQL in Oracle APEX (Labs 5 and 7)

**Golden rules (APEX SQL Commands):**
- Run **one** program unit (function / procedure / trigger) at a time; in SQL Scripts end each with `/` on its own line.
- Parameters have **no `@`**; use `p_name IN NUMBER`. Inside a function/procedure use `:=` to assign, `SELECT ... INTO var` to read a value.
- Use `VARCHAR2`, `NUMBER`, `DATE`.
- `IF ... THEN ... ELSIF ... ELSE ... END IF;` (it's **ELSIF**, not ELSEIF).
- Errors: `RAISE_APPLICATION_ERROR(-20001, 'message');` (number between -20000 and -20999).
- See compile errors: `SELECT name, line, position, text FROM user_errors;` (APEX also shows them).
- Run a procedure: `BEGIN proc_name(args); END;` — Oracle has no `EXEC` in APEX SQL Commands.
- Print: `DBMS_OUTPUT.PUT_LINE('text ' || var);` (APEX shows it under the results).

### 9.1 Functions (Lab 5)
General syntax:
```sql
CREATE OR REPLACE FUNCTION func_name (p_x IN NUMBER) RETURN NUMBER IS
  v_result NUMBER;
BEGIN
  v_result := p_x * 2;
  RETURN v_result;
END;
/
SELECT func_name(5) FROM dual;
```
Function vs procedure: a function **must RETURN one value** and can be used inside SELECT; a procedure doesn't return (can use OUT params) and is called in a BEGIN…END block.

**Net pay (manual example):**
```sql
CREATE OR REPLACE FUNCTION NetPay (p_sal IN NUMBER) RETURN NUMBER IS
  v_np NUMBER;
BEGIN
  IF p_sal < 150 THEN v_np := p_sal;
  ELSE v_np := p_sal - (0.10 * p_sal);
  END IF;
  RETURN v_np;
END;
/
SELECT NetPay(100) AS Net_Pay FROM dual;   -- 100
SELECT NetPay(4000) AS Net_Pay FROM dual;  -- 3600
```

**Task 1 – MaxOfTwo / Task 2 – MinOfTwo**
```sql
CREATE OR REPLACE FUNCTION MaxOfTwo (p_a IN NUMBER, p_b IN NUMBER) RETURN NUMBER IS
BEGIN
  IF p_a > p_b THEN RETURN p_a; ELSE RETURN p_b; END IF;
END;
/
SELECT MaxOfTwo(10,25), MaxOfTwo(50,20), MaxOfTwo(7,7) FROM dual;   -- 25 | 50 | 7

CREATE OR REPLACE FUNCTION MinOfTwo (p_a IN NUMBER, p_b IN NUMBER) RETURN NUMBER IS
BEGIN
  IF p_a < p_b THEN RETURN p_a; ELSE RETURN p_b; END IF;   -- equal → returns p_b (same value)
END;
/
SELECT MinOfTwo(10,25), MinOfTwo(50,20), MinOfTwo(-5,3), MinOfTwo(7,7) FROM dual;  -- 10 | 20 | -5 | 7
```
**Task 3 – NetSalary**
```sql
CREATE OR REPLACE FUNCTION NetSalary (p_sal IN NUMBER) RETURN NUMBER IS
BEGIN
  IF p_sal < 30000 THEN RETURN p_sal;
  ELSIF p_sal < 60000 THEN RETURN p_sal - p_sal * 0.05;
  ELSE RETURN p_sal - p_sal * 0.10;
  END IF;
END;
/
SELECT NetSalary(25000), NetSalary(50000), NetSalary(80000) FROM dual;  -- 25000 | 47500 | 72000
```
**Task 4 – GetGrade / Task 5 – CheckResult**
```sql
CREATE OR REPLACE FUNCTION GetGrade (p_marks IN NUMBER) RETURN VARCHAR2 IS
BEGIN
  IF    p_marks >= 80 THEN RETURN 'A';
  ELSIF p_marks >= 70 THEN RETURN 'B';
  ELSIF p_marks >= 60 THEN RETURN 'C';
  ELSIF p_marks >= 50 THEN RETURN 'D';
  ELSE RETURN 'F';
  END IF;
END;
/
SELECT GetGrade(92), GetGrade(75), GetGrade(63), GetGrade(55), GetGrade(30) FROM dual;  -- A | B | C | D | F

CREATE OR REPLACE FUNCTION CheckResult (p_marks IN NUMBER) RETURN VARCHAR2 IS
BEGIN
  IF p_marks >= 50 THEN RETURN 'PASS'; ELSE RETURN 'FAIL'; END IF;
END;
/
SELECT CheckResult(75), CheckResult(42) FROM dual;  -- PASS | FAIL
```
**Task 6 – GetEmployeeSalary / Task 7 – AnnualSalary** (functions that read a table)
```sql
CREATE TABLE Employee (id NUMBER PRIMARY KEY, fname VARCHAR2(50), gender VARCHAR2(10), salary NUMBER);
INSERT INTO Employee VALUES (101, 'Ali', 'Male', 50000);
INSERT INTO Employee VALUES (102, 'Sara', 'Female', 65000);
INSERT INTO Employee VALUES (103, 'Ahmed', 'Male', 55000);
INSERT INTO Employee VALUES (104, 'Ayesha', 'Female', 70000);
INSERT INTO Employee VALUES (105, 'Hira', 'Female', 30000);
COMMIT;

CREATE OR REPLACE FUNCTION GetEmployeeSalary (p_id IN NUMBER) RETURN NUMBER IS
  v_sal Employee.salary%TYPE;
BEGIN
  SELECT salary INTO v_sal FROM Employee WHERE id = p_id;
  RETURN v_sal;
EXCEPTION
  WHEN NO_DATA_FOUND THEN RETURN NULL;     -- no such employee
END;
/
SELECT GetEmployeeSalary(101) FROM dual;   -- 50000

CREATE OR REPLACE FUNCTION AnnualSalary (p_id IN NUMBER) RETURN NUMBER IS
  v_sal NUMBER;
BEGIN
  SELECT salary INTO v_sal FROM Employee WHERE id = p_id;
  RETURN v_sal * 12;
EXCEPTION
  WHEN NO_DATA_FOUND THEN RETURN NULL;
END;
/
SELECT AnnualSalary(102) FROM dual;        -- 780000
SELECT id, fname, AnnualSalary(id) AS annual FROM Employee;   -- function inside a query
```
**Task 8 – Table function (object type + collection type + TABLE())**
```sql
CREATE OR REPLACE TYPE Employee_Obj AS OBJECT (id NUMBER, fname VARCHAR2(50), gender VARCHAR2(10), salary NUMBER);
/
CREATE OR REPLACE TYPE Employee_Table AS TABLE OF Employee_Obj;
/
CREATE OR REPLACE FUNCTION GetEmployeeByID (p_id IN NUMBER) RETURN Employee_Table AS
  v_emps Employee_Table;
BEGIN
  SELECT Employee_Obj(id, fname, gender, salary)
  BULK COLLECT INTO v_emps
  FROM Employee WHERE id = p_id;
  RETURN v_emps;
END;
/
SELECT * FROM TABLE(GetEmployeeByID(101));
-- ID  FNAME  GENDER  SALARY
-- 101 Ali    Male    50000
```
Order matters: object type → collection type → function. `BULK COLLECT INTO` fills the collection with many rows at once.

**Task 9 – CalculateGPA / Task 10 – GetClassification**
```sql
CREATE TABLE Student (studID NUMBER PRIMARY KEY, fname VARCHAR2(50), gender CHAR(1));
CREATE TABLE Stud_Grade (studID NUMBER REFERENCES Student(studID), courseNo VARCHAR2(10),
                         CourseTitle VARCHAR2(50), CrHr NUMBER, Grade NUMBER(3,2));
INSERT INTO Student VALUES (1, 'Ali', 'M');
INSERT INTO Student VALUES (2, 'Sara', 'F');
INSERT INTO Stud_Grade VALUES (1, 'CSC316', 'ADB', 3, 4.0);
INSERT INTO Stud_Grade VALUES (1, 'CSC354', 'ML', 3, 3.0);
INSERT INTO Stud_Grade VALUES (1, 'CSC301', 'Networks', 4, 2.5);
INSERT INTO Stud_Grade VALUES (2, 'CSC316', 'ADB', 3, 3.5);
INSERT INTO Stud_Grade VALUES (2, 'CSC354', 'ML', 3, 3.0);
COMMIT;

CREATE OR REPLACE FUNCTION CalculateGPA (p_id IN NUMBER) RETURN NUMBER IS
  v_gpa NUMBER;
BEGIN
  SELECT SUM(CrHr * Grade) / SUM(CrHr) INTO v_gpa FROM Stud_Grade WHERE studID = p_id;
  RETURN ROUND(v_gpa, 2);
END;
/
SELECT CalculateGPA(1), CalculateGPA(2) FROM dual;   -- 3.1 | 3.25
-- student 1: (3*4 + 3*3 + 4*2.5) / 10 = 31/10 = 3.10 ; student 2: (10.5 + 9)/6 = 3.25

CREATE OR REPLACE FUNCTION GetClassification (p_gpa IN NUMBER) RETURN VARCHAR2 IS
BEGIN
  IF    p_gpa >= 3.50 THEN RETURN 'Excellent';
  ELSIF p_gpa >= 3.00 THEN RETURN 'Very Good';
  ELSIF p_gpa >= 2.50 THEN RETURN 'Good';
  ELSIF p_gpa >= 2.00 THEN RETURN 'Satisfactory';
  ELSE RETURN 'Probation';
  END IF;
END;
/
SELECT GetClassification(CalculateGPA(1)) FROM dual;  -- Very Good
```
(An aggregate over zero rows gives NULL with `SELECT ... INTO`, so no NO_DATA_FOUND here.)

**Tasks 11–13 – Library**
```sql
CREATE TABLE Publisher (PublisherID NUMBER PRIMARY KEY, Publisher_Name VARCHAR2(100), City VARCHAR2(50));
CREATE TABLE Book (ISBN VARCHAR2(20) PRIMARY KEY, BookTitle VARCHAR2(100), Unit_Price NUMBER(10,2),
                   PublisherID NUMBER REFERENCES Publisher(PublisherID));
CREATE TABLE Author (AuthorID NUMBER PRIMARY KEY, Fname VARCHAR2(50), Gender CHAR(1), Qualification VARCHAR2(100));
CREATE TABLE Book_Author (ISBN VARCHAR2(20) REFERENCES Book(ISBN), AuthorID NUMBER REFERENCES Author(AuthorID), PublishDate DATE);

CREATE OR REPLACE FUNCTION AverageBookPrice RETURN NUMBER IS
  v_avg NUMBER;
BEGIN
  SELECT AVG(Unit_Price) INTO v_avg FROM Book;
  RETURN v_avg;
END;
/
SELECT AverageBookPrice() FROM dual;

CREATE OR REPLACE FUNCTION AveragePriceByPublisher (p_pub IN NUMBER) RETURN NUMBER IS
  v_avg NUMBER;
BEGIN
  SELECT AVG(Unit_Price) INTO v_avg FROM Book WHERE PublisherID = p_pub;
  RETURN v_avg;
END;
/
CREATE OR REPLACE FUNCTION TotalBooksByAuthor (p_author IN NUMBER) RETURN NUMBER IS
  v_cnt NUMBER;
BEGIN
  SELECT COUNT(*) INTO v_cnt FROM Book_Author WHERE AuthorID = p_author;
  RETURN v_cnt;
END;
/
-- Average price of books by MALE authors (manual example, Oracle version)
CREATE OR REPLACE FUNCTION AvgPriceMaleAuthors RETURN NUMBER IS
  v_avg NUMBER;
BEGIN
  SELECT AVG(b.Unit_Price) INTO v_avg
  FROM Book b JOIN Book_Author ba ON b.ISBN = ba.ISBN
              JOIN Author a ON ba.AuthorID = a.AuthorID
  WHERE a.Gender = 'M';
  RETURN v_avg;
END;
/
```
**Same thing in SQL Server and MySQL (in case they ask "write in SQL Server"):**
```sql
-- SQL Server scalar
CREATE FUNCTION dbo.MaxOfTwo(@a INT, @b INT) RETURNS INT AS
BEGIN  IF @a > @b RETURN @a;  RETURN @b;  END;
SELECT dbo.MaxOfTwo(10, 25);                      -- schema prefix dbo. is REQUIRED when calling
-- SQL Server inline table-valued
CREATE FUNCTION dbo.GetEmployeeByID(@id INT) RETURNS TABLE AS
RETURN ( SELECT * FROM Employee WHERE id = @id );
SELECT * FROM dbo.GetEmployeeByID(11);
-- SQL Server multi-statement table-valued
CREATE FUNCTION dbo.GetEmployeeNames(@id INT) RETURNS @report TABLE (fname VARCHAR(50)) AS
BEGIN  INSERT INTO @report SELECT fname FROM Employee WHERE id = @id;  RETURN;  END;
-- MySQL
DELIMITER $$
CREATE FUNCTION NetPay(p_sal DECIMAL(10,2)) RETURNS DECIMAL(10,2) DETERMINISTIC
BEGIN
  DECLARE v_np DECIMAL(10,2);
  IF p_sal < 150 THEN SET v_np = p_sal; ELSE SET v_np = p_sal - 0.10 * p_sal; END IF;
  RETURN v_np;
END$$
DELIMITER ;
```

### 9.2 Stored procedures + exceptions (Lab 7)
```sql
CREATE OR REPLACE PROCEDURE proc_name (p_in IN NUMBER, p_out OUT NUMBER) AS
  v_local NUMBER;
BEGIN
  -- statements
  p_out := p_in * 2;
EXCEPTION
  WHEN NO_DATA_FOUND THEN ...      -- SELECT INTO found 0 rows
  WHEN TOO_MANY_ROWS THEN ...      -- SELECT INTO found >1 rows
  WHEN ZERO_DIVIDE THEN ...
  WHEN DUP_VAL_ON_INDEX THEN ...   -- duplicate primary key / unique
  WHEN OTHERS THEN RAISE;          -- never "WHEN OTHERS THEN NULL"
END proc_name;
/
BEGIN proc_name(5, :x); END;       -- or with a declared variable:
DECLARE v NUMBER; BEGIN proc_name(5, v); DBMS_OUTPUT.PUT_LINE(v); END;
DROP PROCEDURE proc_name;
```
Parameter modes: **IN** (default, read-only), **OUT** (returns value), **IN OUT** (both). `%TYPE` copies a column's type: `p_gender IN patient.gender%TYPE`. `SQL%ROWCOUNT` = rows affected by the last DML; `SQL%FOUND` / `SQL%NOTFOUND`.

Setup tables used below (from the manual):
```sql
CREATE TABLE patient (pat_id NUMBER GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
  fname VARCHAR2(50) NOT NULL, gender VARCHAR2(10), address VARCHAR2(100));
CREATE TABLE doctor (doctor_id NUMBER GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
  doctor_name VARCHAR2(80) NOT NULL, specialty VARCHAR2(60));
CREATE TABLE treatment (treatment_id NUMBER GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
  pat_id NUMBER NOT NULL REFERENCES patient(pat_id), doctor_id NUMBER REFERENCES doctor(doctor_id),
  diagnosis VARCHAR2(80) NOT NULL, treatment_date DATE DEFAULT SYSDATE);
CREATE TABLE employee (emp_id NUMBER PRIMARY KEY, emp_name VARCHAR2(80) NOT NULL,
  gender VARCHAR2(10), salary NUMBER(10,2) NOT NULL);
CREATE TABLE course (cno NUMBER PRIMARY KEY, ctitle VARCHAR2(100) NOT NULL, crhr NUMBER(2) NOT NULL);
```
Solved manual examples to remember: search malaria patients by gender/address (cursor FOR loop + DBMS_OUTPUT), raise pocket money ×1.5 if GPA > 3.75 (UPDATE + `SQL%ROWCOUNT`), add_employee rejecting salary > 100000, divide_numbers with `ZERO_DIVIDE`.

**Lab 7 solved examples 1–6 (the manual's own code, Oracle):**
```sql
-- Ex 1: malaria patients by gender and address
CREATE OR REPLACE PROCEDURE sp_malaria_patients (p_gender IN patient.gender%TYPE, p_address IN patient.address%TYPE) AS
BEGIN
  FOR r IN (SELECT DISTINCT p.pat_id, p.fname FROM patient p JOIN treatment t ON t.pat_id = p.pat_id
            WHERE UPPER(t.diagnosis) = 'MALARIA' AND UPPER(p.gender) = UPPER(p_gender)
              AND UPPER(p.address) = UPPER(p_address) ORDER BY p.pat_id) LOOP
    DBMS_OUTPUT.PUT_LINE('Patient ID: ' || r.pat_id || ', Name: ' || r.fname);
  END LOOP;
END sp_malaria_patients;
/
BEGIN sp_malaria_patients('Female', 'AA'); END;   -- Patient ID: 1, Name: Ayesha Khan / Patient ID: 3, Name: Sara Noor
/
-- Ex 2: raise pocket money 50% if GPA > 3.75
CREATE TABLE student (student_id NUMBER PRIMARY KEY, student_name VARCHAR2(60), department VARCHAR2(40), gpa NUMBER(3,2), pocket_money NUMBER);
CREATE OR REPLACE PROCEDURE raise_pocket_money (p_student_id IN student.student_id%TYPE) AS
BEGIN
  UPDATE student SET pocket_money = pocket_money * 1.5 WHERE student_id = p_student_id AND gpa > 3.75;
  IF SQL%ROWCOUNT = 0 THEN
    RAISE_APPLICATION_ERROR(-20001, 'Student not found or GPA is not above 3.75.');
  END IF;
END raise_pocket_money;
/
-- Ex 3: Great Distinction = GPA >= 3.50 and < 3.75
CREATE OR REPLACE PROCEDURE show_great_distinction AS
BEGIN
  FOR r IN (SELECT student_name, department FROM student WHERE gpa >= 3.50 AND gpa < 3.75 ORDER BY student_name) LOOP
    DBMS_OUTPUT.PUT_LINE(r.student_name || ' - ' || r.department);
  END LOOP;
END show_great_distinction;
/
-- Ex 4: add_employee, reject salary > 100000 or < 0
CREATE OR REPLACE PROCEDURE add_employee (p_emp_id IN employee.emp_id%TYPE, p_emp_name IN employee.emp_name%TYPE,
                                          p_gender IN employee.gender%TYPE, p_salary IN employee.salary%TYPE) AS
BEGIN
  IF p_salary > 100000 THEN RAISE_APPLICATION_ERROR(-20002, 'Salary cannot exceed 100000.');
  ELSIF p_salary < 0 THEN RAISE_APPLICATION_ERROR(-20003, 'Salary cannot be negative.');
  END IF;
  INSERT INTO employee (emp_id, emp_name, gender, salary) VALUES (p_emp_id, p_emp_name, p_gender, p_salary);
END add_employee;
/
BEGIN add_employee(3, 'Hira', 'Female', 95000); END;    -- inserted
/
BEGIN add_employee(4, 'Bilal', 'Male', 150000); END;    -- ORA-20002: Salary cannot exceed 100000.
/
-- Ex 5: refuse deleting female employees
CREATE OR REPLACE PROCEDURE delete_employee_by_gender (p_gender IN employee.gender%TYPE) AS
BEGIN
  IF UPPER(p_gender) = 'FEMALE' THEN
    RAISE_APPLICATION_ERROR(-20004, 'Deletion of female employee records is not permitted.');
  END IF;
  DELETE FROM employee WHERE UPPER(gender) = UPPER(p_gender);
  IF SQL%ROWCOUNT = 0 THEN RAISE_APPLICATION_ERROR(-20005, 'No matching employees found.'); END IF;
END delete_employee_by_gender;
/
-- Ex 6: divide safely
CREATE OR REPLACE PROCEDURE divide_numbers (p_numerator IN NUMBER, p_denominator IN NUMBER) AS
  v_result NUMBER;
BEGIN
  v_result := p_numerator / p_denominator;
  DBMS_OUTPUT.PUT_LINE('Result = ' || v_result);
EXCEPTION
  WHEN ZERO_DIVIDE THEN RAISE_APPLICATION_ERROR(-20006, 'Cannot divide by zero.');
END divide_numbers;
/
BEGIN divide_numbers(20, 4); END;   -- Result = 5
/
BEGIN divide_numbers(20, 0); END;   -- ORA-20006: Cannot divide by zero.
/
```
Examples 7–10 (salary triggers, course credit audit, compound trigger) are in section 9.3.

Cursor FOR loop pattern (most common in procedures that "display" rows):
```sql
FOR r IN (SELECT pat_id, fname FROM patient WHERE gender = p_gender) LOOP
  DBMS_OUTPUT.PUT_LINE('Patient ID: ' || r.pat_id || ', Name: ' || r.fname);
END LOOP;
```

**Task Set 1 — solved**
```sql
-- 1. add_doctor with validation
CREATE OR REPLACE PROCEDURE add_doctor (p_name IN doctor.doctor_name%TYPE,
                                        p_spec IN doctor.specialty%TYPE) AS
BEGIN
  IF p_name IS NULL OR TRIM(p_name) IS NULL THEN       -- '' is NULL in Oracle
    RAISE_APPLICATION_ERROR(-20020, 'Doctor name cannot be blank.');
  END IF;
  INSERT INTO doctor (doctor_name, specialty) VALUES (p_name, p_spec);
  DBMS_OUTPUT.PUT_LINE('Doctor added: ' || p_name);
END add_doctor;
/
BEGIN add_doctor('Dr. Amna', 'Cardiology'); END;   -- works
BEGIN add_doctor('   ', 'ENT'); END;               -- ORA-20020: Doctor name cannot be blank.

-- 2. Show a patient; error if not found
CREATE OR REPLACE PROCEDURE show_patient (p_id IN patient.pat_id%TYPE) AS
  v_name patient.fname%TYPE;
  v_addr patient.address%TYPE;
BEGIN
  SELECT fname, address INTO v_name, v_addr FROM patient WHERE pat_id = p_id;
  DBMS_OUTPUT.PUT_LINE('Name: ' || v_name || ', Address: ' || v_addr);
EXCEPTION
  WHEN NO_DATA_FOUND THEN
    RAISE_APPLICATION_ERROR(-20021, 'Patient ' || p_id || ' does not exist.');
END show_patient;
/
BEGIN show_patient(1); END;     -- Name: Ayesha Khan, Address: AA
BEGIN show_patient(99); END;    -- ORA-20021: Patient 99 does not exist.

-- 3. Count patients with a diagnosis
CREATE OR REPLACE PROCEDURE count_diagnosis (p_diag IN treatment.diagnosis%TYPE) AS
  v_cnt NUMBER;
BEGIN
  SELECT COUNT(DISTINCT pat_id) INTO v_cnt FROM treatment WHERE UPPER(diagnosis) = UPPER(p_diag);
  DBMS_OUTPUT.PUT_LINE(p_diag || ': ' || v_cnt || ' patient(s)');
END count_diagnosis;
/
BEGIN count_diagnosis('Malaria'); END;   -- Malaria: 2 patient(s)   (with the manual's sample data)

-- 4. Increase salary by a percentage (0–20 only)
CREATE OR REPLACE PROCEDURE increase_salary (p_emp_id IN employee.emp_id%TYPE, p_pct IN NUMBER) AS
BEGIN
  IF p_pct < 0 THEN
    RAISE_APPLICATION_ERROR(-20022, 'Percentage cannot be negative.');
  ELSIF p_pct > 20 THEN
    RAISE_APPLICATION_ERROR(-20023, 'Increase cannot exceed 20%.');
  END IF;
  UPDATE employee SET salary = salary + salary * p_pct / 100 WHERE emp_id = p_emp_id;
  IF SQL%ROWCOUNT = 0 THEN
    RAISE_APPLICATION_ERROR(-20024, 'Employee not found.');
  END IF;
END increase_salary;
/
BEGIN increase_salary(1, 10); END;   -- 85000 → 93500
```
(If the "prevent salary update" trigger from the manual is still enabled, task 4 will fail — `ALTER TRIGGER trg_prevent_salary_update DISABLE;`)

### 9.3 Triggers (Lab 7)
```sql
CREATE OR REPLACE TRIGGER trg_name
BEFORE | AFTER  INSERT OR UPDATE [OF col] OR DELETE  ON table_name
FOR EACH ROW                      -- row-level (needed for :OLD/:NEW)
[WHEN (NEW.col > 0)]              -- in WHEN clause: NO colon before NEW/OLD
BEGIN
  IF INSERTING THEN ... ELSIF UPDATING THEN ... ELSIF DELETING THEN ... END IF;
  -- :NEW.col (insert/update), :OLD.col (update/delete)
END;
/
ALTER TRIGGER trg_name DISABLE;   ALTER TRIGGER trg_name ENABLE;   DROP TRIGGER trg_name;
SELECT trigger_name, table_name, status FROM user_triggers;
```
| | :OLD | :NEW |
|---|---|---|
| INSERT | NULL | new row |
| UPDATE | row before | row after |
| DELETE | deleted row | NULL |

BEFORE triggers can change `:NEW` values (e.g. `:NEW.ename := UPPER(:NEW.ename);`) and validate; AFTER triggers are for audit/logging. Statement-level (no FOR EACH ROW) fires once per statement and can't use :OLD/:NEW. You can't `COMMIT` inside a trigger.

**Task 2 — solved**
```sql
-- 5. No negative salary
CREATE OR REPLACE TRIGGER trg_salary_nonnegative
BEFORE INSERT OR UPDATE OF salary ON employee
FOR EACH ROW
BEGIN
  IF :NEW.salary < 0 THEN
    RAISE_APPLICATION_ERROR(-20030, 'Salary cannot be negative.');
  END IF;
END;
/
INSERT INTO employee VALUES (10, 'Test', 'Male', -500);   -- ORA-20030

-- 6. Salary audit
CREATE TABLE employee_audit (
  audit_id NUMBER GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
  emp_id NUMBER, old_salary NUMBER(10,2), new_salary NUMBER(10,2),
  change_date DATE, changed_by VARCHAR2(128));

CREATE OR REPLACE TRIGGER trg_salary_audit
AFTER UPDATE OF salary ON employee
FOR EACH ROW
WHEN (OLD.salary <> NEW.salary)
BEGIN
  INSERT INTO employee_audit (emp_id, old_salary, new_salary, change_date, changed_by)
  VALUES (:OLD.emp_id, :OLD.salary, :NEW.salary, SYSDATE, USER);
END;
/
UPDATE employee SET salary = 90000 WHERE emp_id = 1;
SELECT * FROM employee_audit;      -- 1 | 85000 | 90000 | today | your schema name

-- 7. Primary key of course cannot change
CREATE OR REPLACE TRIGGER trg_course_pk_lock
BEFORE UPDATE OF cno ON course
FOR EACH ROW
BEGIN
  IF :OLD.cno <> :NEW.cno THEN
    RAISE_APPLICATION_ERROR(-20031, 'Course number cannot be changed.');
  END IF;
END;
/
UPDATE course SET cno = 999 WHERE cno = 101;   -- ORA-20031

-- 8. Patient audit before delete
CREATE TABLE patient_audit (
  audit_id NUMBER GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
  pat_id NUMBER, fname VARCHAR2(50), gender VARCHAR2(10), address VARCHAR2(100),
  deleted_on DATE, deleted_by VARCHAR2(128));

CREATE OR REPLACE TRIGGER trg_patient_delete_audit
BEFORE DELETE ON patient
FOR EACH ROW
BEGIN
  INSERT INTO patient_audit (pat_id, fname, gender, address, deleted_on, deleted_by)
  VALUES (:OLD.pat_id, :OLD.fname, :OLD.gender, :OLD.address, SYSDATE, USER);
END;
/
-- A patient that has treatment rows can't be deleted (ORA-02292 child record found):
DELETE FROM treatment WHERE pat_id = 3;
DELETE FROM patient WHERE pat_id = 3;
SELECT * FROM patient_audit;

-- 9. Credit hours must be 1–6
CREATE OR REPLACE TRIGGER trg_course_crhr_range
BEFORE INSERT OR UPDATE OF crhr ON course
FOR EACH ROW
BEGIN
  IF :NEW.crhr NOT BETWEEN 1 AND 6 THEN
    RAISE_APPLICATION_ERROR(-20032, 'Credit hours must be between 1 and 6.');
  END IF;
END;
/
UPDATE course SET crhr = 8 WHERE cno = 102;   -- ORA-20032
```
Manual Examples 7 and 9 (Example 8 is the same as Task 5 above):
```sql
-- Ex 7: block every salary update
CREATE OR REPLACE TRIGGER trg_prevent_salary_update
BEFORE UPDATE OF salary ON employee
FOR EACH ROW
BEGIN
  RAISE_APPLICATION_ERROR(-20010, 'Salary updates are not permitted.');
END trg_prevent_salary_update;
/
UPDATE employee SET salary = salary + 1000 WHERE emp_id = 1;   -- ORA-20010 (disable it before Task 4/6: ALTER TRIGGER trg_prevent_salary_update DISABLE;)

-- Ex 9: audit course credit-hour changes (course_audit table from the setup)
CREATE OR REPLACE TRIGGER trg_course_credit_audit
BEFORE UPDATE OF crhr ON course
FOR EACH ROW
WHEN (OLD.crhr <> NEW.crhr)
BEGIN
  INSERT INTO course_audit (cno, ctitle, crhr, audit_date, changed_by)
  VALUES (:OLD.cno, :OLD.ctitle, :OLD.crhr, SYSDATE, USER);
END trg_course_credit_audit;
/
UPDATE course SET crhr = 5 WHERE cno = 101;
SELECT * FROM course_audit ORDER BY audit_id;   -- 101 | Database Systems | 3 | today | your schema
```
Example 10 — the compound trigger limiting deletes to 5 rows per statement (create a BOOKS table first):
```sql
CREATE OR REPLACE TRIGGER trg_limit_book_delete
FOR DELETE ON books
COMPOUND TRIGGER
  g_count PLS_INTEGER := 0;
  AFTER EACH ROW IS BEGIN g_count := g_count + 1; END AFTER EACH ROW;
  AFTER STATEMENT IS BEGIN
    IF g_count > 5 THEN RAISE_APPLICATION_ERROR(-20012, 'Cannot delete more than five books at once.'); END IF;
  END AFTER STATEMENT;
END trg_limit_book_delete;
/
```

---

## 10. Common mistakes (check before you submit)

**MongoDB**
- `$` missing on operators (`{cgpa: {gt: 3}}` ✗) or on field references in aggregation (`{$avg: "cgpa"}` ✗ → `"$cgpa"`).
- Dotted field names not in quotes: `{address.area: "DHA"}` is a syntax error → `{"address.area": "DHA"}`.
- Two conditions on the same field written as two keys (`{age:{$gt:20}, age:{$lt:30}}` — the second overwrites the first) → `{age:{$gt:20,$lt:30}}`.
- `$size` with a range (`{$size: {$gt: 1}}` ✗) → use `"arr.1": {$exists: true}`.
- `$all` vs `$in`: "both skills" = `$all`; "either" = `$in`.
- `sort({age: "desc"})` ✗ → `sort({age: -1})`.
- Number stored as string (`"100"`) won't match numeric comparisons.
- `$count` stage gives one document; `countDocuments()` gives a number.
- Paste the **output** (or screenshot) with every query — the manuals ask for "queries and screenshot of output".
- In OneCompiler, the editor runs the whole script: put `insertMany` first, then each query wrapped in `printjson(...)` or `db.x.find().toArray()` so the output shows.

**Oracle PL/SQL**
- Missing `;` after `END IF`, `END LOOP`, `END`.
- `ELSEIF` ✗ → `ELSIF`. `=` for assignment ✗ → `:=`.
- `@param` (SQL Server style) in Oracle ✗.
- `SELECT` inside PL/SQL without `INTO` ✗.
- Running two `CREATE OR REPLACE` units at once in SQL Commands — run them one by one.
- `WHEN` clause of a trigger uses `NEW.col` (no colon); the body uses `:NEW.col`.
- Error codes must be −20000 to −20999.
- "Warning: compiled with errors" → `SELECT * FROM user_errors;` fix and re-run.
- `VARCHAR2(2)` gender column and then inserting `'Female'` → ORA-12899 value too large.
- Forgetting `COMMIT;` after inserts (data disappears in a new session).

---

## 11. Practice paper (timed: 90 minutes) — with answers and expected output

### Part A — MongoDB (load this first)
```js
use UniversityDB
db.students.insertMany([
 {_id:1,student_id:101,name:"Ali Khan",department:"CS",semester:6,cgpa:3.45,age:22,city:"Lahore",skills:["MongoDB","Python","SQL"],fee_status:"Paid",address:{area:"DHA",zip:54000}},
 {_id:2,student_id:102,name:"Sara Ahmed",department:"CS",semester:6,cgpa:3.82,age:21,city:"Islamabad",skills:["Python","ML"],fee_status:"Paid",address:{area:"F-10"}},
 {_id:3,student_id:103,name:"Usman Tariq",department:"SE",semester:4,cgpa:2.30,age:20,city:"Karachi",skills:["Java"],fee_status:"Unpaid",address:{area:"Clifton",zip:75600}},
 {_id:4,student_id:104,name:"Ayesha Noor",department:"CS",semester:8,cgpa:2.40,age:23,city:"Lahore",skills:["MongoDB","Java","SQL"],fee_status:"Unpaid",address:{area:"Gulberg",zip:54660}},
 {_id:5,student_id:105,name:"Hamza Ali",department:"AI",semester:2,cgpa:3.10,age:19,city:"Wah",skills:["Python"],fee_status:"Paid",address:{area:"Lalarukh"}},
 {_id:6,student_id:106,name:"Fatima Zahra",department:"SE",semester:6,cgpa:3.65,age:22,city:"Islamabad",skills:["MongoDB","React"],fee_status:"Paid",address:{area:"G-11",zip:44000}},
 {_id:7,student_id:107,name:"Bilal Hassan",department:"CS",semester:4,cgpa:1.95,age:21,city:"Rawalpindi",skills:[],fee_status:"Unpaid",address:{area:"Saddar"}},
 {_id:8,student_id:108,name:"Zainab Raza",department:"AI",semester:6,cgpa:3.90,age:22,city:"Lahore",skills:["Python","ML","MongoDB"],fee_status:"Paid",address:{area:"DHA",zip:54000}}
])
```
Try each one yourself first, then check. (Outputs below were checked by running the queries; projections show names only to keep them short.)

| # | Question | Answer | Expected result |
|---|---|---|---|
| 1 | Students in CS | `db.students.find({department:"CS"},{_id:0,name:1})` | Ali Khan, Sara Ahmed, Ayesha Noor, Bilal Hassan (4) |
| 2 | CGPA > 3.5 with name and cgpa | `find({cgpa:{$gt:3.5}},{_id:0,name:1,cgpa:1})` | Sara 3.82, Fatima 3.65, Zainab 3.9 |
| 3 | Need counselling: CGPA < 2.5 and semester > 4 | `find({cgpa:{$lt:2.5},semester:{$gt:4}})` | Ayesha Noor |
| 4 | Semester exactly 6 using `$eq` | `find({semester:{$eq:6}})` | Ali, Sara, Fatima, Zainab (4) |
| 5 | CS **and** Paid; show id, name, dept, cgpa, fee | `find({department:"CS",fee_status:"Paid"},{_id:0,student_id:1,name:1,department:1,cgpa:1,fee_status:1})` | 101 Ali Khan 3.45, 102 Sara Ahmed 3.82 |
| 6 | Lahore or Islamabad, age ≥ 22 | `find({city:{$in:["Lahore","Islamabad"]},age:{$gte:22}})` | Ali, Ayesha, Fatima, Zainab |
| 7 | Skilled in both MongoDB and Python | `find({skills:{$all:["MongoDB","Python"]}})` | Ali Khan, Zainab Raza |
| 8 | No MongoDB skill | `find({skills:{$ne:"MongoDB"}})` | Sara, Usman, Hamza, Bilal (empty array counts) |
| 9 | Zip code exists | `find({"address.zip":{$exists:true}})` | Ali, Usman, Ayesha, Fatima, Zainab (5) |
| 10 | At least two skills | `find({"skills.1":{$exists:true}})` | Ali, Sara, Ayesha, Fatima, Zainab (5) |
| 11 | Name starts with A **or** ends with "a" | `find({$or:[{name:/^A/},{name:/a$/}]})` | Ali Khan, Ayesha Noor, Fatima Zahra, Zainab Raza |
| 12 | Top 3 by CGPA | `find({},{_id:0,name:1,cgpa:1}).sort({cgpa:-1}).limit(3)` | Zainab 3.9, Sara 3.82, Fatima 3.65 |
| 13 | Page 2 (3 per page) sorted by age then name | `find({},{_id:0,name:1,age:1}).sort({age:1,name:1}).skip(3).limit(3)` | Sara 21, Ali 22, Fatima 22 |
| 14 | Students with no skills | `find({skills:{$size:0}})` | Bilal Hassan |
| 15 | Neither in Lahore nor Paid | `find({$nor:[{city:"Lahore"},{fee_status:"Paid"}]})` | Usman Tariq, Bilal Hassan |
| 16 | How many in semester 6 | `db.students.countDocuments({semester:6})` | 4 |
| 17 | Student 107 moved to Islamabad | `updateOne({student_id:107},{$set:{city:"Islamabad"}})` | `matchedCount: 1, modifiedCount: 1` |
| 18 | Add "Docker" to Ali's skills | `updateOne({name:"Ali Khan"},{$push:{skills:"Docker"}})` | Ali's skills now 4 items |
| 19 | Delete unpaid students in semester 4 | `deleteMany({fee_status:"Unpaid",semester:4})` | `deletedCount: 2` (Usman, Bilal) — run this last |

**Aggregation** (run on the original 8 documents)

| # | Question | Pipeline | Expected result |
|---|---|---|---|
| A1 | Students and average CGPA per department | `[{$group:{_id:"$department",total:{$sum:1},avgCgpa:{$avg:"$cgpa"}}},{$sort:{_id:1}}]` | AI 2 / 3.5 · CS 4 / 2.905 · SE 2 / 2.975 |
| A2 | Students per skill | `[{$unwind:"$skills"},{$group:{_id:"$skills",n:{$sum:1}}},{$sort:{n:-1,_id:1}}]` | MongoDB 4, Python 4, Java 2, ML 2, SQL 2, React 1 |
| A3 | Semester 6: average age and names per city | `[{$match:{semester:6}},{$group:{_id:"$city",avgAge:{$avg:"$age"},names:{$push:"$name"}}},{$sort:{_id:1}}]` | Islamabad 21.5 [Sara, Fatima] · Lahore 22 [Ali, Zainab] |
| A4 | Count paid students | `[{$match:{fee_status:"Paid"}},{$count:"paidStudents"}]` | `{ paidStudents: 5 }` |
| A5 | Show name, cgpa and status (≥3.5 Excellent, ≥2.5 Good, else Probation) | `[{$project:{_id:0,name:1,cgpa:1,status:{$cond:[{$gte:["$cgpa",3.5]},"Excellent",{$cond:[{$gte:["$cgpa",2.5]},"Good","Probation"]}]}}}]` | Ali Good, Sara Excellent, Usman Probation, Ayesha Probation, Hamza Good, Fatima Excellent, Bilal Probation, Zainab Excellent |
| A6 | Skills per semester | `[{$unwind:"$skills"},{$group:{_id:"$semester",skills:{$addToSet:"$skills"}}},{$sort:{_id:1}}]` | 2: [Python] · 4: [Java] · 6: [MongoDB, Python, SQL, ML, React] · 8: [MongoDB, Java, SQL] (order inside the set may differ) |
| A7 | Highest and lowest CGPA per department | `[{$group:{_id:"$department",maxC:{$max:"$cgpa"},minC:{$min:"$cgpa"}}},{$sort:{maxC:-1}}]` | AI 3.9/3.1 · CS 3.82/1.95 · SE 3.65/2.3 |
| A8 | Departments with average CGPA > 3 (HAVING) | `[{$group:{_id:"$department",avgCgpa:{$avg:"$cgpa"}}},{$match:{avgCgpa:{$gt:3}}}]` | AI 3.5 only |
| A9 | 3 students with most skills | `[{$project:{_id:0,name:1,numSkills:{$size:"$skills"}}},{$sort:{numSkills:-1,name:1}},{$limit:3}]` | Ali Khan 3, Ayesha Noor 3, Zainab Raza 3 |

**Indexing** (short answers)
1. Index for "find student by name" → `db.students.createIndex({name:1})`.
2. Query `find({department:"CS"}).sort({cgpa:-1})` → `createIndex({department:1, cgpa:-1})` (equality then sort).
3. Show the index is used → `.explain("executionStats")` → stage `IXSCAN`, `totalDocsExamined` = 4 for CS instead of 8 (COLLSCAN).
4. Make `student_id` unique → `createIndex({student_id:1},{unique:true})`; inserting a duplicate gives `E11000 duplicate key error`.

### Part B — Oracle APEX
1. Create `Product(pid NUMBER PRIMARY KEY, pname VARCHAR2(40), category VARCHAR2(20), price NUMBER(10,2), qty NUMBER)` and insert 5 rows. Show products priced between 500 and 2000, distinct categories, and `pname || ' (' || category || ')'`.
2. Write a function `Discount(p_price)` returning price after 15% off if price > 1000, else 5% off. → `Discount(2000)` = 1700, `Discount(800)` = 760.
3. Write a function `StockValue(p_pid)` that returns `price*qty` for that product (NULL if not found).
4. Write a procedure `restock(p_pid, p_add)` that adds to qty; raise −20040 if `p_add <= 0`, −20041 if the product doesn't exist.
5. Trigger: price can never be reduced by more than 50% in one update.
6. Trigger: log every delete from Product into `product_log(pid, pname, deleted_on, deleted_by)`.

**Answers**
```sql
CREATE TABLE Product (pid NUMBER PRIMARY KEY, pname VARCHAR2(40), category VARCHAR2(20), price NUMBER(10,2), qty NUMBER);
INSERT INTO Product VALUES (1,'Mouse','Accessories',800,50);
INSERT INTO Product VALUES (2,'Keyboard','Accessories',1500,30);
INSERT INTO Product VALUES (3,'Monitor','Display',30000,5);
INSERT INTO Product VALUES (4,'USB Cable','Accessories',300,100);
INSERT INTO Product VALUES (5,'Webcam','Camera',4500,10);
COMMIT;
SELECT * FROM Product WHERE price BETWEEN 500 AND 2000;          -- Mouse, Keyboard
SELECT DISTINCT category FROM Product;                           -- Accessories, Display, Camera
SELECT pname || ' (' || category || ')' AS label FROM Product;   -- Mouse (Accessories) ...

CREATE OR REPLACE FUNCTION Discount (p_price IN NUMBER) RETURN NUMBER IS
BEGIN
  IF p_price > 1000 THEN RETURN p_price * 0.85; ELSE RETURN p_price * 0.95; END IF;
END;
/
SELECT Discount(2000), Discount(800) FROM dual;    -- 1700 | 760

CREATE OR REPLACE FUNCTION StockValue (p_pid IN NUMBER) RETURN NUMBER IS
  v NUMBER;
BEGIN
  SELECT price * qty INTO v FROM Product WHERE pid = p_pid;
  RETURN v;
EXCEPTION WHEN NO_DATA_FOUND THEN RETURN NULL;
END;
/
SELECT pname, StockValue(pid) FROM Product;        -- Mouse 40000, Keyboard 45000, Monitor 150000, USB 30000, Webcam 45000

CREATE OR REPLACE PROCEDURE restock (p_pid IN NUMBER, p_add IN NUMBER) AS
BEGIN
  IF p_add <= 0 THEN RAISE_APPLICATION_ERROR(-20040, 'Quantity to add must be positive.'); END IF;
  UPDATE Product SET qty = qty + p_add WHERE pid = p_pid;
  IF SQL%ROWCOUNT = 0 THEN RAISE_APPLICATION_ERROR(-20041, 'Product not found.'); END IF;
END;
/
BEGIN restock(1, 20); END;    -- Mouse qty 50 → 70

CREATE OR REPLACE TRIGGER trg_price_drop_limit
BEFORE UPDATE OF price ON Product
FOR EACH ROW
BEGIN
  IF :NEW.price < :OLD.price * 0.5 THEN
    RAISE_APPLICATION_ERROR(-20042, 'Price cannot drop more than 50% at once.');
  END IF;
END;
/
UPDATE Product SET price = 10000 WHERE pid = 3;   -- 30000 → 10000 is a 67% drop → ORA-20042

CREATE TABLE product_log (pid NUMBER, pname VARCHAR2(40), deleted_on DATE, deleted_by VARCHAR2(128));
CREATE OR REPLACE TRIGGER trg_product_delete_log
AFTER DELETE ON Product
FOR EACH ROW
BEGIN
  INSERT INTO product_log VALUES (:OLD.pid, :OLD.pname, SYSDATE, USER);
END;
/
DELETE FROM Product WHERE pid = 4;
SELECT * FROM product_log;    -- 4 | USB Cable | today | your schema
```

---

## 12. Night-before checklist
- [ ] Can you write `find` with `$and/$or`, `$in`, `$all`, regex, dot notation, projection, sort/skip/limit **without looking**?
- [ ] Can you write a 3-stage pipeline (`$match` → `$unwind` → `$group` → `$sort`) and `$addFields` with `$cond`?
- [ ] Can you create single, compound, unique, text, TTL, sparse indexes and read `explain()` (IXSCAN vs COLLSCAN)?
- [ ] Can you decide embed vs reference and justify in 2 lines?
- [ ] Oracle: CREATE/INSERT/UPDATE/DELETE, `||`, DESC, DISTINCT, q'[...]', IN, BETWEEN.
- [ ] Scalar function with IF/ELSIF; function with `SELECT INTO` + `NO_DATA_FOUND`; table function with TYPE + TABLE().
- [ ] Procedure with validation + `RAISE_APPLICATION_ERROR` + `SQL%ROWCOUNT`; call it with `BEGIN ... END;`.
- [ ] Row trigger with `:OLD/:NEW` for validation and for audit.
- [ ] Bring: student card; know how to start MongoDB (`net start MongoDB`) and log in to APEX on the lab PC.

Sources: CSC316 syllabus v3.1 and lab manuals 1, 2, 3, 4, 5, 7 and 10 (shared Drive folder, Fall 2026); Lab 7 worked script (text-sql.txt).
