# Advanced Database Systems (CSC316): Exam Guide, from zero

**Goal:** full marks in both the theory final and the lab final. This guide assumes you know nothing. Every topic tells you what it means in plain words, how the teacher asks it, the steps to answer, and a full answer written the way it should look on your answer sheet.

**Teacher:** Dr. Samra Siddiqui. **Paper:** 50 marks, 3 hours, 5 questions (this was the Spring 2026 terminal format). Your mid this term was 23.5/30, so you already have a base to build on.

Other ADB files in this folder (use them only after this guide):
- [theory-final-prep.md](theory-final-prep.md) — longer notes on every syllabus unit.
- [lab-final-what-to-prepare.md](lab-final-what-to-prepare.md) and [lab-final-guide-by-lab.md](lab-final-guide-by-lab.md) — every lab task solved. The [lab section at the end of this guide](#lab-final-full-marks-guide) says what earns full marks and lists viva questions.

Every query in this guide was run on test data with `verify/exam_guide_checks.py` (23 checks pass).

---

## Contents

1. [Paper pattern: what carries the marks](#1-paper-pattern-what-carries-the-marks)
2. [MongoDB in 15 minutes (read this first if you know nothing)](#2-mongodb-in-15-minutes)
3. [Topic A1 — Indexes, COLLSCAN vs IXSCAN, explain(), ESR rule (about 16 marks)](#a1-indexes-collscan-vs-ixscan-explain-esr)
4. [Topic A2 — Locks: S, X, IS, IX and fsyncLock (10 marks)](#a2-locks-s-x-is-ix-and-fsynclock)
5. [Topic A3 — Aggregation pipeline (8 to 10 marks)](#a3-aggregation-pipeline)
6. [Topic A4 — SQL to MongoDB: embed or reference (4 to 8 marks)](#a4-sql-to-mongodb-embed-or-reference)
7. [Topic A5 — Bucket and Subset patterns (4 marks)](#a5-bucket-and-subset-patterns)
8. [Topic B1 — PNUTS architecture (5 marks)](#b1-pnuts-architecture)
9. [Topic B2 — Flexible data model (5 marks)](#b2-flexible-data-model)
10. [Topic B3 — Identify the architecture and pattern from a case study](#b3-identify-the-architecture-and-pattern-from-a-case-study)
11. [Topic B4 — Range vs hash partitioning, hotspots, shard keys](#b4-range-vs-hash-partitioning-hotspots-shard-keys)
12. [Topic B5 — Two-Phase Commit (2PC)](#b5-two-phase-commit-2pc)
13. [Topic B6 — Hadoop 1.0 vs 2.0, MapReduce](#b6-hadoop-10-vs-20-and-mapreduce)
14. [Topic B7 — Cosmos DB, DynamoDB, Firestore](#b7-cosmos-db-dynamodb-firestore)
15. [Topic B8 — Neo4j and Cypher](#b8-neo4j-and-cypher)
16. [Topic B9 — Query optimization rules and access paths](#b9-query-optimization-rules-and-access-paths)
17. [Topic C — Quick-fire definitions (CAP, ACID, BASE, replication...)](#c-quick-fire-definitions)
18. [Graded practice: Easy, Medium, Hard (tricky) — every topic, theory and lab](#graded-practice-easy-medium-hard-tricky)
19. [Mistakes that lose marks](#mistakes-that-lose-marks)
20. [Mixed practice paper with answers](#mixed-practice-paper-with-answers)
21. [If you only have 2 hours](#if-you-only-have-2-hours)
22. [Last-night list (one page)](#last-night-list-one-page)
23. [Lab final: full-marks guide and viva questions](#lab-final-full-marks-guide)

---

## 1. Paper pattern: what carries the marks

The best evidence is this same teacher's **Spring 2026 terminal (50 marks)** and **Spring 2026 midterm (30 marks)**, same course, same class level (BCS-6A/6B). Here is every question, mapped to a topic.

**Spring 2026 terminal, 50 marks, 3 hours**

| Q | Marks | What was asked | Topic |
|---|---|---|---|
| 1a | ~5 | Draw PNUTS architecture, explain components and working | B1 |
| 1b | ~5 | Flexible data model; how it handles dynamic and sparse data vs relational | B2 |
| 2 | 8 | Video platform SQL → MongoDB: embed or reference? Videos document, query (Pakistan creators, > 1M views), indexes | A4 + A1 + queries |
| 3 | 10 | Ride-hailing trips: aggregation per city, optimized aggregation per driver + index, Bucket Pattern for location updates (10-minute bucket) | A3 + A5 |
| 4 | 12 | Orders: COLLSCAN or IXSCAN by default, compound index, how index helps + explain command, ESR rule for a report query | A1 |
| 5 | 10 | Lock conflict IX / IS / X; fsyncLock() then insert — blocked or not? | A2 |

**Spring 2026 midterm, 30 marks** (the final is comprehensive, so these topics can come again)

| Q | Marks | What was asked | Topic |
|---|---|---|---|
| 1a | ~5 | Aggregation with `$match` + `$project`; find with sort | A3 |
| 1b | ~5 | Neo4j hospital graph: Cypher CREATE, update (SET), query | B8 |
| 2a | ~4 | Case study: identify the database architecture and pattern, give reason | B3 |
| 2b | ~4 | Hadoop 1.0 vs 2.0 with diagrams | B6 |
| 2c | ~4 | Why Cosmos DB is multi-model; schema-agnostic indexing | B7 |
| 3a | ~4 | Diagram of Two-Phase Commit (linked to the hotspot problem) | B5 |
| 3b | ~4 | Range vs hash partitioning | B4 |

**Marks added up by topic (highest first)** — this is the order to study in:

| Rank | Topic | Marks seen | Priority |
|---|---|---|---|
| 1 | A1 Indexes, explain, ESR | ~16 in the final | Must |
| 2 | A3 Aggregation and queries | ~8 final + ~5 mid | Must |
| 3 | A2 Locks (IS/IX/S/X, fsyncLock) | 10 in the final | Must |
| 4 | A4 Embed vs reference, SQL → document | ~4 to 8 | Must |
| 5 | A5 Bucket pattern (+ Subset) | ~4 | Must |
| 6 | B1 PNUTS, B2 flexible data model | ~10 together | Should |
| 7 | B3–B5 Architecture case, partitioning, 2PC | ~12 in the mid | Should |
| 8 | B6–B8 Hadoop, Cosmos DB, Cypher | ~13 in the mid | Should |
| 9 | B9 Query optimization rules | Lecture 13, not asked yet | Should (new lecture, likely) |
| 10 | C Quick-fire (CAP, ACID, BASE, replica sets, HBase…) | short parts | If time |
| — | Graph algorithms (AVL, Dijkstra, Floyd–Warshall) | **never asked** on either paper | Only if everything else is done; see theory-final-prep.md |

**What the questions look like:** almost every long question is a **case study** (a company, a sample document) followed by parts a, b, c, d. They want you to (1) choose something, (2) write the code, (3) justify. A one-line answer loses marks; a choice + code + "because…" + trade-off gets full marks.

> Roman Urdu note: paper ka 60–70% MongoDB "likh ke dikhao" wala hai (index, query, aggregation, document). Theory wala hissa (PNUTS, Hadoop, 2PC) ratta + diagram hai. Pehle MongoDB wala pakka karo.

---

## 2. MongoDB in 15 minutes

Read this if MongoDB feels new. Everything later builds on it.

**What MongoDB is.** A NoSQL database that stores data as **documents** (like JSON objects) instead of rows in tables.

| SQL word | MongoDB word | Example |
|---|---|---|
| database | database | `shop` |
| table | **collection** | `orders` |
| row | **document** | `{ order_id: "010291", total: 245.75 }` |
| column | **field** | `total` |
| primary key | **`_id`** (made automatically if you don't give one) | `_id: ObjectId("...")` |
| foreign key | **reference** (store the other document's id) | `creator_id: 101` |
| JOIN | **embedding** or `$lookup` | |

**A document** can hold arrays and documents inside it:
```js
{ _id: 1, name: "Ali", city: "Lahore",
  items: [ { product: "Pen", price: 50 }, { product: "Book", price: 400 } ] }
```
Stored on disk as **BSON** (binary JSON). One document can be at most **16 MB**.

**Reading data: `find(filter, projection)`**
```js
db.orders.find({ city: "Lahore" })                       // WHERE city = 'Lahore'
db.orders.find({ city: "Lahore", status: "paid" })       // AND: put both in one {}
db.orders.find({ total: { $gt: 200 } })                  // total > 200
db.orders.find({ city: "Lahore" }, { name: 1, total: 1, _id: 0 })  // show only name, total
db.orders.find({ status: "paid" }).sort({ order_date: -1 })        // -1 = newest first
db.orders.find().limit(5)
```

| Operator | Means | Operator | Means |
|---|---|---|---|
| `$gt` | > | `$lt` | < |
| `$gte` | ≥ | `$lte` | ≤ |
| `$ne` | ≠ | `$in: [..]` | one of the list |
| `$or: [ {..}, {..} ]` | OR | `$exists: true` | field is present |

**Changing data**
```js
db.orders.insertOne({ order_id: "1", city: "Lahore" })
db.orders.updateOne({ order_id: "1" }, { $set: { status: "shipped" } })
db.orders.deleteOne({ order_id: "1" })
```

**Sort directions:** `1` = ascending (A→Z, small→big, old→new), `-1` = descending.

That's enough to read every answer below.

---

## A1. Indexes, COLLSCAN vs IXSCAN, explain(), ESR

**~16 marks last final (Q4 was 12 marks on this alone).** Highest priority.

### In plain words

- Without an index, MongoDB reads **every document** in the collection to find matches. That is called a **COLLSCAN** (collection scan). 10 million orders = 10 million reads.
- An **index** is a sorted list of one or more fields with pointers to the documents, stored as a **B-tree** (like the index at the back of a book). MongoDB jumps straight to the matching entries. That is an **IXSCAN** (index scan), then **FETCH** to get the full documents.
- If the query has `.sort()` and no index gives that order, MongoDB sorts in memory: a **SORT** stage (slow, memory-limited). A good index removes it.
- Only `_id` has an index by default. **Every other field has no index until you create one.**

```js
db.orders.createIndex({ payment_status: 1, user_location: 1, order_date: -1 })  // compound index
db.orders.getIndexes()          // list indexes
db.orders.dropIndex({ ... })    // remove
db.orders.find({...}).explain("executionStats")   // show how the query ran
```

**Index types** (name them when asked): single-field, compound (several fields), multikey (on an array; one entry per element), text (`$text` search), geospatial (2dsphere), hashed (for hash sharding). **Properties:** unique, sparse, TTL (auto-delete after time), partial.

**Costs of indexes** (always mention one trade-off): extra storage/RAM, and every insert/update/delete must also update the index, so writes become slower. Don't index everything.

### explain() — what to read

`explain()` has three levels: `"queryPlanner"` (default: which plan was chosen), `"executionStats"` (how it actually ran), `"allPlansExecution"` (also the rejected plans).

| Field in executionStats | Meaning | Good sign |
|---|---|---|
| `winningPlan.stage` | COLLSCAN / IXSCAN / FETCH / SORT / PROJECTION | IXSCAN, no SORT |
| `nReturned` | documents returned | — |
| `totalKeysExamined` | index entries read | close to nReturned |
| `totalDocsExamined` | documents read | close to nReturned (0 = covered query) |
| `executionTimeMillis` | time taken | small |

**Covered query:** every field in the filter and in the projection is inside the index, and `_id: 0` is set. MongoDB answers from the index alone: stage PROJECTION over IXSCAN, `totalDocsExamined: 0`.

### The ESR rule (Equality → Sort → Range)

When a query has equality conditions, a sort and a range condition, build the compound index in this order:

1. **E**quality fields first (`status: "paid"`) — they narrow to one exact block of the index.
2. **S**ort field next (`order_date`) — inside that block the index is already in date order, so no in-memory SORT.
3. **R**ange fields last (`total > 200`, `$gt`, `$lt`, `$in` on many values) — filtered while walking the sorted entries.

**Why order matters:** an index is sorted by the first field, then the second inside it, and so on. If you put the range field before the sort field, the matching entries come out sorted by the range field, not the sort field, so MongoDB must do a SORT in memory. If you put the sort field first, equality can't narrow the scan. Also the **left-prefix rule**: an index `{a:1, b:1, c:1}` can serve queries on `a`, on `a,b`, and on `a,b,c`, but not on `b` alone.

### How it's asked

"Will MongoDB use COLLSCAN or IXSCAN?" → "Propose a compound index" → "How does an index improve performance? Which command explains it?" → "Apply ESR and explain why field order matters."

### Method

1. Write the query first (`find` + `sort`).
2. Default case: only `_id` index exists → COLLSCAN (+ SORT if there is a sort).
3. Sort the fields of the query into E, S, R. Write the index in that order.
4. Say what explain will show before and after.
5. One trade-off line.

### Worked answer — Spring 2026 final Q4 (12 marks)

> *Orders documents have `user_location`, `payment_status`, `order_date`, `total_amount`, `delivery_priority`, `items[]`. Frequent query: all paid orders from Lahore, newest first.*

**(a) COLLSCAN or IXSCAN?**

The query is:
```js
db.orders.find({ payment_status: "paid", user_location: "Lahore" }).sort({ order_date: -1 })
```
By default a collection has only the `_id` index. No index exists on `payment_status`, `user_location` or `order_date`, so MongoDB must read every document: the plan is **COLLSCAN**, followed by an **in-memory SORT** stage on `order_date`. With millions of orders, `totalDocsExamined` equals the whole collection while `nReturned` is small, so the query is slow.

**(b) Efficient compound index**
```js
db.orders.createIndex({ payment_status: 1, user_location: 1, order_date: -1 })
```
Both filter fields are equality matches, so they come first; `order_date` comes last so the index already returns the orders newest first and no SORT stage is needed. The plan becomes **IXSCAN → FETCH**, with `totalKeysExamined ≈ totalDocsExamined ≈ nReturned`.

**(c) How the index improves performance, and the command**

An index is a B-tree sorted on the indexed fields. MongoDB walks down the tree in about log₂(n) steps (≈ 20 steps for 1 million documents) to the first "paid, Lahore" entry, then reads only the matching entries, which are already in date order. So it reads only the matching documents instead of all of them, and it skips the in-memory sort. The command is:
```js
db.orders.find({ payment_status: "paid", user_location: "Lahore" })
         .sort({ order_date: -1 })
         .explain("executionStats")
```
Compare `winningPlan.stage` (COLLSCAN → IXSCAN), `totalDocsExamined`, `totalKeysExamined` and `executionTimeMillis` before and after creating the index. Trade-off: the index uses extra storage and makes inserts/updates slightly slower.

**(d) ESR index for the report**

Query: `payment_status = "paid"`, `delivery_priority = "high"`, `total_amount > 200`, sort by `order_date`.
```js
db.orders.find({ payment_status: "paid", delivery_priority: "high", total_amount: { $gt: 200 } })
         .sort({ order_date: 1 })

db.orders.createIndex({ payment_status: 1, delivery_priority: 1, order_date: 1, total_amount: 1 })
//                      ---------- Equality ----------        --- Sort ---   --- Range ---
```
- **E:** `payment_status`, `delivery_priority` (exact values) narrow the scan to one contiguous part of the index.
- **S:** `order_date` next, so inside that part the entries are already in date order → no in-memory SORT.
- **R:** `total_amount` last; the `> 200` check is applied while scanning the sorted entries.

Why order matters: an index is sorted by its first field, then the next. If `total_amount` came before `order_date`, the matching entries would be ordered by amount, so MongoDB would have to sort by date in memory (SORT stage, slower, memory-limited). If `order_date` came first, the equality fields could not narrow the scan. ESR gives the fewest keys examined and no blocking sort.

*(The paper writes the field as `"total amount"` with a space. In your answer either write `total_amount` and say so, or quote it: `"total amount": { $gt: 200 }`.)*

### Common mistakes here
- Saying "IXSCAN by default". Only `_id` is indexed by default.
- Writing the range field before the sort field.
- Forgetting the sort direction in the index (`order_date: -1` for newest first; `1` also works because a single-field direction can be scanned backwards, but write it to match).
- No explain command, or `explain()` without saying what to read in it.

---

## A2. Locks: S, X, IS, IX and fsyncLock

**10 marks last final (Q5). From Lecture 13 ("Concurrency control in MongoDB").** Very scoreable once you know one table.

### In plain words

Two people update the same bank balance at the same time: $100 + $100 should give $200, but without control one write can overwrite the other and you get $100. **Concurrency control** stops this. MongoDB uses **locks** (and, since WiredTiger, MVCC: readers see a snapshot while writers make new versions).

**Lock modes**
| Mode | Name | Taken when |
|---|---|---|
| **S** | Shared | reading the data itself (many readers can share) |
| **X** | Exclusive | writing the data itself (nobody else may touch it) |
| **IS** | Intent Shared | placed on the **parents** (global, database, collection) before reading something inside them |
| **IX** | Intent Exclusive | placed on the **parents** before writing something inside them |

**The hierarchy:** global (TOP) → database → collection → document. To write one document you take **IX** on global, database and collection, and **X** on the document. To read, **IS** on the parents and **S** on the item.

**Why intent locks?** In MongoDB 2.0 there was one global lock: one writer blocked everyone. With intents, `db1.coll.insert()` (IX on TOP) and `db4.coll.find()` (IS on TOP) can run at the same time, because IX and IS don't conflict at the top. And a lock on a whole level (like a backup's S on TOP) can see straight away that a writer is busy below it (an IX is there), without checking every document.

History in one line: MongoDB ≤ 2.0 one global lock → 2.2 one lock per database → 3.0+ (WiredTiger) document-level concurrency.

### The compatibility table (memorise this; ✔ = both can be held together)

| Held ↓ / Requested → | IS | IX | S | X |
|---|---|---|---|---|
| **IS** | ✔ | ✔ | ✔ | ✘ |
| **IX** | ✔ | ✔ | ✘ | ✘ |
| **S** | ✔ | ✘ | ✔ | ✘ |
| **X** | ✘ | ✘ | ✘ | ✘ |

Memory trick: **X conflicts with everything.** **Intents (IS, IX) are friends with each other.** **S and IX fight** (a reader of the whole thing vs someone writing inside it). **IS only fights X.**

### How it's asked
"T1 holds …, T2 requests …, T3 requests … — is there a conflict?" and "fsyncLock() then insert — runs or blocked?"

### Method
1. Write the compatibility table on the answer sheet (it earns marks on its own).
2. For each request, check it against **every lock already held** on that same resource.
3. Granted if compatible with all of them; otherwise it **waits** (not "fails").
4. Say what happens when the holder releases.

### Worked answer — Spring 2026 final Q5 (10 marks)

**(a) T1 holds IX on a collection; T2 requests IS; T3 requests X.**

*(Draw the compatibility table first.)*

- **T2 (IS):** IS is compatible with IX (both are intent locks: T1 is writing some documents inside, T2 wants to read some documents inside). **No conflict → granted immediately.** Now the collection holds IX (T1) and IS (T2).
- **T3 (X):** X means exclusive access to the whole collection. X is not compatible with IX (T1) and not compatible with IS (T2). **Conflict → T3 is blocked and waits** until both T1 and T2 release their locks (commit/finish). Then T3 gets X.
- Result: T1 and T2 run concurrently; T3 runs after them. This keeps the data consistent: T3 cannot change the whole collection while T1 is writing and T2 is reading inside it.

**(b) Backup calls `fsyncLock()`, then `db.orders.insert({_id: 101})`.**

- `fsyncLock()` flushes data to disk and takes a **global S (shared) lock** (on TOP, and S on everything below) so the data files stay unchanged while the backup copies them — "no new writers, stable snapshot".
- The insert is a write. Before writing a document it must take **IX** on TOP (global), IX on the database and collection, and X on the document.
- Check: requested **IX** vs held **S** → **incompatible** (S says "nobody changes anything", IX says "I'm about to change something inside").
- Therefore the insert **does not execute immediately; it is blocked** and waits until the backup calls `db.fsyncUnlock()` and the S lock is released. Then it gets IX and completes.
- Reads (IS on TOP) are still allowed during fsyncLock, because IS is compatible with S.

```
TOP:   held S (fsyncLock)   ← requested IX (insert)   ✘ conflict → insert waits
TOP:   held S (fsyncLock)   ← requested IS (find)     ✔ read runs
```

### Common mistakes here
- Saying the blocked transaction "aborts" or "fails". It **waits**.
- Comparing the new request only with the first lock, not with all held locks (T3 conflicts with both IX and IS).
- Forgetting that an insert needs **IX on the parents**, not just X on the document.

---

## A3. Aggregation pipeline

**~8 marks in the final (Q3a, b) + ~5 in the mid (Q1a).** You must be able to write one from scratch.

### In plain words

`aggregate()` passes documents through a list of **stages**, like a factory line. Each stage's output is the next stage's input. It's MongoDB's version of `SELECT … WHERE … GROUP BY … ORDER BY`.

| Stage | SQL equivalent | What it does |
|---|---|---|
| `$match` | WHERE | keep only matching documents |
| `$group` | GROUP BY | one output document per group; `_id` is the group key |
| `$project` | SELECT columns | keep/rename/compute fields |
| `$sort` | ORDER BY | sort |
| `$limit` | LIMIT / TOP | first n |
| `$unwind` | (flatten) | one document per array element |
| `$lookup` | JOIN | bring in documents from another collection |
| `$count` | COUNT(*) | count |

**Inside `$group`:** `$sum: 1` (count), `$sum: "$fare"` (total), `$avg`, `$min`, `$max`, `$first`, `$last`. Field values are written with a **`$` in front, inside quotes**: `"$fare"`.

**Template you can reuse every time:**
```js
db.<collection>.aggregate([
  { $match:   { <filter> } },                                      // 1. filter early
  { $group:   { _id: "$<group field>", <name>: { $sum: 1 },         // 2. group
                <name>: { $avg: "$<field>" } } },
  { $sort:    { <name>: -1 } },                                    // 3. order
  { $limit:   10 }                                                 // 4. optional
])
```

### How it's asked
"Generate a report showing total/average … per city … only completed … sorted by …", and "optimize the pipeline and suggest indexing".

### Method
1. Underline the filter words ("only completed", "in Lahore") → `$match`.
2. Underline "per X" → `$group` with `_id: "$X"`.
3. Underline each number they want → one accumulator each (`total` → `$sum: 1`, `average fare` → `$avg: "$fare"`).
4. Underline "sorted by" → `$sort` on the **new** field name.
5. For "optimize": `$match` first (so it can use an index), `$project` only needed fields early, index on the `$match` fields.

### Worked answer — Spring 2026 final Q3 (10 marks)

> *Trips: `{ trip_id, rider_id, driver_id, city, start_time, end_time, distance_km, fare, payment_method, rating, status }`.*

**(a) Completed trips per city, average fare and distance, sorted by most trips**
```js
db.trips.aggregate([
  { $match: { status: "completed" } },                 // only completed trips
  { $group: {
      _id: "$city",                                    // one result per city
      total_trips:  { $sum: 1 },                       // count trips
      avg_fare:     { $avg: "$fare" },
      avg_distance: { $avg: "$distance_km" }
  } },
  { $sort: { total_trips: -1 } }                       // highest total first
])
```
Sample output: `{ _id: "Lahore", total_trips: 3, avg_fare: 306.67, avg_distance: 8.33 }`, then the next city. `$match` comes first so fewer documents reach `$group`.

**(b) Optimized: total trips and average fare per driver, completed trips in Lahore**
```js
db.trips.createIndex({ city: 1, status: 1, driver_id: 1, fare: 1 })

db.trips.aggregate([
  { $match:   { city: "Lahore", status: "completed" } },   // first stage → uses the index
  { $project: { _id: 0, driver_id: 1, fare: 1 } },         // carry only needed fields
  { $group:   { _id: "$driver_id",
                total_trips: { $sum: 1 },
                avg_fare:    { $avg: "$fare" } } },
  { $sort:    { total_trips: -1 } }
])
```
Optimization points to write:
1. `$match` is the **first** stage, so MongoDB can use an index (only a `$match`/`$sort` at the start of a pipeline can use one) and the rest of the pipeline sees only Lahore's completed trips.
2. Index `{ city: 1, status: 1, … }`: both are equality fields, so the scan goes straight to "Lahore + completed" (IXSCAN instead of COLLSCAN). Adding `driver_id` and `fare` lets the index cover the fields the pipeline needs, so documents need not be fetched.
3. `$project` early removes unused fields so less data moves between stages.
4. Check with `db.trips.explain("executionStats").aggregate([...])` — look for IXSCAN.

**(c) Bucket pattern for driver location updates** — see [A5](#a5-bucket-and-subset-patterns) for the explanation. Sample 10-minute bucket:
```js
{
  _id: "D209_2026-01-18T08:10",
  driver_id: "D209",
  city: "Lahore",
  bucket_start: ISODate("2026-01-18T08:10:00Z"),
  bucket_end:   ISODate("2026-01-18T08:20:00Z"),
  count: 3,                                   // number of readings in the bucket
  locations: [
    { t: ISODate("2026-01-18T08:10:05Z"), lat: 31.5204, lng: 74.3587, speed: 30 },
    { t: ISODate("2026-01-18T08:10:10Z"), lat: 31.5210, lng: 74.3592, speed: 40 },
    { t: ISODate("2026-01-18T08:10:15Z"), lat: 31.5217, lng: 74.3599, speed: 50 }
  ],
  sum_speed: 120                              // pre-aggregated: avg speed = sum_speed / count = 40
}
// new reading: push into the open bucket, or create the next one (upsert)
db.driver_locations.updateOne(
  { driver_id: "D209", bucket_start: ISODate("2026-01-18T08:10:00Z"), count: { $lt: 120 } },
  { $push: { locations: { t: ISODate("2026-01-18T08:10:20Z"), lat: 31.5222, lng: 74.3604, speed: 35 } },
    $inc:  { count: 1, sum_speed: 35 } },
  { upsert: true })
// index
db.driver_locations.createIndex({ driver_id: 1, bucket_start: 1 })
```
Explanation: instead of one document per GPS update (a driver sending every 5 s = 120 documents per 10 minutes), one document holds 10 minutes of updates. Fewer documents and smaller indexes; one read returns a whole 10-minute track; `count` and `sum_speed` give averages without scanning the readings.

### Worked answer — Spring 2026 mid Q1a (Reviews)

```js
// (i) Clothing reviews, show only customer, product_name, rating
db.reviews.aggregate([
  { $match:   { category: "Clothing" } },
  { $project: { _id: 0, customer: 1, product_name: 1, rating: 1 } }
])
// → { customer: "Ali", product_name: "T-Shirt", rating: 5 }, { customer: "Sara", product_name: "Jeans", rating: 4 }

// (ii) Products with rating 5, sorted by product_name A→Z
db.reviews.find({ rating: 5 }, { _id: 0, product_name: 1, rating: 1 }).sort({ product_name: 1 })
// → T-Shirt, Wrist Watch
```

### Common mistakes here
- Writing `$avg: "fare"` (no `$`) — it must be `"$fare"`.
- Sorting on the old field name (`fare`) after `$group` renamed it (`avg_fare`).
- Putting `$match` after `$group` when it filters raw fields (slower, can't use an index).
- Forgetting `_id` in `$group` (it is required; use `_id: null` for one total over everything).

---

## A4. SQL to MongoDB: embed or reference

**~4 marks in the final (Q2a, b) plus the query and index parts (Q2c, d).** Labs 9, 10 and 13 are the same skill.

### In plain words
When two SQL tables are related (Creator 1 → many Videos), in MongoDB you choose:
- **Embed:** put the child data inside the parent document. `creator: { name, videos: [ … ] }`.
- **Reference:** keep two collections and store the parent's id in the child: `video: { creator_id: 101 }`.

**Decision table**
| Embed when… | Reference when… |
|---|---|
| 1-to-1 or 1-to-few (address, a few phone numbers) | 1-to-many where "many" is large or keeps growing (thousands of videos, all comments) |
| the child is always read together with the parent | the child is searched or updated on its own |
| the child belongs to only this parent | the child is shared by many parents (many-to-many) |
| you want one-read speed and atomic update of both | you must avoid the 16 MB limit and duplicate data |

**Mapping rules (Lecture 10):** table → collection, row → document, column → field, primary key → `_id`, foreign key → reference (or embedding), JOIN → embedding or `$lookup`.

**Extended reference:** copy one or two rarely-changing fields of the parent into the child (e.g. `creator_country` into each video) so the common query needs no join.

### Method
1. Count the "many": few/bounded → embed; thousands/unbounded → reference.
2. Ask "is the child queried alone?" → yes → reference.
3. Write the document(s) with realistic values.
4. Write the query; if it needs parent fields, either extended reference or `$lookup`.
5. Index the fields in the query (ESR).

### Worked answer — Spring 2026 final Q2 (8 marks)

> *Creators(creator_id, creator_name, country, subscribers), Videos(video_id, title, category, views, upload_date, creator_id FK). A creator can upload thousands of videos; videos are searched independently by category and views.*

**(a) Referencing.** Reasons:
1. One creator can have **thousands** of videos, so embedding would make an unbounded, ever-growing array; the creator document could pass the **16 MB** limit and every new upload would rewrite a huge document.
2. Videos are **searched on their own** (by category and views). With embedding, every search would have to open creator documents and dig into arrays; as a separate collection, videos can be indexed and searched directly.
3. Creator details (name, country) are stored **once**, not repeated.
Trade-off: getting creator details with a video needs a second query or `$lookup`; I reduce this by copying `country` into each video (extended reference), because a creator's country rarely changes.

**(b) Documents**
```js
// creators collection
{ _id: 101, creator_name: "Ali Vlogs", country: "Pakistan", subscribers: 500000 }

// videos collection
{ _id: 5001,                         // video_id
  title: "Lahore food tour",
  category: "Food",
  views: NumberLong(2500000),
  upload_date: ISODate("2026-03-14"),
  creator_id: 101,                   // reference to creators._id
  creator_country: "Pakistan" }      // extended reference (copied, rarely changes)
```

**(c) Query: videos from Pakistani creators with more than 1 million views**
```js
// with the extended reference field (fast, one collection)
db.videos.find({ creator_country: "Pakistan", views: { $gt: 1000000 } })

// if you store only creator_id: join with $lookup
db.videos.aggregate([
  { $match:  { views: { $gt: 1000000 } } },
  { $lookup: { from: "creators", localField: "creator_id", foreignField: "_id", as: "creator" } },
  { $unwind: "$creator" },
  { $match:  { "creator.country": "Pakistan" } },
  { $project: { title: 1, views: 1, "creator.creator_name": 1 } }
])
```

**(d) Indexes**
```js
db.videos.createIndex({ creator_country: 1, views: -1 })   // for (c): equality, then range
db.creators.createIndex({ country: 1 })                     // if using $lookup / two-step
db.videos.createIndex({ creator_id: 1 })                    // fast "all videos of a creator"
db.videos.createIndex({ category: 1, views: -1 })           // independent search by category, top viewed
```
With these, explain shows IXSCAN instead of COLLSCAN, and only matching videos are read.

### Common mistakes here
- Embedding because "MongoDB is about embedding". Thousands = reference.
- Writing a SQL-style query (`creator.country = 'Pakistan'`) without `$lookup` or a copied field.
- Writing the document without `_id` / without the reference field.

---

## A5. Bucket and Subset patterns

**~4 marks in the final (Q3c). From Lecture 13 and Lab 11.**

### Bucket pattern (plain words)
Time-series data (a sensor or driver GPS sending every few seconds) would make **one tiny document per reading**: millions of documents and a huge index on `sensor_id + timestamp`. The bucket pattern **groups readings by time window** (one document per device per minute/hour/10 minutes) with an array of readings and pre-computed values (`count`, `sum`).

- **Use when:** streaming data, time series, real-time analytics, IoT.
- **Pros:** fewer documents; smaller, faster indexes; one read returns a whole window; pre-aggregation (average = sum / count) without scanning.
- **Cons:** need logic to start a new bucket when the window ends or the array is full; reading one exact reading means opening the bucket.

Generic answer shape: *(1) the problem with one document per reading, (2) what a bucket is, (3) sample document with `count`/`sum`, (4) pros, (5) index on `{device_id: 1, bucket_start: 1}`.* The driver example is in [A3](#a3-aggregation-pipeline).

IoT version (good for any "sensor" question):
```js
{ sensor_id: "S12", bucket_start: ISODate("2026-12-21T10:00:00Z"), bucket_end: ISODate("2026-12-21T11:00:00Z"),
  count: 3, sum_temp: 75.0,                       // avg = 75 / 3 = 25
  readings: [ { t: ISODate("2026-12-21T10:00:00Z"), temp: 24.5 },
              { t: ISODate("2026-12-21T10:20:00Z"), temp: 25.0 },
              { t: ISODate("2026-12-21T10:40:00Z"), temp: 25.5 } ] }
```

### Subset pattern (plain words)
The **working set** (data + indexes the app uses often) should fit in RAM. If documents are big but the app uses only a small part (a product with 5,000 reviews, but the page shows the latest 10), RAM fills with unused data and the database starts reading from disk. The subset pattern **keeps only the frequently used part inside the main document** (latest 10 reviews) and moves the rest to another collection.

```js
// products: small, fits in RAM
{ _id: "P101", name: "Headphones", price: 4500,
  recent_reviews: [ { user: "Ali", rating: 5, text: "Great" } /* … last 10 only */ ] }
// reviews: all reviews, read only when user clicks "see all"
{ product_id: "P101", user: "Sara", rating: 4, text: "Good bass", date: ISODate("2026-11-02") }
```
- **Pros:** smaller working set, faster access to the most-used data. **Cons:** you must keep the subset up to date; showing all reviews needs an extra query. (Other fixes to the same problem: add RAM, or shard.)

---

## B1. PNUTS architecture

**~5 marks in the final (Q1a). Lecture 6.** Pure "draw and explain" — memorise the diagram and 5 components.

### In plain words
**PNUTS** = *Platform for Nimble Universal Table Storage*, Yahoo's distributed key-value / table store (also called Sherpa). Big tables are split horizontally into pieces called **tablets**, spread over many **tablet servers**. **Routers** know which server has which tablet, using a map kept by the **tablet controller**.

### Diagram (draw this)
```
              Clients (web apps: "get profile of user 42")
                    │  requests
                    ▼
          ┌──────────────────┐   copy of partition map   ┌────────────────────┐
          │     Routers      │◄──────────────────────────│  Tablet Controller │
          │ (find where data │                            │ master copy of the │
          │  is stored)      │                            │ partition map,     │
          └────────┬─────────┘                            │ load balancing     │
                   │ forward request                      └─────────┬──────────┘
      ┌────────────┼──────────────┐                                  │ moves / splits tablets
      ▼            ▼              ▼                                  ▼
 ┌──────────┐ ┌──────────┐ ┌──────────┐
 │ Tablet   │ │ Tablet   │ │ Tablet   │   each server holds several tablets
 │ Server 1 │ │ Server 2 │ │ Server 3 │   (tablet = horizontal partition of a table)
 │ T1 T4 T7 │ │ T2 T5 T8 │ │ T3 T6 T9 │
 └──────────┘ └──────────┘ └──────────┘
```

### Worked answer (5 marks)
PNUTS (Yahoo) stores very large tables across many machines. Its components:
1. **Clients:** applications send requests, e.g. a web app asks for a user profile by key.
2. **Routers:** the entry points. They receive each request, look up in the partition map which tablet (and which tablet server) holds that key, and forward the request there. They keep a cached copy of the map.
3. **Tablet controller:** keeps the **master copy of the partition (table-to-tablet) mapping**, tracks which tablet server holds which tablet, and does **load balancing** (moves or splits tablets when a server is overloaded).
4. **Tablets:** horizontal partitions of a table; a large table is split into many tablets.
5. **Tablet servers:** store the tablets and process the reads and writes; each server hosts several tablets; many servers spread the load and improve reliability.

**Working:** client → router → (router checks its map, from the tablet controller) → correct tablet server → reads/writes the record → reply back. Partitioning and availability are hidden from the application, which uses a simple key-value API (`get`, `put`, `delete`).

---

## B2. Flexible data model

**~5 marks in the final (Q1b). Lecture 6.**

### In plain words
In a relational table every row must have the **same columns**, defined in advance. A **flexible (schema-less / dynamic schema) data model** lets each record (document, or row in a column family) have **its own set of fields**. You can add a field to one record without changing the others.

- **Dynamic data** = the shape changes over time (a new product type needs new attributes). Relational: `ALTER TABLE`, a migration, maybe downtime. Flexible: just insert the new document with the new field.
- **Sparse data** = most records have only a few of many possible attributes. Relational: a wide table full of **NULLs** (wasted space, messy), or many extra tables and joins. Flexible: each record stores **only the fields it has**, so no NULLs.

### Worked answer (5 marks)
A flexible data model stores records that describe themselves (field name + value), so records in the same collection or column family need not have the same fields. Lecture 6's example is a column family "Rockets": one row has `name, toon, inventoryQty, brakes`, another has `name, toon, inventoryQty, wheels` — each row keeps only its own columns.

```js
// products collection — different fields, same collection
{ _id: 1, name: "Laptop",  price: 150000, ram_gb: 16, cpu: "i7" }
{ _id: 2, name: "T-Shirt", price: 1500,   size: "M",  color: "Black" }
{ _id: 3, name: "Book",    price: 900,    author: "Banker", pages: 480 }
```

| | Relational | Flexible model |
|---|---|---|
| Schema | fixed, defined before data | per record, can differ |
| New attribute | `ALTER TABLE` / migration | just add the field to new documents |
| Sparse attributes | many NULL columns or extra tables + joins | store only fields present; no NULLs |
| Nested/array data | separate tables + joins | embedded documents and arrays |
| Integrity | enforced by schema & constraints | in the application, or optional schema validation (`$jsonSchema`, `collMod` validator) |

**How it handles dynamic data:** new fields are added at write time, no downtime, old documents keep working. **How it handles sparse data:** absent fields are simply not stored, saving space and avoiding NULL checks. Examples: MongoDB (JSON/BSON), Cassandra/HBase (column families with different column qualifiers per row), PNUTS (JSON). Trade-off: the database no longer guarantees every record has a field, so validation must be done in the app or with schema validation.

---

## B3. Identify the architecture and pattern from a case study

**~4 marks in the mid (Q2a), and Lecture 9's own exercise is the same story.** Likely again in the final.

### The keywords → the term
| Case study says | You write |
|---|---|
| "distributes data across multiple servers by a key", "key-based partitioning" | **Sharding / partitioning pattern** (horizontal scaling, scale out); shard key |
| "keeps multiple copies of data on different nodes / locations" | **Replication pattern** (master–slave / replica set) → high availability, read scaling |
| "updates propagated asynchronously", "temporary inconsistency", "prioritizes fast response" | **Eventual consistency, BASE**, **AP** side of CAP |
| each server has its own CPU, memory, disk and subset of data | **Shared-nothing architecture** |
| "nodes share the same disks" (Oracle RAC) | **Shared-disk** |
| single big server | **Monolithic / shared-everything** (vertical scaling) |
| hash ring, nodes added with little data movement | **Consistent hashing** (Dynamo, Cassandra) |
| "omniscient master decides data placement" | HDFS/HBase model |
| "location-based partitioning" (Uber) | geographic sharding + replication |

### Worked answer — Spring 2026 mid Q2a (e-commerce case)
**Architecture:** a distributed **shared-nothing NoSQL architecture** (scale-out cluster): each server stores its own part of the user and product data.
**Patterns:**
1. **Sharding (partitioning) pattern** — "distributes user and product data across multiple servers using a key-based partitioning strategy" → data is split by a shard key (e.g. `user_id`) so the load of thousands of transactions is spread across servers (horizontal scaling).
2. **Replication pattern** — "maintains multiple copies of data across nodes" → if one node fails, a copy serves the data (high availability, fault tolerance) and reads can be spread over replicas.
3. **Eventual consistency (BASE, AP in CAP)** — "updates propagated asynchronously, temporary inconsistencies" → the system chooses availability and low latency over immediate consistency; replicas become consistent later.

**Reason for adoption:** traffic keeps growing, so a single server (vertical scaling) would hit its limit and be a single point of failure. Sharding gives scalability, replication gives reliability, and async replication keeps responses fast. Recommendations, banners and support tickets tolerate slightly stale data (a banner seen a second late harms nobody), so eventual consistency is acceptable. **Trade-off:** a user may briefly see stale data; payments/orders should use stronger consistency (e.g. write concern majority, read from primary).

---

## B4. Range vs hash partitioning, hotspots, shard keys

**~4 marks in the mid (Q3b).**

**Partitioning (sharding)** = splitting a collection's documents across servers by a **shard key**.

| | Range partitioning | Hash partitioning |
|---|---|---|
| How | contiguous ranges of the key go to each shard (A–F → shard 1, G–M → shard 2) | shard = hash(key), e.g. `key mod 3` |
| Data spread | can be uneven (skew) | even |
| Hotspots | yes, if the key always increases (dates, auto-increment ids, ObjectId): every new write hits the last shard | avoided: consecutive keys go to different shards |
| Range queries (`date between …`) | fast, **targeted** to one or few shards | slow, **scatter-gather** to all shards (hashing destroys order) |
| Equality query (`id = 5`) | targeted | targeted |
| Good for | time ranges, sorted scans | write-heavy, uniform load |

Hash example: `h(x) = x mod 3`: 1001 → 2, 1002 → 0, 1003 → 1, 1004 → 2 (consecutive ids spread over all three shards).

**Hotspot problem:** one shard gets most of the traffic while the others sit idle → bottleneck, slow responses. Causes: monotonically increasing shard key with range partitioning; low-cardinality key (e.g. `country`); one very popular value. Fixes: hashed shard key, compound key (`{customer_id: 1, order_date: 1}`), higher-cardinality key, splitting and rebalancing chunks across shards.

**Good shard key:** high cardinality, values evenly spread (low frequency), not monotonically increasing, present in most queries (so queries are targeted).

---

## B5. Two-Phase Commit (2PC)

**~4 marks in the mid (Q3a).**

### In plain words
When one transaction changes data on **several servers** (shards), all must commit or all must abort. 2PC uses a **coordinator** and the **participants** (the servers holding the data).

### Diagram (draw this)
```
 Coordinator                         Participant P1        Participant P2
     │ log <prepare T>                     │                     │
     │──── PREPARE ───────────────────────►│                     │
     │──── PREPARE ─────────────────────────────────────────────►│     PHASE 1
     │                         log <ready T>│        log <ready T>│     (voting)
     │◄─── READY (yes) ────────────────────│                     │
     │◄─── READY (yes) ──────────────────────────────────────────│
     │ all READY → log <commit T>          │                     │
     │──── GLOBAL COMMIT ─────────────────►│                     │
     │──── GLOBAL COMMIT ───────────────────────────────────────►│     PHASE 2
     │◄─── ACK ────────────────────────────│                     │     (decision)
     │◄─── ACK ──────────────────────────────────────────────────│
 (if any participant votes ABORT or times out → log <abort T>, send GLOBAL ABORT, all roll back)
```

### Worked answer
- **Phase 1 (prepare/voting):** coordinator writes `<prepare T>` to its log and sends PREPARE. Each participant checks it can commit, writes `<ready T>` to its log (forced to disk) and replies READY; or writes `<no T>` and replies ABORT.
- **Phase 2 (decision):** if **all** replied READY → coordinator logs `<commit T>` and sends GLOBAL COMMIT; otherwise logs `<abort T>` and sends GLOBAL ABORT. Participants commit/roll back and send ACK.
- **Guarantee:** atomicity across nodes — all or nothing.
- **Weakness:** **blocking** — if the coordinator crashes after participants voted READY, they cannot decide alone ("in doubt") and keep holding locks until it recovers; many messages and waiting add latency, which is why shared-nothing systems find ACID transactions expensive (Lecture 9). (3PC adds a pre-commit phase to avoid blocking.)

**The mid linked 2PC to the "hotspot problem".** Write it like this: a hotspot is fixed by spreading the hot data over several nodes (re-partitioning/splitting the data). After that, one transaction (e.g. an order that updates stock on shard 1 and the payment on shard 2) touches **several nodes**, and 2PC is what keeps that multi-node update atomic and consistent. So partitioning removes the hotspot, and 2PC makes the now-distributed transaction safe. Then draw the diagram above with "Shard 1 / Shard 2" as participants.

---

## B6. Hadoop 1.0 vs 2.0 and MapReduce

**~4 marks in the mid (Q2b). Lectures 5 and 8.**

### MapReduce in plain words
A way to process huge data in parallel. **Map:** each machine reads its chunk and outputs (key, value) pairs. **Shuffle:** all pairs with the same key go to the same reducer (`hash(key) % number_of_reducers`). **Reduce:** combine the values of each key. **Combiner (optional):** a mini-reduce on each mapper to cut network traffic.

Word count, "the doctor went to the store":
```
Map:     (the,1) (doctor,1) (went,1) (to,1) (the,1) (store,1)
Shuffle: doctor:[1]  store:[1]  the:[1,1]  to:[1]  went:[1]
Reduce:  (doctor,1) (store,1) (the,2) (to,1) (went,1)
```

### Hadoop 1.0 vs 2.0 (draw both)
```
HADOOP 1.0                                   HADOOP 2.0
┌───────────────────────────────┐            ┌───────────────────────────────────┐
│ MapReduce (processing AND     │            │ MapReduce │ Spark │ Hive │ others  │  ← many engines
│ resource management)          │            ├───────────────────────────────────┤
│  JobTracker (1, master)       │            │ YARN (resource management)        │
│  TaskTrackers (per node,      │            │  ResourceManager (master)         │
│   fixed map/reduce slots)     │            │  NodeManagers (per node)          │
├───────────────────────────────┤            │  ApplicationMaster (per job)      │
│ HDFS (storage)                │            │  Containers (flexible resources)  │
│  NameNode (1) + DataNodes     │            ├───────────────────────────────────┤
└───────────────────────────────┘            │ HDFS (storage) NameNode HA +      │
                                             │ federation, DataNodes             │
                                             └───────────────────────────────────┘
```

| | Hadoop 1.0 | Hadoop 2.0 |
|---|---|---|
| Layers | 2: HDFS + MapReduce | 3: HDFS + **YARN** + processing engines |
| Resource management | JobTracker does both scheduling and job tracking → bottleneck | YARN ResourceManager; a separate ApplicationMaster per job |
| Workers | TaskTrackers with fixed map/reduce slots | NodeManagers with flexible containers |
| What can run | only MapReduce | MapReduce, Spark, Hive, streaming, etc. |
| Single point of failure | one NameNode, one JobTracker | NameNode high availability (standby), federation |
| Scale | ~4,000 nodes | ~10,000+ nodes, better utilisation |

---

## B7. Cosmos DB, DynamoDB, Firestore

**Cosmos DB ~4 marks in the mid (Q2c); the 1 Dec class quiz was on Lectures 7–8 (Cosmos, DynamoDB, Firestore, Hadoop).**

### Worked answer — why Cosmos DB is "multi-model"; schema-agnostic indexing
**Multi-model:** Azure Cosmos DB is one globally distributed database service that stores and queries data in **several data models** through different APIs, instead of a separate product per model: **NoSQL (document, SQL-like queries), MongoDB API (document), Cassandra API (wide column), Gremlin API (graph), Table API (key-value)**, and PostgreSQL. Internally all of them are stored as items in containers (Account → Database → Container → Item), so one platform serves documents, graphs and key-value data with the same global distribution, scaling and SLAs.

**Schema-agnostic indexing:** Cosmos DB **automatically indexes every property of every item** as it is written, without you defining a schema or creating secondary indexes. Because items can have any shape, the indexer treats each item as a tree of paths and indexes all paths. Benefits: any query is fast without index planning, and new fields are indexed automatically as the data changes. You can still change the **indexing policy** (include/exclude paths, consistent/none) to save write cost and storage.

**Extra Cosmos facts:** turnkey global distribution (replicate to any Azure region), single-digit millisecond latency, elastic scale (throughput in RU/s), **5 consistency levels: Strong, Bounded staleness, Session, Consistent prefix, Eventual**.

**DynamoDB (AWS) in 4 lines:** fully managed, serverless key-value + document store. Primary key = **partition key** (hashed to choose the partition) or partition key + **sort key** (range queries, sorting inside a partition). **Global Secondary Index (GSI)** = alternative keys for other access patterns. Data replicated 3 ways across Availability Zones; eventually consistent reads by default, strongly consistent optional.

**Firestore (Google) in 3 lines:** serverless document database (Firebase); data in **collections → documents → fields** (plus subcollections); real-time sync and offline support for mobile apps; strong consistency; scales automatically.

---

## B8. Neo4j and Cypher

**~5 marks in the mid (Q1b). Lecture 6.**

### In plain words
A **graph database** stores **nodes** (things: Patient, Doctor) and **relationships** (arrows: TREATED_BY), both with properties. **Cypher** is Neo4j's query language: `(n:Label {prop: value})` is a node, `-[:TYPE]->` is a relationship.

| Task | Cypher |
|---|---|
| create node | `CREATE (p:Patient {patient_id: 1, name: 'Ali'})` |
| create relationship | `MATCH (a:Patient {name:'Ali'}), (b:Doctor {name:'Dr. Khan'}) CREATE (a)-[:TREATED_BY]->(b)` |
| update | `MATCH (p:Patient {name:'Usman'}) SET p.disease = 'Pneumonia'` |
| query | `MATCH (d:Doctor)-[:ASSIGNED_TO]->(w:Ward) RETURN d.name, w.ward_name` |
| delete | `MATCH (p:Patient {name:'Ali'}) DETACH DELETE p` |

### Worked answer — Spring 2026 mid Q1b (hospital)
*(The paper doesn't say who treats whom; state an assumption. The tables' order matches: Ali → Dr. Khan → Ward A, Sara → Dr. Ahmed → Ward B, Usman → Dr. Fatima → Ward C.)*

**(a) Nodes and relationships**
```cypher
CREATE (p1:Patient {patient_id: 1, name: 'Ali',   age: 25, disease: 'Flu'}),
       (p2:Patient {patient_id: 2, name: 'Sara',  age: 30, disease: 'Fever'}),
       (p3:Patient {patient_id: 3, name: 'Usman', age: 40, disease: 'Diabetes'}),
       (d1:Doctor {doctor_id: 101, name: 'Dr. Khan',   specialization: 'General Physician'}),
       (d2:Doctor {doctor_id: 102, name: 'Dr. Ahmed',  specialization: 'ENT Specialist'}),
       (d3:Doctor {doctor_id: 103, name: 'Dr. Fatima', specialization: 'Endocrinologist'}),
       (w1:Ward {ward_id: 201, ward_name: 'Ward A', type: 'General'}),
       (w2:Ward {ward_id: 202, ward_name: 'Ward B', type: 'ENT'}),
       (w3:Ward {ward_id: 203, ward_name: 'Ward C', type: 'Diabetes Care'}),
       (p1)-[:TREATED_BY]->(d1), (p2)-[:TREATED_BY]->(d2), (p3)-[:TREATED_BY]->(d3),
       (p1)-[:ADMITTED_IN]->(w1), (p2)-[:ADMITTED_IN]->(w2), (p3)-[:ADMITTED_IN]->(w3),
       (d1)-[:ASSIGNED_TO]->(w1), (d2)-[:ASSIGNED_TO]->(w2), (d3)-[:ASSIGNED_TO]->(w3);
```
**(b) Update Usman's disease**
```cypher
MATCH (p:Patient {name: 'Usman'})
SET p.disease = 'Pneumonia'
RETURN p;
```
**(c) All doctors working in any ward**
```cypher
MATCH (d:Doctor)-[:ASSIGNED_TO]->(w:Ward)
RETURN DISTINCT d.name, d.specialization, w.ward_name;
```

Mistakes: relationship names with spaces (`ADMITTED IN` → write `ADMITTED_IN`); forgetting `MATCH` before `SET`; using `=` inside `{}` (it's `name: 'Ali'`, a colon).

---

## B9. Query optimization rules and access paths

**Lecture 13 (taught after the mid, not yet on a paper, so likely).**

- **Access paths:** **full (sequential) scan** reads every row/document (high I/O); **index access path** searches the index → gets the record pointer → fetches the row (much lower cost).
- **Which one is chosen** depends on table size, index availability and **predicate selectivity**: if the query returns 2 rows, use the index; if it returns 90% of rows, a full scan can be cheaper (using an index for almost all rows adds overhead). Example: `WHERE id = 10` (highly selective) → index; `WHERE gender = 'M'` (low selectivity) → may skip index.
- **Query plan** = the strategy the DBMS picks: which index, join order, scan type, sorting strategy. Example `WHERE customerId='C1' AND status='pending'`: plan 1 full scan, plan 2 index on customerId then filter status, plan 3 compound index `{customerId, status}` → best. In MongoDB, `explain()` shows the winning plan (IXSCAN good, COLLSCAN bad).
- **Optimization rules** (same result, lower cost):
  1. **Selection pushdown** — filter before joining: `SELECT * FROM (SELECT * FROM Orders WHERE status='pending') O JOIN Customers C ON O.cid = C.id` → fewer rows enter the join. (MongoDB: `$match` first.)
  2. **Projection pushdown** — read only needed columns (`SELECT name`, not `*`). (MongoDB: `$project` early.)
  3. **Use indexes when beneficial** (selective predicates).
  4. **Avoid unnecessary sorting** — `ORDER BY email` with an index on email needs no sort.
  5. **Predicate simplification** — `age > 18 AND age > 10` → `age > 18`.

---

## C. Quick-fire definitions

Short 2-mark answers. One or two lines each.

- **NoSQL:** "Not only SQL"; non-relational databases with flexible schema, horizontal scaling, high availability. Types: **document** (MongoDB), **key-value** (Redis, DynamoDB), **column-family** (Cassandra, HBase), **graph** (Neo4j).
- **Vertical vs horizontal scaling:** scale **up** = bigger machine (costly, limited, single point of failure); scale **out** = more commodity machines (sharding + replication).
- **CAP theorem:** in a distributed system during a network **P**artition you can keep only one of **C**onsistency (all replicas show the same latest data) and **A**vailability (every request gets an answer). MongoDB = CP by default; Cassandra, DynamoDB = AP; single-node RDBMS = CA.
- **ACID:** Atomicity (all or nothing), Consistency (valid state to valid state), Isolation (concurrent transactions don't interfere), Durability (committed data survives crashes).
- **BASE:** Basically Available, Soft state, Eventual consistency (replicas agree eventually).
- **Replica set (MongoDB):** 1 primary (all writes) + secondaries (copies via the **oplog**) + optional arbiter (votes only). If the primary fails, an **election** picks a new one (automatic failover). **Replication lag** = delay before a secondary has the latest write → stale reads from secondaries.
- **Sharded cluster:** shards (each a replica set) + **config servers** (chunk → shard map) + **mongos** routers (send queries to the right shard). **Chunks** are split and moved by the **balancer**.
- **Consistent hashing:** nodes and keys on a hash ring; a key goes to the next node clockwise; adding a node moves only the keys between it and its predecessor (Voldemort, Dynamo, Cassandra).
- **Distributed key-value store API:** `get(key)`, `put(key, value)`, `delete(key)`, `execute(key, operation, params)`; no joins across partitions.
- **HBase:** BigTable-style column store on HDFS; namespace → table → column families → column qualifiers → cells with **timestamped versions**; table split into **regions** on region servers; master + ZooKeeper; operations create, put, get, scan.
- **Cassandra snitches:** tell Cassandra the network topology so reads/writes go to the best nodes: SimpleSnitch (just the ring), RackInferringSnitch (rack/data center from IP address), PropertyFileSnitch (from a config file); all track latency to route to faster nodes.
- **Shared-nothing vs shared-disk:** shared-nothing = each node its own CPU, memory, disk and data subset (scales well; needs 2PC for multi-node transactions, rebalancing when nodes change); shared-disk = nodes share disks (Oracle RAC; no rebalancing, a surviving node takes over; cache coherency loads the network).
- **Schema validation (checks):** `db.runCommand({ collMod: "contacts", validator: { $or: [ { phone: { $exists: true } }, { email: { $exists: true } } ] }, validationAction: "warn" })` (or `"error"`).
- **$lookup:** the aggregation stage for a join: `{ $lookup: { from, localField, foreignField, as } }`.
- **ObjectId:** default `_id`, 12 bytes, starts with a timestamp, so it is roughly time-ordered.
- **TTL index:** deletes documents automatically after `expireAfterSeconds` on a Date field.

---

## Graded practice: Easy, Medium, Hard (tricky)

Teachers set each paper so it separates students into three groups: **Easy** parts that every prepared student gets (below-average students lose marks here only if they skipped the topic), **Medium** parts that need the method done properly (average students), and **Hard / tricky** parts with a hidden trap that only toppers notice. To get full marks you must get all three. For every Hard question below there is **The trap** (what most students write) and **How a topper spots it** (the habit that catches it).

> Roman Urdu note: Hard sawal mein aksar ek "chhupi hui" baat hoti hai — field array ke andar hai, `_id` projection mein aa raha hai, ya lock parent pe bhi lagta hai. Har Hard sawal parh ke pehle khud se poocho: "is mein trap kya hai?"

### A1. Indexes and ESR

**Easy.** What do COLLSCAN and IXSCAN mean in `explain()`? Which one is better for a query returning 5 of 1 million documents?
> COLLSCAN = the whole collection is read; IXSCAN = an index is used to jump to matching entries. IXSCAN is better here: it reads about 5 documents instead of 1 million.

**Medium.** `db.users.find({ city: "Lahore", age: { $gt: 20 } }).sort({ name: 1 })`. Give the best compound index and the plan it gives.
> ESR: equality `city`, sort `name`, range `age` → `db.users.createIndex({ city: 1, name: 1, age: 1 })`. Plan: IXSCAN → FETCH, no SORT stage.

**Hard (tricky).** Index `{ dept: 1, cgpa: 1 }` exists. Is `db.students.find({ dept: "CS" }, { dept: 1, cgpa: 1 })` a covered query?
> **No.** The projection doesn't exclude `_id`, and `_id` is returned by default but is not in the index, so MongoDB must FETCH each document. Fix: `{ _id: 0, dept: 1, cgpa: 1 }` → IXSCAN + PROJECTION, `totalDocsExamined: 0`.
> **The trap:** students see "all fields are in the index" and say yes.
> **How a topper spots it:** for any "covered" question, they check three things: filter fields in index, projected fields in index, **`_id: 0` written**. (Also: if an indexed field is an array, the index is multikey and can't cover.)

**Hard (tricky) 2.** Index `{ a: 1, b: 1, c: 1 }`. Which of these can use it: (i) `find({a: 5})` (ii) `find({a: 5, b: 2})` (iii) `find({b: 2, c: 3})` (iv) `find({a: 5}).sort({b: -1})`?
> (i) yes, (ii) yes, (iii) **no** (doesn't start with `a`: left-prefix rule), (iv) yes — equality on `a`, then the index is walked backwards for `b: -1`.
> **The trap:** saying (iii) uses it because `b` and `c` are "in the index".
> **How a topper spots it:** an index is a phone book sorted by surname then first name: you can't look up by first name alone.

### A2. Locks

**Easy.** Which lock mode conflicts with every other mode? Which two modes are always compatible with each other?
> X conflicts with everything. IS and IX are compatible with each other (and IS–IS, IX–IX).

**Medium.** T1 holds IS on database `shop`. T2 wants to update a document in `shop.orders`. List the locks T2 takes and say if it waits.
> T2 takes IX on global, IX on `shop`, IX on `orders`, X on the document. At database level IX vs T1's IS is compatible, so **T2 runs without waiting** (unless someone holds a conflicting lock on that same document).

**Hard (tricky).** T1 is reading the **whole** `orders` collection and holds **S** on it. T2 wants to update **one** document in `orders`. "T2 only locks one document, so there is no conflict." True?
> **False — T2 waits.** Before taking X on the document, T2 must take **IX on the collection**. IX vs S is incompatible, so T2 waits until T1 releases S.
> **The trap:** checking only the document level and forgetting that intent locks go up the hierarchy.
> **How a topper spots it:** they write the full lock path for every operation (TOP → DB → collection → document) and check each level separately.

### A3. Aggregation

**Easy.** Count reviews per category.
> `db.reviews.aggregate([ { $group: { _id: "$category", total: { $sum: 1 } } } ])`

**Medium.** Top 3 drivers by average rating, only drivers with at least 2 trips.
> ```js
> db.trips.aggregate([
>   { $group: { _id: "$driver_id", trips: { $sum: 1 }, avg_rating: { $avg: "$rating" } } },
>   { $match: { trips: { $gte: 2 } } },          // filter AFTER group, on the new field
>   { $sort:  { avg_rating: -1 } },
>   { $limit: 3 }
> ])
> ```

**Hard (tricky).** Orders have `total_amount` and an `items` array. "Total revenue of orders that contain at least one electronics item." A student writes `$unwind: "$items"` → `$match: {"items.category": "electronics"}` → `$group: { _id: null, rev: { $sum: "$total_amount" } }`. What's wrong?
> An order with **two** electronics items becomes two documents after `$unwind`, so its `total_amount` is added **twice**. In a test set (300 with 2 electronics items, 100 with 1, 50 with none) the wrong pipeline gives 700; the right answer is 400. Correct:
> ```js
> db.orders.aggregate([
>   { $match: { "items.category": "electronics" } },     // matches orders whose array has it; no unwind
>   { $group: { _id: null, revenue: { $sum: "$total_amount" } } }
> ])
> ```
> **The trap:** using `$unwind` by habit whenever there is an array.
> **How a topper spots it:** they ask "am I summing an **order-level** field or an **item-level** field?" Order-level → don't unwind. Item-level (`price × quantity`) → unwind.

**Hard (tricky) 2.** `find({ rating: { $gt: 3 }, rating: { $lt: 5 } })` — what does it return?
> Only the **second** condition is used (`rating < 5`), because an object can't have the same key twice; the first is overwritten. Correct: `{ rating: { $gt: 3, $lt: 5 } }`.

### A4. Embed or reference

**Easy.** User and their one home address — embed or reference?
> Embed: 1-to-1, always read with the user.

**Medium.** Blog post with comments (popular posts get thousands).
> Reference (`comments` collection with `post_id`), or combine with the Subset pattern: keep the latest 5 comments embedded for the page and the rest in `comments`. Reason: unbounded array, 16 MB, comments loaded/paged separately.

**Hard (tricky).** An order needs the product's name and price. Products are shared by many orders, so "reference" seems right. What should you do?
> **Embed a copy** of `name` and `price` in each order line (`items: [{ product_id, name, price_at_purchase, quantity }]`) and also keep `product_id` as a reference. The price on an order must stay what the customer paid; if you only reference the product, a later price change would silently change old orders and invoices.
> **The trap:** applying "shared → reference" mechanically.
> **How a topper spots it:** they ask "should this value change when the source changes?" If **no** (historical snapshot: price paid, address shipped to), copy it.

### A5. Bucket and Subset

**Easy.** Which pattern fits IoT sensor readings every second? Which fits "product with 5,000 reviews, page shows 10"?
> Bucket; Subset.

**Medium.** Design a daily bucket for a bank account's transactions.
> `{ account_no: "PK-1001", day: ISODate("2026-12-22"), count: 3, total_debit: 7000, total_credit: 20000, transactions: [ { t, type: "debit", amount: 5000 }, … ] }`, index `{ account_no: 1, day: -1 }`.

**Hard (tricky).** A device sends **one reading per second**. A student designs **one bucket per device per day**. Problem?
> 86,400 readings per document: the document becomes very large (risks the 16 MB limit with big readings), every `$push` rewrites a huge document, and reads return far more than needed. Fix: smaller windows (per hour = 3,600) and/or a cap: upsert with `count: { $lt: 1000 }` in the filter so a new bucket starts automatically.
> **The trap:** "bigger bucket = fewer documents = always better".
> **How a topper spots it:** they multiply rate × window before choosing the window.

**Hard (tricky) 2.** How do you keep "only the latest 10 reviews" in the product document when a new review arrives?
> `db.products.updateOne({ _id: "P1" }, { $push: { recent_reviews: { $each: [ newReview ], $slice: -10 } } })` and also `insertOne` the review into `reviews`. `$slice: -10` keeps the last 10.

### B1–B2. PNUTS and flexible data model

**Easy.** Name the five parts of PNUTS.
> Clients, routers, tablet controller, tablets, tablet servers.

**Medium.** Explain the path of one read request in PNUTS.
> Client → router → router looks up which tablet holds the key in its copy of the partition map → forwards to that tablet server → server reads the record → reply to client.

**Hard (tricky).** "The routers keep the master copy of the partition map." True?
> **False.** The **tablet controller** keeps the master copy and does load balancing; routers only keep a cached copy. When the controller moves or splits a tablet, routers' copies are updated from the controller.
> **How a topper spots it:** one component = one job: routers route, controller manages metadata.

**Hard (tricky) 2.** In a flexible model, `find({ phone: null })` — which documents come back?
> Documents where `phone` is `null` **and** documents with **no `phone` field at all**. To get only missing ones: `{ phone: { $exists: false } }`. This is exactly how sparse data behaves: an absent field is not the same as a stored NULL.

### B3–B5. Architecture, partitioning, 2PC, CAP

**Easy.** Define a hotspot.
> One shard/node gets most of the traffic while others are idle, so it becomes a bottleneck.

**Medium.** Choose a shard key for a chat app's `messages` (queries: "messages of conversation X, newest first").
> `{ conversation_id: 1, sent_at: 1 }` (or hashed `conversation_id`): high cardinality, writes spread across conversations, and the main query is targeted to one shard. Not `sent_at` alone (always increasing → hotspot).

**Hard (tricky).** "Shard on `{ status: 'hashed' }` (values: pending, shipped, delivered) to spread writes evenly." Good?
> **No.** Hashing spreads **distinct values**, and there are only 3, so at most 3 chunks can ever exist; most orders are "delivered", so one chunk is huge and can't be split (jumbo chunk) and that shard becomes a hotspot.
> **How a topper spots it:** they check **cardinality first**; hashing never adds cardinality.

**Hard (tricky) 2.** In 2PC a participant has voted READY and then the coordinator crashes. Can the participant commit on its own to free its locks?
> **No.** It doesn't know if others voted ABORT. It is **in doubt** and must wait (holding locks) until the coordinator recovers or tells it the decision. This is the blocking problem.

**Hard (tricky) 3.** "MongoDB is CP, so reads are always up to date." True?
> Only when reading from the **primary**. With `readPreference: "secondary"`, reads can be stale because of replication lag.

### B6–B8. Hadoop, Cosmos DB, Cypher

**Easy.** What does YARN do in Hadoop 2.0?
> Manages cluster resources (ResourceManager, NodeManagers, per-job ApplicationMaster, containers), separate from MapReduce.

**Medium.** List Cosmos DB's 5 consistency levels from strongest to weakest.
> Strong, Bounded staleness, Session, Consistent prefix, Eventual.

**Hard (tricky).** Can the reducer for "average temperature per city" also be used as the combiner?
> **Not as-is.** The average of averages is wrong when groups have different sizes: mapper 1 sees 10 and 20 (avg 15), mapper 2 sees 30 (avg 30); average of averages = 22.5 but the true average is 20. Use a combiner that outputs **(sum, count)** and let the reducer divide total sum by total count. (Word count's sum works as a combiner because sums can be added in any order.)

**Hard (tricky) 2 — Cypher.** A student creates a relationship with `CREATE (p:Patient {name:'Ali'})-[:TREATED_BY]->(d:Doctor {name:'Dr. Khan'})` after the nodes already exist. Result?
> `CREATE` makes **new** nodes, so you get **duplicate** Ali and Dr. Khan nodes. Correct: find existing nodes first — `MATCH (p:Patient {name:'Ali'}), (d:Doctor {name:'Dr. Khan'}) CREATE (p)-[:TREATED_BY]->(d)` (or use `MERGE`, which creates only if missing).

### B9. Query optimization

**Easy.** What is selection pushdown?
> Applying filters as early as possible (before joins) so fewer rows are processed.

**Medium.** Index exists on `gender`. Query `WHERE gender = 'M'` returns 55% of rows. Will the optimizer use the index?
> Probably **not**: low selectivity; following the index then fetching more than half the rows costs more than one full scan.

**Hard (tricky).** `explain()` shows IXSCAN, yet the query is still slow: `nReturned: 12`, `totalKeysExamined: 480000`, and a SORT stage. What's wrong?
> The index is used but **in the wrong field order** (range or low-selectivity field first, sort field after the range), so it scans 480,000 keys to return 12 and still sorts in memory. Fix the order with ESR so keys examined ≈ nReturned and the SORT stage disappears.
> **How a topper spots it:** they never stop at "IXSCAN = good"; they compare **totalKeysExamined vs nReturned** and look for a SORT stage.

### Lab 7. Procedures, exceptions, triggers (Oracle)

**Easy.** Write a procedure `add_course(p_cno, p_title, p_crhr)` that inserts a course, and run it.
> ```sql
> CREATE OR REPLACE PROCEDURE add_course (p_cno IN NUMBER, p_title IN VARCHAR2, p_crhr IN NUMBER) AS
> BEGIN
>   INSERT INTO course (cno, ctitle, crhr) VALUES (p_cno, p_title, p_crhr);
>   COMMIT;
> END;
> /
> BEGIN add_course(103, 'Advanced Database', 3); END;
> /
> ```

**Medium.** Procedure `show_patient(p_id)` that prints the patient's name, and prints "Patient not found" if there is no such id.
> ```sql
> CREATE OR REPLACE PROCEDURE show_patient (p_id IN patient.pat_id%TYPE) AS
>   v_name patient.fname%TYPE;
> BEGIN
>   SELECT fname INTO v_name FROM patient WHERE pat_id = p_id;
>   DBMS_OUTPUT.PUT_LINE('Patient: ' || v_name);
> EXCEPTION
>   WHEN NO_DATA_FOUND THEN
>     DBMS_OUTPUT.PUT_LINE('Patient not found');
> END;
> /
> BEGIN show_patient(99); END;     -- prints: Patient not found
> /
> ```

**Hard (tricky).** "Show the patient name for a diagnosis": `SELECT p.fname INTO v_name FROM patient p JOIN treatment t ON t.pat_id = p.pat_id WHERE t.diagnosis = p_diag;` with `EXCEPTION WHEN NO_DATA_FOUND`. Run with `'Malaria'`. What happens?
> Two patients have Malaria, so `SELECT … INTO` returns **2 rows** and raises **TOO_MANY_ROWS (ORA-01422)**, which the handler doesn't catch → the procedure fails. Fix: loop over a cursor (`FOR r IN (SELECT …) LOOP DBMS_OUTPUT.PUT_LINE(r.fname); END LOOP;`) or add `WHEN TOO_MANY_ROWS THEN …`.
> **The trap:** testing only with an id that returns one row.
> **How a topper spots it:** every `SELECT … INTO` gets two questions: "what if 0 rows?" (NO_DATA_FOUND) and "what if more than 1?" (TOO_MANY_ROWS).

**Hard (tricky) 2.** A row-level trigger on `employee` checks that the new salary is not above the **average salary** with `SELECT AVG(salary) INTO v_avg FROM employee;`. Why does the UPDATE fail?
> **ORA-04091: table EMPLOYEE is mutating** — a row-level trigger can't query the table it is firing on. Fix: a **compound trigger** (collect in the row section, check in the `AFTER STATEMENT` section), or a statement-level trigger, or compute the limit without reading the same table. (Lab 7's solved example 10, the "no more than five book deletes" trigger, shows the compound-trigger syntax: count in `AFTER EACH ROW`, check in `AFTER STATEMENT`.)

### Lab 9/13. SQL → document, $jsonSchema

**Easy.** Map: table, row, column, primary key, foreign key, join.
> Collection, document, field, `_id`, reference, embedding or `$lookup`.

**Medium.** Write a validator so every prescription has `patient_id`, `doctor_id` and a non-empty `medicines` array.
> ```js
> db.createCollection("prescriptions", { validator: { $jsonSchema: {
>   bsonType: "object",
>   required: [ "patient_id", "doctor_id", "medicines" ],
>   properties: {
>     patient_id: { bsonType: "string" },
>     doctor_id:  { bsonType: "string" },
>     medicines:  { bsonType: "array", minItems: 1,
>                   items: { bsonType: "object", required: [ "name", "dose" ] } } } } },
>   validationAction: "error" })
> ```

**Hard (tricky).** A validator has `age: { bsonType: "int" }`. In the shell, `db.patients.insertOne({ name: "Ali", age: 25 })` is **rejected**. Why?
> In the mongo shell a plain number like `25` is stored as a **double**, not an int. Use `bsonType: ["int", "double"]` (or `"number"`), or insert `NumberInt(25)`.
> **Hard 2:** with `validationAction: "warn"`, invalid documents are **still inserted** (only a warning is logged). Use `"error"` to block them.

### Lab 10. Index types

**Easy.** Create an index that deletes session documents 1 hour after `created_at`.
> `db.sessions.createIndex({ created_at: 1 }, { expireAfterSeconds: 3600 })`

**Medium.** Search products by keywords in `name` and `description`.
> `db.products.createIndex({ name: "text", description: "text" })` then `db.products.find({ $text: { $search: "wireless headphones" } })`. (Only **one** text index per collection, so put both fields in it.)

**Hard (tricky).** `db.products.createIndex({ tags: 1, sizes: 1 })` where both `tags` and `sizes` are arrays → error. Why?
> A compound **multikey** index can have **at most one array field** per document ("cannot index parallel arrays"). Make two separate indexes, or restructure one field.
> **Hard 2:** a TTL index on a field stored as a **string** (`"2026-12-22"`) never deletes anything: TTL works only on **Date** values.

### Lab 11. explain() and patterns

**Easy.** Name the stages COLLSCAN, IXSCAN, FETCH, SORT in one line each.
> Full collection read; index scan; fetch full documents for index matches; in-memory sort (avoid).

**Medium.** Trips query: `city = "Lahore"`, `tripDate` between 1 and 31 May, sort by `fare` descending. Index?
> `{ city: 1, fare: -1, tripDate: 1 }` (E, S, R).

**Hard (tricky).** The manual's e-commerce case gives index `{ category: 1, price: 1, rating: -1 }` for "Electronics priced below 100,000, sorted by rating descending". Is it optimal?
> **No — it breaks ESR**: `price` is the range and comes before the sort field `rating`, so a SORT stage remains. Better: `{ category: 1, rating: -1, price: 1 }`. In the lab, write the better index **and one sentence saying why**; that sentence is what earns the full mark.

---

## Mistakes that lose marks

1. **Answering a case study with theory only.** If the question gives a sample document, your answer must contain code that uses those exact field names.
2. **No justification.** "Use referencing." gets 1 of 4. "Referencing, because thousands of videos (unbounded, 16 MB limit) and videos are searched alone; trade-off: needs `$lookup`" gets 4 of 4.
3. **Wrong ESR order** (range before sort), and saying queries use IXSCAN "by default".
4. **Lock answers that say "fails"** instead of "waits/blocked until release".
5. **`$` mistakes in aggregation:** `"$fare"` inside accumulators, `$sum: 1` to count, sort on the renamed field.
6. **No diagram** where the question says "draw" or "diagrammatically" (PNUTS, Hadoop, 2PC). A neat boxed diagram is often half the marks.
7. **Skipping the trade-off sentence.** End long answers with "this improves X at the cost of Y".
8. **Spending time on graph algorithms** (AVL, Dijkstra) before the MongoDB topics. They were not on either Spring 2026 paper.

---

## Mixed practice paper with answers

Do these with the answers covered, after the graded practice. Each mirrors a real past-paper question.

**P1 (index, 6 marks).** Collection `students { reg_no, dept, semester, cgpa, city }`. Frequent query: students of dept "CS" in semester 6 with cgpa > 3.0, sorted by cgpa descending. (a) Default plan? (b) Best index (ESR). (c) Make a covered query returning only reg_no and cgpa.

> (a) Only `_id` is indexed → COLLSCAN + in-memory SORT.
> (b) Here the sort field and the range field are the same (`cgpa`), so: `db.students.createIndex({ dept: 1, semester: 1, cgpa: -1 })` — equality `dept`, `semester`, then `cgpa` serves both the range and the sort. Plan: IXSCAN → FETCH, no SORT.
> (c) `db.students.createIndex({ dept: 1, semester: 1, cgpa: -1, reg_no: 1 })` and `db.students.find({ dept: "CS", semester: 6, cgpa: { $gt: 3.0 } }, { _id: 0, reg_no: 1, cgpa: 1 }).sort({ cgpa: -1 })` → all fields in the index, `_id` excluded → IXSCAN + PROJECTION, `totalDocsExamined: 0`.

**P2 (locks, 4 marks).** T1 holds S on collection `orders`. T2 requests IX on `orders`. T3 requests IS on `orders`. What happens?

> T2: IX vs held S → incompatible → **T2 waits** (a writer can't start inside a collection someone is reading as a whole). T3: IS vs held S → compatible → **granted**. When T1 releases S (and T3's IS is compatible with IX), T2 gets IX.

**P3 (aggregation, 6 marks).** Orders `{ status, items: [ { category, price, quantity } ] }`. Total revenue per category for paid orders, highest first.

> ```js
> db.orders.aggregate([
>   { $match:  { status: "paid" } },
>   { $unwind: "$items" },                                   // one document per item
>   { $group:  { _id: "$items.category",
>                revenue: { $sum: { $multiply: [ "$items.price", "$items.quantity" ] } } } },
>   { $sort:   { revenue: -1 } }
> ])
> ```
> `$unwind` is needed because the categories are inside an array.

**P4 (modelling, 6 marks).** A university: Student (reg_no, name), Address (one per student), Courses (a student takes 5–6 per semester; a course has 300 students). Embed or reference each?

> Address → **embed** (1-to-1, always read with the student). Courses ↔ Students is **many-to-many** with large "many" on the course side → **reference**: keep a `courses` collection and store an array of course ids in the student (`course_ids: ["CSC316", "CSC301"]`, bounded at about 6) or an `enrollments` collection `{ reg_no, course_id, semester, grade }`. Don't embed 300 students inside a course.

**P5 (bucket, 4 marks).** A smart meter sends a reading every minute. Design an hourly bucket and say two benefits.

> `{ meter_id: "M7", hour: ISODate("2026-12-22T09:00:00Z"), count: 60, sum_kwh: 12.4, readings: [ { m: 0, kwh: 0.21 }, … ] }`, index `{ meter_id: 1, hour: 1 }`. Benefits: 60× fewer documents and smaller index; hourly average = `sum_kwh / count` without reading the array.

**P6 (theory, 4 marks).** A social app shows like-counts that are sometimes a few seconds behind. Which CAP choice is this? Is it acceptable?

> AP with eventual consistency (BASE): replicas are updated asynchronously, so a replica may show an older count for a moment, but the app always responds. Acceptable for likes (no harm from a slightly old number); not acceptable for bank balances, which need CP / strong consistency.

**P7 (partitioning, 4 marks).** Orders are sharded by range on `order_date`. On sale day one shard is at 100% and others idle. Why, and fix?

> `order_date` always increases, so with range partitioning every new order falls into the last chunk → one shard takes all writes (hotspot). Fix: hashed shard key (`{ order_id: "hashed" }`) or compound `{ customer_id: 1, order_date: 1 }` so writes spread; trade-off: date-range queries become scatter-gather with hashing.

**P8 (2PC, 4 marks).** In 2PC, participant P2 votes ABORT. What does the coordinator do?

> Not all voted READY, so the coordinator logs `<abort T>` and sends GLOBAL ABORT to all; P1 and P3 roll back their prepared changes and ACK. The transaction leaves no change on any node (atomicity).

**P9 (Cypher, 3 marks).** Find the names of patients treated by Dr. Khan.

> `MATCH (p:Patient)-[:TREATED_BY]->(d:Doctor {name: 'Dr. Khan'}) RETURN p.name;`

**P10 (query optimization, 3 marks).** Rewrite for efficiency: `SELECT * FROM Orders O JOIN Customers C ON O.cid = C.id WHERE O.status = 'pending'`.

> Selection pushdown + projection pushdown: `SELECT O.order_id, C.name FROM (SELECT order_id, cid FROM Orders WHERE status = 'pending') O JOIN Customers C ON O.cid = C.id;` — fewer rows and columns enter the join; same result.

---

## If you only have 2 hours

| Time | Do | Why |
|---|---|---|
| 0:00–0:15 | Section 2 (MongoDB in 15 minutes) | everything else uses it |
| 0:15–0:45 | A1 Indexes + ESR; write the Q4 answer once from memory | ~16 marks |
| 0:45–1:05 | A2 Locks; draw the compatibility table 3 times; write Q5 | 10 marks, fastest to learn |
| 1:05–1:30 | A3 Aggregation template + Q3; A4 embed/reference + Q2 | ~12 marks |
| 1:30–1:40 | A5 Bucket document (copy the driver example once) | ~4 marks |
| 1:40–1:55 | B1 PNUTS diagram, B2 flexible model table, B4 range vs hash table, B5 2PC diagram | ~15 marks of "draw/compare" |
| 1:55–2:00 | Last-night list below | recall |

If you have more time, add in this order: B3 case-study keywords → B6 Hadoop → B7 Cosmos DB → B8 Cypher → B9 optimization rules → section C → practice questions.

---

## Last-night list (one page)

**Indexes**
- Default: only `_id` indexed → COLLSCAN (+ SORT if sorted).
- `createIndex({ eq1: 1, eq2: 1, sortField: -1, rangeField: 1 })` = **ESR**.
- `find(...).sort(...).explain("executionStats")` → read `stage`, `nReturned`, `totalKeysExamined`, `totalDocsExamined`, `executionTimeMillis`.
- B-tree, log n. Covered query: all fields in index + `_id: 0` → docs examined 0.
- Cost: storage + slower writes.

**Locks**
```
        IS  IX  S   X
   IS   ✔   ✔   ✔   ✘
   IX   ✔   ✔   ✘   ✘
   S    ✔   ✘   ✔   ✘
   X    ✘   ✘   ✘   ✘
```
- Write = IX on parents + X on doc. Read = IS on parents + S.
- fsyncLock = global S → inserts (IX) **blocked** until `fsyncUnlock()`, reads (IS) allowed.
- Conflict = **wait**, not fail.

**Aggregation**
- `$match` → `$group { _id: "$field", n: { $sum: 1 }, avg: { $avg: "$f" } }` → `$sort { n: -1 }`.
- `$unwind` for arrays, `$lookup { from, localField, foreignField, as }` for joins, `$project` to pick fields.
- Optimize: `$match` first (uses index), `$project` early, index on `$match` fields.

**Modelling**
- Embed: 1-to-few, read together, owned. Reference: 1-to-many large, searched alone, shared, 16 MB.
- Extended reference = copy a rarely-changing parent field into the child.

**Patterns**
- Bucket: time window per document + `count`/`sum` (avg = sum/count); IoT, time series.
- Subset: keep the most-used part (last 10 reviews) in the main doc → working set fits RAM.

**Theory**
- PNUTS: Clients → Routers → Tablet servers (tablets); Tablet controller = master partition map + load balancing.
- Flexible model: each record its own fields; dynamic (no ALTER TABLE), sparse (no NULLs).
- Case keywords: key-based partition = sharding; copies = replication; async + temporary inconsistency = eventual consistency / BASE / AP; own CPU+disk per node = shared-nothing.
- Range (good for ranges, hotspot risk) vs hash (even spread, ranges = scatter-gather).
- 2PC: PREPARE → READY/ABORT → GLOBAL COMMIT/ABORT → ACK; blocking if coordinator dies.
- Hadoop 1: HDFS + MapReduce (JobTracker, TaskTrackers). Hadoop 2: + YARN (ResourceManager, NodeManager, ApplicationMaster, containers), runs non-MapReduce engines.
- Cosmos DB: multi-model APIs (NoSQL, MongoDB, Cassandra, Gremlin, Table, PostgreSQL); schema-agnostic = indexes every property automatically; 5 consistency levels.
- Cypher: `CREATE (n:Label {k: v})`, `(a)-[:REL]->(b)`, `MATCH … SET …`, `MATCH … RETURN …`.

**Exam technique:** choose → code with their field names → "because…" → trade-off. Draw when they say draw.

---

## Lab final: full-marks guide

The lab final covers **Lab 7** (stored procedures, exception handling and triggers in Oracle APEX — the one pre-mid lab the teacher added) and the post-mid **Labs 9, 10, 11 and 13** (the five manuals forwarded in the class group on 21 Dec). Every task in those five manuals is solved in [lab-final-guide-by-lab.md](lab-final-guide-by-lab.md) (manual by manual) and indexed in [lab-final-what-to-prepare.md](lab-final-what-to-prepare.md). This section tells you **what earns full marks** and **what the examiner will ask you in the viva**.

### What full marks look like in any lab task
1. **It runs.** Code that runs with the right output beats long code with one syntax error. Run each unit, fix, run again.
2. **Output is shown.** The manuals ask for "queries and screenshot of output". Show the result of every query (and the error message for every error test).
3. **You test the bad case too.** For every procedure with a check, run it once with good input and once with bad input to show your error message. For a validator, insert one valid and one invalid document. For an index, show `explain` before and after.
4. **Names match the question.** Use exactly the table, collection and field names in the task.
5. **One "why" line per design choice** (embed vs reference, index order, bucket window). Examiners give the last mark for the reason.

### Lab 7 — Oracle procedures, exceptions, triggers

**Full-marks checklist**
- [ ] `CREATE OR REPLACE PROCEDURE name (p_x IN NUMBER, …) AS … BEGIN … END; /` — Oracle style: no `@`, `VARCHAR2`, `:=` for assignment, `ELSIF`.
- [ ] Own rules with `RAISE_APPLICATION_ERROR(-20001, 'clear message')` (codes −20000 to −20999).
- [ ] Built-in errors caught by name: `NO_DATA_FOUND`, `TOO_MANY_ROWS`, `ZERO_DIVIDE`, `DUP_VAL_ON_INDEX`. Never `WHEN OTHERS THEN NULL`.
- [ ] `SELECT … INTO` inside PL/SQL; `SQL%ROWCOUNT = 0` after UPDATE/DELETE to detect "not found".
- [ ] Run with `BEGIN proc(args); END; /` and show `DBMS_OUTPUT` output.
- [ ] Triggers: `BEFORE/AFTER INSERT OR UPDATE OR DELETE ON table FOR EACH ROW`; `:NEW` / `:OLD` in the body; `NEW.col` (no colon) in a `WHEN` clause; `ALTER TRIGGER … DISABLE/ENABLE`, `DROP TRIGGER`.
- [ ] Audit triggers insert `:OLD`/`:NEW` values plus `SYSDATE` and `USER` into the audit table.
- [ ] `COMMIT;` after inserts; check compile errors with `SELECT * FROM user_errors;`.

**Viva questions (with short answers)**
1. *Procedure vs function?* A procedure performs an action and returns values only through OUT parameters; a function returns one value with `RETURN` and can be used inside SQL.
2. *IN, OUT, IN OUT?* IN = passed in (read-only, default); OUT = returned to the caller; IN OUT = both.
3. *What does `RAISE_APPLICATION_ERROR` do?* Stops the program and sends a custom error number (−20000…−20999) and message to the caller; the changes made by that call are undone.
4. *Name three predefined exceptions.* NO_DATA_FOUND, TOO_MANY_ROWS, ZERO_DIVIDE (also DUP_VAL_ON_INDEX, VALUE_ERROR).
5. *`:OLD` vs `:NEW`?* Values before and after the change. INSERT has only `:NEW`, DELETE only `:OLD`, UPDATE both.
6. *Row-level vs statement-level trigger?* Row-level (`FOR EACH ROW`) fires once per affected row; statement-level fires once per statement.
7. *BEFORE vs AFTER trigger?* BEFORE can check or change `:NEW` before it is saved (validation); AFTER runs once the row is written (auditing, logging).
8. *What is a mutating table error?* A row-level trigger reading or changing its own table (ORA-04091); fix with a compound or statement-level trigger.
9. *Why not `WHEN OTHERS THEN NULL`?* It hides every error, so failures go unnoticed.

### Lab 9 and Lab 13 — Hackolade, SQL → document model

**Full-marks checklist**
- [ ] SQL model first: tables, primary keys, foreign keys, relationship types (1:1, 1:M, M:N with junction table).
- [ ] Document: nested object for 1:1 (customer, address), array for 1:few (order items), reference for shared/unbounded (doctors, products).
- [ ] A written **mapping table** (SQL table/column → collection/field) with "embedded" or "referenced" and the reason.
- [ ] Hackolade steps named correctly: New model (MongoDB target) → add collections/fields → ER diagram → **Forward-engineering** (generate JSON Schema / scripts) → **Reverse-engineering** (import JSON documents to rebuild the model).
- [ ] `$jsonSchema` validator with `required`, `bsonType`, `enum`, `minimum`, `minItems`, and 1 valid + 1 invalid test insert.

**Viva questions**
1. *Why embed order items in the order?* Always read with the order, bounded, owned by that order; one read and an atomic update.
2. *Why reference the doctor from an appointment?* The doctor is shared by many appointments and changes on their own; embedding would duplicate and go stale.
3. *Forward vs reverse engineering?* Forward = model → schema/scripts for the database; reverse = existing data/JSON → model.
4. *Why is a doctor's schedule an array, not separate fields?* The number of slots varies; an array of `{ day, start, end }` holds any number and is easy to query and validate.
5. *What happens to a document that breaks the validator?* With `validationAction: "error"` it is rejected; with `"warn"` it is inserted and a warning is logged.
6. *How do you store a many-to-many (students–courses)?* Array of ids on the bounded side, or a separate enrollment collection; never embed the large side.

### Lab 10 — SQL → NoSQL design + indexes

**Full-marks checklist**
- [ ] Mapping rules written out (table → collection, row → document, column → field, PK → `_id`, FK → reference, JOIN → embed / `$lookup`).
- [ ] One example of each index type you're asked for: single, compound, multikey, text, geospatial (`2dsphere`), hashed, plus unique, sparse, TTL, partial options.
- [ ] Each index linked to the query it serves ("this index serves the 'last 10 transactions' query").
- [ ] `explain("executionStats")` shown, and you point at `IXSCAN`, `totalKeysExamined`, `totalDocsExamined`.
- [ ] Trade-offs: storage and slower writes.

**Viva questions**
1. *What is a multikey index?* An index on an array field; one index entry per array element.
2. *Unique vs sparse vs partial?* Unique = no two documents with the same value; sparse = only documents that have the field; partial = only documents matching a filter (e.g. `status: "active"`).
3. *How does TTL work?* A background task (every 60 s) deletes documents whose Date field is older than `expireAfterSeconds`.
4. *Why not index every field?* Each index uses storage/RAM and slows every write.
5. *What does "last 10 transactions" need?* Compound index `{ account_no: 1, date: -1 }` and `.sort({ date: -1 }).limit(10)`.

### Lab 11 — explain(), index order, bucket and subset

**Full-marks checklist**
- [ ] For each task: the query, the index (in ESR order), the expected `explain` stages, and one "why" sentence.
- [ ] Before/after numbers: `totalDocsExamined` drops from the whole collection to about `nReturned`; SORT stage disappears.
- [ ] Bucket tasks: sample bucket document with window start/end, `count`, pre-aggregated totals; the upsert that adds a reading; index on `{ device_id, window_start }`.
- [ ] Subset tasks: main document with the small often-used part (latest N), second collection with the rest; `$push` with `$slice` to keep N.
- [ ] Where the manual's own index breaks ESR (the e-commerce case), write the corrected index and say why.

**Viva questions**
1. *Why does field order in a compound index matter?* The index is sorted by the first field, then the next; ESR order lets MongoDB narrow by equality, return results already sorted and filter the range last.
2. *What does a SORT stage in explain tell you?* The index didn't provide the order, so MongoDB sorted in memory (slower, memory limit).
3. *What is a covered query?* Answered from the index alone: all filter and projected fields indexed, `_id` excluded.
4. *Why bucket time-series data?* Fewer documents, smaller indexes, pre-computed totals, one read per time window.
5. *What problem does the subset pattern solve?* Large documents filling RAM with data that is rarely used; keeping the hot part small keeps the working set in memory.
6. *Bucket pattern's downside?* Extra logic to open new buckets; reading one exact reading means opening its bucket.

### Project viva (right after the lab for remaining groups)
The teacher's checklist for the project (class group, 9 Dec): frequently accessed queries, indexes, database design, the subset pattern and collections; slides: introduction, class diagram, functionalities, contributions. Be ready to answer: *Which queries run most often and which index serves each? Where did you use the subset pattern and why? Why did you embed X but reference Y? What did you personally contribute?*

### Lab study order (if the lab is close)
1. Lab 7 procedures + triggers from memory (they're the most code-heavy; 1 hour).
2. Lab 11 index order + explain (45 min) — also the theory paper's biggest topic.
3. Lab 9/13 document + `$jsonSchema` (45 min).
4. Lab 10 index types (30 min).
5. The Lab Hard (tricky) questions in the graded practice section above (15 min).

#### How the lab and theory overlap

| Lab | Theory topic in this guide |
|---|---|
| Lab 9 / Lab 13 (Hackolade: SQL → document model, embed vs reference, JSON Schema) | [A4](#a4-sql-to-mongodb-embed-or-reference), [B2](#b2-flexible-data-model) |
| Lab 10 (mapping rules, index types, SQL → NoSQL) | [A1](#a1-indexes-collscan-vs-ixscan-explain-esr), [A4](#a4-sql-to-mongodb-embed-or-reference) |
| Lab 11 (explain, COLLSCAN/IXSCAN, compound index order, bucket and subset) | [A1](#a1-indexes-collscan-vs-ixscan-explain-esr), [A5](#a5-bucket-and-subset-patterns) |
| Lab 7 (PL/SQL procedures, exceptions, triggers) | lab only — not in the theory paper |

Time spent on A1, A4 and A5 counts twice: once in the lab, once in the theory paper.

---

*Sources: this teacher's Spring 2026 terminal and midterm papers (BCS-6A/6B); Lectures 5, 6, 9, 12, 13 read again for this guide (Lectures 1–13 were used for theory-final-prep.md); CSC316 syllabus v3.1; lab manuals 7, 9, 10, 11, 13. Queries checked with `verify/exam_guide_checks.py` on mongomock.*
