# Advanced Database Systems (CSC316) — Theory Final Prep

Instructor: Dr. Samra Siddiqui · Text books: *MongoDB in Action* (Banker), *Database System Concepts* (Silberschatz), *Graph Databases in Action*.
Weight: the terminal is **50 of 100** theory marks. Your mid was 23.5/30, so the concepts are there — this sheet is about covering the post-mid units and answering in the shape the teacher wants (case-study, justify, compare).

**How to use this file**
1. Read section 0 (what's examinable) and the one-line summary of each unit.
2. Go unit by unit; each ends with likely questions.
3. Do the practice paper in section 9 under time, then check the model answers.

Lab-style query writing (find / aggregate / indexes) is in [lab-final-prep.md](lab-final-prep.md) — the theory paper can also ask you to write queries, so use that file too.

---

## 0. What is examinable (CSC316 syllabus v3.1)

| Unit | Weeks | Topics | CLO |
|---|---|---|---|
| 1 | 1–3 | NoSQL intro, motivation, RDBMS limits, NoSQL types, SQL vs NoSQL, ACID vs BASE, consistency, vertical vs horizontal scaling, MongoDB use cases & industry adoption | CLO-1 |
| 2 | 4–7 | Data modelling in NoSQL, embedded vs referenced, primary/shard key design, indexing strategy, access patterns, best practices, anti-patterns | CLO-1 |
| 3 | 8–9 | NoSQL in the cloud: MongoDB Atlas, DynamoDB, Firestore, Cosmos DB (+ HBase, Cassandra, Neo4j, PNUTS, Hadoop/MapReduce from the lectures) | CLO-1 |
| 4 | 10–15 | CRUD, advanced querying, aggregation, indexing (single/compound/multikey…), hashing & indexing (Silberschatz ch 11), query optimization (ch 12) | CLO-2 |
| — | 17–18 | **Midterm** | |
| 5 | 16, 19–23 | Transactions, ACID, BASE, CAP, concurrency control (optimistic, versioning, atomic ops, locking), read/write concerns, isolation levels | CLO-3 |
| 6 | 24–32 | Scalability, partitioning/sharding, shard key, chunks, replication & replica sets, failover, replication lag, load balancing (mongos), **link analysis: AVL tree, graph theory, MST, single-source shortest path, Floyd–Warshall, Bellman–Ford, information diffusion** | CLO-3 |

The final is comprehensive but post-mid units (5 and 6) carry the most weight. Questions in assignments were **case studies** ("ShopSphere…": analyse, design, justify, compare) — expect the same style.

> **Your teacher's portal (Learning Resources, checked 21 Dec) has Lectures 1–11 only** — Lecture 9 (distributed DB patterns, Cassandra), 10 (indexes, mapping rules, queries) and 11 (indexing & performance tuning, explain) were uploaded on 20 Dec, so expect them on the paper. The 1 Dec class quiz was on Lectures 7–8 (Cosmos DB, DynamoDB, Firestore, Hadoop).
>
> Lectures 1–13 were available in the shared Drive. Lectures after 13 (transactions onwards and the graph algorithms) weren't, so those sections are written from the syllabus topics and the text books' standard treatment. If the teacher's later slides use a different example, the method is the same.

---

## Unit 1 — NoSQL fundamentals

**NoSQL = "Not only SQL".** Non-relational databases that relax some RDBMS rules (fixed schema, joins, strict ACID) to get scalability, availability and flexibility for big, semi-structured data.

**Why NoSQL (limitations of RDBMS):**
- Rigid schema — every row same columns; schema change = migration.
- Scales **vertically** (bigger machine) — expensive, has a ceiling, single point of failure.
- Joins and strict ACID across nodes are expensive in a distributed setting (2PC, locking).
- Poor fit for semi/unstructured data (JSON, logs, images, sensor data) and very high write rates.
- Object–relational impedance mismatch (app objects ≠ tables).

**Characteristics of NoSQL:** schema flexibility (schema-less / dynamic schema), horizontal scalability (scale out on commodity hardware), high availability through replication, distributed by design (sharding), BASE / tunable consistency, simple APIs (get/put/delete), denormalised data, fast for known access patterns.

**Big Data 3 Vs:** Volume, Velocity, Variety (+ Veracity, Value).

**Types of NoSQL** (learn one example + one use case each):
| Type | Data model | Examples | Best for |
|---|---|---|---|
| Document | JSON/BSON documents | MongoDB, CouchDB, Firestore | catalogues, CMS, user profiles |
| Key-value | key → opaque value (hash table) | Redis, DynamoDB, Voldemort, Riak | sessions, carts, caching |
| Column-family (wide column) | rows with column families, stored by column | Cassandra, HBase, BigTable | time-series, analytics, write-heavy |
| Graph | nodes + edges + properties | Neo4j (Cypher), JanusGraph (Gremlin) | social networks, recommendations, fraud |
| (lecture extras) Cache, streaming | in-memory / streams | Memcached; Flink, Storm | real-time monitoring |
| Multi-model | several models in one | Cosmos DB, ArangoDB | one platform for many shapes |

**SQL vs NoSQL**
| | SQL / RDBMS | NoSQL |
|---|---|---|
| Data model | tables, rows, columns | documents, key-value, columns, graphs |
| Schema | fixed, defined first | flexible / dynamic |
| Query language | SQL (standard) | API / per-product (MQL, CQL, Cypher) |
| Relationships | foreign keys + joins | embedding or references |
| Transactions | ACID | BASE (many now support ACID too) |
| Consistency | strong | eventual or tunable |
| Scaling | vertical | horizontal (sharding) |
| Best for | complex transactions, integrity (banking) | big, changing, distributed data |

**Vertical vs horizontal scaling:** *Scale up* = replace with a more powerful server (CPU/RAM/disk) — simple, no code change, but costly, limited, single point of failure, downtime to upgrade. *Scale out* = add more commodity (COTS) servers and spread data (sharding) and copies (replication) — cheaper per unit, near-unlimited, fault tolerant, but more complex (distribution, consistency).

**MongoDB key facts** (Lectures 1, 2, 10)
- Document store; data stored as **BSON** (binary JSON: more types — Date, ObjectId, int/long/decimal, binary; faster to parse and traverse).
- Max document size **16 MB**; `_id` is the primary key (unique, immutable, any type except array); field names can't start with `$` or contain `.`.
- Default `_id` = **ObjectId**, 12 bytes: 4-byte timestamp + machine/process identifier + counter (sorting by ObjectId ≈ sorting by creation time).
- Mapping: Database→Database, Table→Collection, Row→Document, Column→Field, Index→Index, Join→Embedded document/`$lookup`, Foreign key→Reference, Partition→Shard.
- Features: document model, full index support, replication (replica sets) & high availability, auto-sharding, rich queries & aggregation, fast in-place updates, map/reduce, geospatial.
- Indexes are **B-trees**; up to 64 indexes per collection.

**Use cases** (Lecture 4): CMS, e-commerce catalogue, web/mobile back-ends, real-time analytics (clickstream), IoT/time-series, healthcare records, social networks, gaming (profiles, leaderboards), logging & monitoring.
Common characteristics: large volumes, semi/unstructured data, frequently changing schema, high availability, distributed, cloud/microservices friendly.
Industry adoption: Netflix (content metadata), Uber (geospatial), eBay (catalogue), Adobe (content management), LinkedIn (analytics).
When **not** to use MongoDB: heavy multi-table transactions with strict integrity (core banking ledgers), complex ad-hoc joins/reporting → RDBMS.

**Likely questions:** Define NoSQL and give 4 reasons RDBMS struggles with big data. Compare the four NoSQL types with an example each. Compare SQL vs NoSQL in a table. Vertical vs horizontal scaling with pros/cons. What is BSON and why does MongoDB use it? Give 3 use cases and justify why NoSQL fits.

---

## Unit 2 — Data modelling in NoSQL

**Design principle: model for the queries (access patterns), not for normalisation.** In RDBMS you normalise first, then write queries; in MongoDB you list the queries first, then shape documents so each common query hits one document/collection.

**Relational vs NoSQL modelling**
| Relational | NoSQL |
|---|---|
| Normalised (3NF), no duplication | Denormalised, duplication accepted for speed |
| Joins at query time | Pre-joined (embedded) at write time |
| Schema first | Query/access pattern first |
| Integrity via FK constraints | Integrity in application (or schema validation) |

**Embedded vs referenced**
| Embedding | Referencing (linking) |
|---|---|
| 1:1 and 1:few, "contains" relationship | 1:many (unbounded), many:many |
| Data read together | Data shared by many parents / read separately |
| One read, atomic update (single document is atomic) | No duplication, smaller documents |
| Risk: document growth, 16 MB limit, duplication | Cost: extra queries or `$lookup` (join) |
Example: Order with its line items → embed. Book → Publisher (publisher shared by many books) → reference (`publisher_id`). Student ↔ Course (many-to-many) → array of course ids in student, or an Enrollment collection.

```js
// 1:N via embedding
{ title: "MongoDB: The Definitive Guide", authors: ["Kristina Chodorow","Mike Dirolf"],
  publisher: { name: "O'Reilly Media", founded: 1980, location: "CA" } }
// 1:N via referencing (better when publisher is shared)
{ title: "...", publisher_id: "8798486734" }
{ _id: "8798486734", name: "O'Reilly Media", founded: 1980, location: "CA" }
```

**Key design patterns**
- **Primary key design:** `_id` should be unique, immutable; use natural key if stable (e.g. ISBN) else ObjectId.
- **Shard key design:** high cardinality, low frequency (values evenly spread), non-monotonic (avoid always-increasing values → hotspot), present in most queries (query isolation / targeted queries). Compound shard keys (e.g. `{customer_id: 1, order_date: 1}`) combine locality and spread.
- **Indexing strategy:** index fields used in filters/sorts; ESR rule (Equality → Sort → Range); avoid redundant indexes; covered queries.
- **Access patterns:** read-heavy → embed/denormalise; write-heavy & growing → reference/bucket.
- **Schema patterns** (Lecture 13):
  - **Bucket pattern** — group a stream of measurements into one document per time window (e.g. one doc per sensor per hour with an array of readings + pre-computed count/sum). Fewer documents, smaller indexes, pre-aggregation (avg = sum/count). Use for IoT, time-series, real-time analytics.
  - **Subset pattern** — keep only the frequently used part in the main document (e.g. product + latest 10 reviews), move the rest to another collection. Shrinks the working set so it fits in RAM. Cost: you must manage the subset and extra trips for full data.
  - Others to name: Computed (pre-calculate totals), Extended reference (copy a few fields of the referenced doc), Outlier, Polymorphic, Attribute, Schema-versioning.

**Best practices:** model for your queries; embed what you read together; keep documents bounded; index the fields you filter/sort on; use the shard key in queries; duplicate only rarely changing data; use schema validation for critical fields.

**Anti-patterns:** unbounded arrays (e.g. all comments/transactions inside a user), massive number of collections, too many indexes (slow writes, RAM), bloated documents (working set too big), separating data that's always read together (needs `$lookup` every time), case-insensitive queries without a matching index, monotonically increasing shard key.

**Schema validation (checks — Lecture 12):**
```js
db.runCommand({ collMod: "contacts",
  validator: { $or: [ { phone: { $exists: true } }, { email: { $exists: true } } ] },
  validationAction: "warn" })      // or "error"
```

**Likely questions:** Convert a given ER/relational schema to MongoDB and justify embed vs reference for each relationship. Design documents for a case study (e-commerce, hospital, university, banking). Explain bucket and subset patterns with an example. List 4 anti-patterns. Choose a primary key and shard key and justify.

---

## Unit 3 — NoSQL in the cloud & big-data platforms

**MongoDB Atlas:** fully managed MongoDB DBaaS on AWS/Azure/GCP; automated provisioning, replica sets by default (3 nodes), one-click sharding, auto-scaling, backups, monitoring, global clusters (zone sharding), security (encryption, network access lists).

**Amazon DynamoDB** (Lecture 7)
- Fully managed key-value + document store; serverless; pay-as-you-go; built from the Dynamo paper (2007), launched 2012.
- Table → items → attributes. **Primary key** = partition key (hash) alone, or partition key + **sort key** (range). Sort key enables `==, <, >, between, begins_with`, sorted results, top-N.
- Data is hashed on the partition key into partitions (≈10 GB each, 3000 RCU/1000 WCU per partition); each partition **replicated 3× across Availability Zones**, one replica is leader.
- **Global Secondary Index (GSI):** alternate partition (+sort) key, its own capacity, up to 20 per table; projections KEYS_ONLY / INCLUDE / ALL. (LSI: same partition key, different sort key.)
- Good partition key = high cardinality, requests spread evenly over keys and time. Bad = hot key (e.g. today's date).
- Denormalise: e.g. Cart + items in one item instead of CART and CART_ITEM tables.
- SQL vs DynamoDB: optimised for storage vs compute; normalised vs denormalised; ad-hoc queries vs known patterns; vertical vs horizontal; OLAP vs OLTP at scale.
- Consistency: eventually consistent reads by default; strongly consistent reads optional; transactions supported.

**Google Firestore** (Lecture 8): serverless NoSQL document DB (Firebase/Google Cloud); hierarchy **collections → documents → fields** (+ subcollections); real-time listeners/sync and offline support for mobile; **strong consistency** with multi-region replication; automatic scaling.

**Azure Cosmos DB** (Lecture 7): Microsoft's **multi-model**, globally distributed PaaS database. APIs: **NoSQL (SQL-like), MongoDB, PostgreSQL, Cassandra, Gremlin (graph), Table**. Hierarchy: **Account → Database → Container → Item** (containers are horizontally partitioned and replicated across regions). Features: turnkey global distribution, single-digit ms latency, schema-agnostic automatic indexing, 5 consistency levels (Strong, Bounded staleness, Session, Consistent prefix, Eventual), elastic scale, SLAs, backup/restore. Max 50 accounts per subscription (soft limit).

**Comparison table (memorise)**
| | MongoDB Atlas | DynamoDB | Firestore | Cosmos DB |
|---|---|---|---|---|
| Model | document | key-value/document | document | multi-model |
| Query | MQL + aggregation | key/GSI queries, PartiQL | simple queries, realtime | SQL-like + API of choice |
| Scaling | sharding (shard key) | partitions (partition key) | automatic | partition key, RU/s |
| Consistency | tunable (read/write concern) | eventual / strong per read | strong | 5 levels |
| Cloud | AWS/Azure/GCP | AWS only | Google | Azure |

**Other systems from the lectures**
- **Distributed key-value stores** (L6): API get(key), put(key,value), delete(key), execute(key, op, params). No joins / cross-partition integrity. Examples BigTable, PNUTS, Dynamo.
- **PNUTS (Yahoo)**: clients → **Routers** (find where data is, using the partition map) → **Tablet Controller** (keeps master copy of the mapping, load balancing) → **Tablets** (horizontal partitions) on **Tablet Servers** (store data, serve reads/writes).
- **Voldemort** (Dynamo-like): get/put/delete, **consistent hashing**, versioning with **vector clocks**, concurrent writes allowed.
- **Redis**: in-memory key-value cache, master-slave replication, persistence to disk.
- **HBase** (BigTable clone on HDFS): namespace → table → column families → column qualifiers → cells with **timestamped versions**; rows sorted by row key and split into **regions** served by region servers; master + ZooKeeper; CRUD = create, put, get, scan.
- **Cassandra** (Facebook): Dynamo-style consistent hashing ring + BigTable column model; peer-to-peer (no master); **snitches** tell it the network topology (SimpleSnitch, RackInferringSnitch from IPs, PropertyFileSnitch from config; dynamic snitching routes by latency); tunable consistency.
- **Neo4j**: nodes (with labels) + relationships (type, start, end) + properties; query language **Cypher**: `CREATE (e:EMPLOYEE {Empid:'1', Lname:'Smith'})`, `MATCH (e:EMPLOYEE)-[:WorksFor]->(d:DEPARTMENT) WHERE d.Dname='Research' RETURN e.Lname`. Enterprise edition: clustering, caching; master-slave replication.

**Hadoop & MapReduce** (Lectures 3, 5, 8)
- Google stack: **GFS** (distributed file system) + **MapReduce** (parallel processing) + **BigTable** (DB). Open source equivalents: **HDFS + Hadoop MapReduce + HBase**.
- MapReduce: **Map** processes each record independently → intermediate (key, value) pairs; **Shuffle/partition** sends all pairs with the same key to the same reducer (`hash(key) % R`); **Reduce** merges values per key. Optional **Combiner** = local mini-reduce on the mapper side to cut network traffic. Input split ~64 MB (128 MB in Hadoop 2). Master schedules tasks close to data, re-runs failed tasks, speculative execution for slow ones.
- Word count trace: "Welcome Everyone / Hello Everyone" → map: (Welcome,1)(Everyone,1)(Hello,1)(Everyone,1) → shuffle: Everyone:[1,1], Hello:[1], Welcome:[1] → reduce: (Everyone,2)(Hello,1)(Welcome,1).
- MongoDB mapReduce (deprecated now in favour of aggregation):
  ```js
  db.orders.mapReduce(function(){ emit(this.cust_id, this.amount); },
                      function(key, values){ return Array.sum(values); },
                      { out: "customer_totals" })
  ```
- **Hadoop 1.0**: HDFS (NameNode = metadata master, DataNodes = blocks, 3× replication) + MapReduce (JobTracker, TaskTrackers). **Hadoop 2.0 adds YARN**: ResourceManager (cluster resources) + per-job ApplicationMaster + NodeManagers running Containers. Ecosystem: HBase, Hive (SQL), Pig.
- Pros: scalable, fault tolerant, cheap commodity hardware, unstructured data. Cons: complex programming, high latency, batch not real-time.

**Likely questions:** Compare DynamoDB, Firestore, Cosmos DB and Atlas. Explain DynamoDB partition key/sort key/GSI. Cosmos DB APIs and resource hierarchy. Trace MapReduce word count for a given sentence. Hadoop 1 vs Hadoop 2 (YARN). PNUTS workflow.

---

## Unit 4 — Querying, indexing, hashing and query optimization

(Query syntax: see lab file sections 2–4.) Theory points:

**Index types:** `_id` (automatic, can't drop), single-field, compound, multikey (array — one index entry per element; in a compound index at most one field can be an array), text (full-text search, `$text`), geospatial (2d/2dsphere), hashed (for hash sharding; can't be unique; no range queries; only one hashed field per index).
**Index properties:** unique, sparse (only docs with the field), TTL (`expireAfterSeconds`, field must be a Date, background job runs every 60 s), partial (`partialFilterExpression`).
**Why indexes are fast:** without an index → **COLLSCAN**, O(n) documents examined; with a B-tree index → **IXSCAN**, O(log n) to find the key, then FETCH only matching docs. log₂(1,000,000) ≈ 20 comparisons instead of 1,000,000 reads.
**Costs:** extra storage/RAM, slower inserts/updates/deletes (index maintenance) — index only what queries need. Indexes should fit in RAM (working set).
**Compound index rules:** order = Equality → Sort → Range (ESR); left-most prefix rule; index direction matters for multi-key sorts (`{a:1,b:-1}` supports sort `{a:1,b:-1}` and `{a:-1,b:1}`).
**Covered query:** all filter + projected fields are in the index and `_id` is excluded → `totalDocsExamined: 0`, stage PROJECTION over IXSCAN, no FETCH.
**Index intersection:** MongoDB may combine two single-field indexes for one query.
**explain()** levels: `queryPlanner` (which plan wins), `executionStats` (how it performed: nReturned, executionTimeMillis, totalKeysExamined, totalDocsExamined), `allPlansExecution` (stats for rejected plans too). Stages: COLLSCAN, IXSCAN, FETCH, SORT (in-memory sort — bad), PROJECTION.
**Lecture 11 worked example** — `zips` (29,353 docs), query `{state:'NY', city:'NEW YORK', pop:{$gt:100000}}` sorted by pop desc, 2 results:
| Index | Plan | Keys examined | Docs examined |
|---|---|---|---|
| none | COLLSCAN + SORT | 0 | 29,353 |
| `{state:1}` | IXSCAN → FETCH → SORT | 1,595 | 1,595 |
| `{state:1, city:1}` | IXSCAN → FETCH → SORT | 40 | 40 |
| `{state:1, city:1, pop:1}` | IXSCAN (backward) → FETCH, **no in-memory sort** | 2 | 2 |
| same + projection `{state,city,pop,_id:0}` | IXSCAN → PROJECTION (**covered**) | 2 | 0 |
Negation (`$ne`, `$not`) can't use index bounds well → scans almost everything. Remove indexes you don't need to reduce memory contention. Right-balanced index access (e.g. on increasing dates) keeps only the recent part of the index "hot" in RAM.
**Performance tools:** log files (slow queries, mtools `mlogfilter`), **database profiler** (`db.setProfilingLevel(0|1|2, slowms)`, results in capped `system.profile`), mongostat, mongotop, Cloud/Ops Manager.

**Hashing and indexing (Silberschatz ch 11)**
- **Ordered index** on a search key; **primary/clustering index** = file sorted on that key; **secondary/non-clustering index** = order differs from file (must be dense).
- **Dense index** = an entry for every search-key value; **sparse index** = entries for some values (only possible on clustering index); sparse uses less space, dense is faster to locate.
- **Multilevel index:** index on the index when it doesn't fit in memory.
- **B+-tree** (order n): balanced, all leaves same depth; each non-root node has ⌈n/2⌉ to n children; leaf holds ⌈(n−1)/2⌉ to n−1 keys; leaves linked for range scans. Search/insert/delete O(log n). Insertion: put key in leaf; if overflow, split leaf, copy the first key of the new right leaf up into the parent (internal splits push the middle key up).
  - Example, n = 4 (leaf max 3 keys), insert 10, 20, 30, 40, 50, 60: [10,20,30] → insert 40 overflows → [10,20] [30,40], root [30] → 50 → [30,40,50] → 60 overflows → [30,40] [50,60], root [30 | 50]. Final: root (30, 50); leaves [10,20] → [30,40] → [50,60].
- **B-tree vs B+-tree:** B-tree stores keys/records in internal nodes too (no duplicate keys, sometimes faster hit), B+-tree stores all records in leaves + linked leaves (better range queries, simpler) — databases use B+-trees.
- **Static hashing:** bucket = h(key) for fixed number of buckets B; e.g. h(k) = k mod B. Problems: **bucket overflow** (skew or too many records) handled by overflow chaining/open addressing; can't grow without rehashing everything.
- **Dynamic (extendible) hashing:** hash value bits; directory of 2^i pointers (global depth i); each bucket has local depth; when a bucket overflows, split it and double the directory only if local depth = global depth. Grows gradually, no full reorganisation.
- **Hash index vs B+-tree:** hash is O(1) for equality, useless for range queries/sorting; B+-tree supports both.
- **Bitmap index:** one bit-vector per distinct value of a low-cardinality attribute (gender, grade); AND/OR of bitmaps answers multi-condition queries fast.

**Query processing and optimization (Silberschatz ch 12 + Lecture 13)**
- Steps: parse & translate → relational algebra → **optimizer** chooses cheapest evaluation plan (using statistics: number of rows, distinct values, index availability) → evaluation engine executes.
- **Access paths:** full/sequential scan (read everything; cheap per row but high I/O) vs index access (search index → pointer → fetch). Choice depends on table size, index availability and **selectivity**: index if the predicate returns few rows (e.g. `id = 10`), full scan if it returns most rows (e.g. 90% of rows, or `gender='M'`).
- **Query plan** = chosen indexes, join order, scan type, sort strategy. MongoDB: candidate plans race, winner cached ("choose and remember"); `explain()` shows it.
- **Optimization (heuristic) rules:** push selections down (filter before join), push projections down (only needed columns), perform most selective operations first, use indexes when selective, avoid sorting if an index gives the order, simplify predicates (`age > 18 AND age > 10` → `age > 18`), choose join order to keep intermediate results small. In MongoDB: put `$match` (and `$project`) early in the pipeline, `$sort` + `$limit` together.
- Cost measures: disk block transfers and seeks dominate.

**Likely questions:** Why does an index reduce a 6-second query to 0.4 s (Assignment 2)? What changes internally? Which index structure? Compare `find({name:"Ali"})` vs `find({name:"Ali"},{name:1,studentID:1})` — the second sends less data (projection) and, with an index on name and `_id:0`, can be a covered query. Interpret an `explain()` output. Design compound index for a query (ESR). Construct a B+-tree for a key sequence. Compare static vs extendible hashing; hash vs B+-tree index. Explain selection/projection pushdown with an example.

---

## Unit 5 — Transactions, ACID/BASE, CAP, concurrency

**Transaction** = a logical unit of work (a sequence of reads/writes) that must be all-or-nothing, e.g. transfer Rs 500: debit A, credit B.

**ACID**
- **Atomicity:** all operations complete or none (rollback on failure; via undo log).
- **Consistency:** moves the DB from one valid state to another (constraints hold).
- **Isolation:** concurrent transactions behave as if executed alone (serializability; locking/MVCC).
- **Durability:** once committed, survives crashes (redo log, journal, replication).

ACID in RDBMS vs NoSQL: RDBMS guarantees ACID for multi-row/multi-table transactions. MongoDB: every single-document write is atomic (embedding gives you atomicity for related data); **multi-document ACID transactions** since 4.0 (replica sets) and 4.2 (sharded clusters), with snapshot isolation — use sparingly (slower). Many NoSQL stores give only single-key atomicity.
**Limitations of ACID in distributed systems:** need distributed commit (2PC) → blocking, extra network round trips, latency, reduced availability during partitions, locks held longer → lower throughput; scale-out suffers.

**BASE**
- **Basically Available:** system answers every request (possibly with stale data), parts stay up when others fail.
- **Soft state:** state may change without new input as replicas converge.
- **Eventual consistency:** if no new updates, all replicas eventually become identical (asynchronous propagation; "inconsistency window").

**ACID vs BASE**
| ACID | BASE |
|---|---|
| strong consistency | eventual consistency |
| pessimistic, locking | optimistic |
| availability can suffer | availability first |
| harder to scale out | built for scale-out |
| banking, inventory | social feeds, likes, carts, analytics |

**Consistency models:** strong (every read sees the latest write), eventual, causal, read-your-writes, monotonic reads, session (Cosmos DB levels: strong, bounded staleness, session, consistent prefix, eventual).

**CAP theorem (Brewer):** a distributed data store can't guarantee all three of **C**onsistency (every read gets the latest write / all replicas agree), **A**vailability (every request to a non-failed node gets a response) and **P**artition tolerance (keeps working when the network splits). Since network partitions *will* happen, the real choice during a partition is **C or A**:
- **CP** — refuse/stall some requests to stay consistent: MongoDB (default: writes only on the primary; during a partition the minority side has no primary → writes unavailable), HBase, BigTable, Redis cluster (mostly).
- **AP** — answer with possibly stale data, reconcile later: Cassandra, DynamoDB (default eventually consistent reads), CouchDB, Riak, Voldemort.
- **CA** — only possible without partitions = single-node RDBMS.
- **MongoDB & CAP:** CP by default; tunable — reading from secondaries (`readPreference: secondary`) trades consistency for availability/latency (eventual); `w:"majority"` + `readConcern:"majority"` gives stronger consistency.
- Example (Lecture 3): bank replica 1 applies "add 1000" then "add 5% interest" (1000→2000→2100); replica 2 applies them in the other order (1000→1050→2050) → inconsistent replicas → need ordering/commit protocol.

**Two-Phase Commit (2PC)** — atomic commit across sites:
- *Phase 1 (voting/prepare):* coordinator logs `<prepare T>`, sends PREPARE to all participants. Each participant either logs `<ready T>`, forces log to disk and votes READY/COMMIT, or logs `<no T>` and votes ABORT.
- *Phase 2 (decision):* if **all** voted ready → coordinator logs `<commit T>` and sends GLOBAL_COMMIT; if any voted no or timed out → `<abort T>` and GLOBAL_ABORT. Participants act and acknowledge.
- Weakness: **blocking** — if the coordinator fails after participants voted READY, they must wait (in-doubt). **3PC** adds a pre-commit phase to avoid blocking (more messages/cost). Strict consistency limits scalability.

**Concurrency problems:** lost update, dirty read (read uncommitted data), non-repeatable read (same row read twice gives different values), phantom read (new rows appear in a repeated range query).
**Isolation levels (SQL):** Read Uncommitted (allows dirty), Read Committed (prevents dirty), Repeatable Read (prevents dirty + non-repeatable), Serializable (prevents all, incl. phantoms). Higher isolation = more locking/less concurrency. Snapshot isolation (MongoDB transactions, Oracle) reads a consistent snapshot.

**Concurrency control techniques**
- **Pessimistic (locking):** shared (S) lock for read, exclusive (X) for write; compatibility: S–S ok, anything with X conflicts. **Two-Phase Locking (2PL):** growing phase (acquire locks, release none) then shrinking phase (release, acquire none) → guarantees serializability; strict 2PL holds X locks until commit. Risk: deadlocks (detect with wait-for graph / timeouts).
- **Multiple-granularity locking with intent locks** (Lecture 13): lock hierarchy global → database → collection → document. Before taking S on a lower level, take **IS** on ancestors; before X, take **IX** on ancestors. IS/IX on the top are compatible with each other, so a write in db1 and a read in db4 run in parallel; a global S (e.g. `db.fsyncLock()` for backup) conflicts with IX and blocks all writers → stable snapshot.
  - MongoDB history: ≤2.0 one global (top) lock (readers–writer: R/R ok, anything with W blocks); 2.2 per-database locks; 3.0+ WiredTiger **document-level concurrency** (optimistic, MVCC).
- **MVCC (multi-version concurrency control):** writers create new versions; readers read a consistent snapshot without blocking writers.
- **Optimistic concurrency control (OCC):** no locks while working; at commit/update time check nothing changed (validation); if changed → retry. Good for low-conflict workloads.
- **Versioning technique (in MongoDB):**
  ```js
  // read doc with version 7, then update only if still version 7
  db.products.updateOne({ _id: 1, version: 7 }, { $set: { price: 950 }, $inc: { version: 1 } })
  // matchedCount 0 → someone else updated first → re-read and retry
  ```
- **Atomic operations:** single-document operators are atomic: `$inc`, `$push`, `findOneAndUpdate` — e.g. stock decrement without race:
  `db.items.updateOne({ _id: 5, qty: { $gte: 1 } }, { $inc: { qty: -1 } })`.
- **Conflict resolution** (eventually consistent stores): last-write-wins (timestamps), vector clocks (Voldemort/Dynamo detect concurrent versions, application merges), CRDTs.

**MongoDB read/write concerns & read preference**
- **Write concern** `{ w, j, wtimeout }`: `w:0` (fire and forget), `w:1` (primary acknowledged — default before 5.0), `w:"majority"` (majority of replica set — default since 5.0; survives failover), `j:true` (written to journal). Higher = safer, slower.
- **Read concern:** `local` (latest on that node, may be rolled back), `available`, `majority` (data acknowledged by majority — won't roll back), `linearizable` (strongest, single doc), `snapshot` (in transactions).
- **Read preference:** `primary` (default, strong), `primaryPreferred`, `secondary`, `secondaryPreferred`, `nearest` (lowest latency). Reading from secondaries may return stale data (replication lag).
- Transactions: `session.startTransaction({ readConcern: {level:"snapshot"}, writeConcern: {w:"majority"} })` … `commitTransaction()` / `abortTransaction()`.

**Likely questions:** Explain ACID with a bank transfer. ACID vs BASE table + when to use each. State CAP and classify MongoDB, Cassandra, DynamoDB, RDBMS. Why can't a distributed DB have all three? Explain 2PC with a diagram and its blocking problem. Explain optimistic concurrency with versioning (write the update). Intent locks IS/IX — why needed? Read/write concern levels and the trade-off.

---

## Unit 6 — Scalability, sharding, replication, load balancing

**Scalability challenges in distributed DBs:** data distribution & rebalancing, hotspots, cross-shard queries/joins, distributed transactions, consistency between replicas, failure detection, network latency.

**Partitioning (sharding)** = split a collection's documents across servers by a **shard key** (horizontal partitioning). Vertical partitioning = split columns.
- **Range sharding:** contiguous key ranges → chunks. Good for range queries (targeted to few shards), but a monotonically increasing key (ObjectId, timestamp, auto-increment) sends all new writes to the last chunk → **hotspot**.
- **Hash sharding:** shard on hash(key) → even spread of writes, no hotspot, but range queries become scatter-gather (all shards). Example h(x) = x mod 3: 1001→2, 1002→0, 1003→1, 1004→2 — consecutive ids land on different shards.
- **Zone sharding:** pin ranges to regions (e.g. Pakistani users on Asia shards).
- **Hotspot problem:** too much traffic to one shard while others idle → bottleneck, slow queries, uneven load. Caused by sequential shard keys or low-cardinality keys. Fix: hashed key, compound key, higher-cardinality key.
- **Shard key selection criteria:** high **cardinality**, low **frequency** (no single value dominates), **non-monotonic**, used in most queries (targeted queries), immutable-ish. Examples: Orders → `{customer_id: "hashed"}` or `{customer_id:1, order_date:1}`; Products → `{category:1, product_id:1}` or hashed `product_id`; IoT → `{device_id:1, timestamp:1}`. Bad: `country` (low cardinality), `created_at` alone (monotonic), `status` (few values).
- **Chunks:** contiguous ranges of shard-key values (default max 128 MB in recent versions; 64 MB earlier). **Splitting** when a chunk grows past the limit; the **balancer** migrates chunks between shards to even out counts. Jumbo chunk = can't split (too many docs with same shard-key value).
- **Sharded cluster components:** **shards** (each a replica set), **config servers** (metadata: chunk → shard map; a replica set), **mongos** routers (query routers).

**Consistent hashing** (Dynamo, Cassandra, Voldemort; Assignment 1 Q3)
- Hash both nodes and keys onto a ring (0 … 2^m − 1). A key belongs to the first node found going clockwise from its position.
- **Adding a node** takes only the keys between it and its predecessor from its successor; **removing** a node gives its keys to its successor. Only ≈ K/N keys move (K keys, N nodes), versus `hash mod N` where changing N remaps almost every key.
- **Virtual nodes:** each physical node gets many positions on the ring → smoother distribution; a more powerful node gets more vnodes.
- Worked example: ring 0–99; nodes A=20, B=50, C=80. Keys 15→A, 35→B, 62→C, 90→A (wraps). Add D=65: only keys in (50, 65] move from C to D → key 62 moves; 15, 35, 90 stay.
- 8 → 16 nodes (Assignment 1): with mod hashing, a key stays only if `h mod 16 = h mod 8`, so about half the keys move **and keys get shuffled between old nodes too**; with consistent hashing (+ vnodes) the new nodes simply take over arcs from their neighbours, data moves only to the new nodes, and old shards keep serving (no downtime) during migration.

**Replication — MongoDB replica sets**
- A replica set = 1 **primary** (accepts all writes) + ≥1 **secondaries** (copies) (+ optional **arbiter**: votes, holds no data). Typically 3 members.
- Primary records writes in the **oplog** (operation log, a special **capped collection**); secondaries continuously copy and replay oplog entries (asynchronous).
- **Heartbeats** every 2 s; if the primary is unreachable (~10 s), an **election** chooses a new primary — needs a **majority** of voting members (so 3 or 5 nodes; odd number). Triggers: primary down, network partition, manual `rs.stepDown()`. Gives **automatic failover** and high availability; zero downtime for maintenance (rolling upgrades).
- Benefits: redundancy, failover, read scaling (read from secondaries), disaster recovery (members in other data centers), delayed member as backup.
- **Strong consistency:** read from primary (e.g. banking). **Eventual/delayed consistency:** read from secondaries (e.g. social media feed).
- **Replication lag:** delay between a write on the primary and its application on a secondary. Impact: stale reads from secondaries; with `w:1` a failover can **roll back** writes not yet replicated. Mitigate with `w:"majority"`, `readConcern:"majority"`, read from primary for critical data, monitor lag (`rs.printSecondaryReplicationInfo()`).
- Master–slave vs replica set: old master-slave had no automatic failover.
- Log-based replication (Lecture 9): transactions written immediately to the transaction log at commit; replication process ships log records to the read-only slave (usually async) → spreads **read** load, but all writes still go to the master.

**Load balancing**
- **mongos** routes each query: if it contains the shard key → **targeted** to one/few shards; otherwise **scatter-gather** to all shards and merges results. Several mongos instances behind the application = no single point of failure.
- The **balancer** evens out chunks; read preference spreads reads to secondaries; hashed keys spread writes.
- Fault tolerance: each shard is a replica set, config servers are a replica set, multiple mongos.

**Distributed database architectures (Lecture 9)**
- Monolithic (mainframe → client-server → early web with one DB server).
- **Shared-everything:** one node, shared memory/CPU/disk.
- **Shared-disk:** many nodes, each own CPU/memory, all share the disks (Oracle RAC). Pros: elastic, no rebalancing, a surviving node can take over. Cons: cache coherency across nodes stresses the network.
- **Shared-nothing:** each node own CPU, memory, disk and subset of data (sharded MySQL, MPP, MongoDB). Pros: scales linearly, no contention. Cons: distributed transactions need 2PC, rebalancing on adding nodes, uneven partitions.
- Non-relational distribution models: **sharding** (MongoDB), **omniscient master** decides placement (HBase/HDFS), **consistent hashing** (Dynamo/Cassandra).
- Case studies: Uber — geographic (location-based) sharding + replication; Netflix — microservices + Cassandra, EVCache, replication & caching.

**Likely questions:** Range vs hash sharding (distribution, hotspots, scalability, query locality). Choose shard keys for Orders and Products and justify. Explain consistent hashing and what happens when a node is added. Explain replica set architecture, oplog, election, arbiter. What is replication lag and how does it affect applications? Role of mongos and config servers. Shared-nothing vs shared-disk. Analyse a case: "e-commerce platform allows temporary inconsistency for speed" → BASE/AP, eventual consistency, replication + sharding, trade-offs.

---

## Unit 6b — Link analysis & graph algorithms

Graph = (V, E); directed/undirected; weighted; representations: adjacency matrix (O(V²) space, O(1) edge check) and adjacency list (O(V+E)). Graph DBs store these natively (index-free adjacency) so traversals are fast.

### AVL tree
Self-balancing BST: for every node, **balance factor = height(left) − height(right) ∈ {−1, 0, +1}**. After insert/delete, fix the first unbalanced ancestor with rotations:
| Case | Where the new node went | Fix |
|---|---|---|
| LL | left subtree of left child | single **right** rotation |
| RR | right subtree of right child | single **left** rotation |
| LR | right subtree of left child | left rotate child, then right rotate node |
| RL | left subtree of right child | right rotate child, then left rotate node |
Search/insert/delete O(log n).
**Worked example:** insert 10, 20, 30, 40, 50, 25.
- 10, 20, 30 → 10 has BF −2 (RR) → left rotate → 20 (10, 30).
- 40 → 20 (10, 30 (–, 40)). 50 → 30 has BF −2 (RR) → left rotate at 30 → 20 (10, 40 (30, 50)).
- 25 → goes 20 → 40 → 30 → left of 30. Node 20: BF = 1 − 3 = −2; its right child 40 is left-heavy → **RL**: right rotate 40, then left rotate 20.
- Final: **30** root; left **20** (10, 25); right **40** (–, 50). Heights balanced.

### Minimum spanning tree (MST) — "SMT" in the syllabus
Spanning tree with minimum total edge weight in a connected undirected graph (V−1 edges).
- **Kruskal:** sort edges by weight; add each edge if it doesn't form a cycle (union-find). O(E log E).
- **Prim:** grow from a start vertex, always add the cheapest edge leaving the tree. O(E log V) with a heap.
- Example (CLRS graph): edges H–G 1, C–I 2, G–F 2, A–B 4, C–F 4, I–G 6 (cycle, skip), C–D 7, H–I 7 (skip), A–H 8, B–C 8 (skip), D–E 9 … → MST = {H–G 1, C–I 2, G–F 2, A–B 4, C–F 4, C–D 7, A–H 8, D–E 9}, **total 37**. (Choosing B–C 8 instead of A–H 8 is also a valid MST of weight 37.)

### Single-source shortest path — Dijkstra (non-negative weights)
Initialise d[source]=0, others ∞; repeatedly pick the unvisited vertex with the smallest d, then **relax** its outgoing edges: if d[u] + w(u,v) < d[v] then d[v] = d[u] + w(u,v), prev[v] = u. O((V+E) log V).
**Example** (directed): A→B 4, A→C 2, B→C 5, B→D 10, C→E 3, E→D 4, D→F 11. Source A.
| Step | Pick | A | B | C | D | E | F |
|---|---|---|---|---|---|---|---|
| 0 | – | 0 | ∞ | ∞ | ∞ | ∞ | ∞ |
| 1 | A (0) | 0 | 4 | 2 | ∞ | ∞ | ∞ |
| 2 | C (2) | 0 | 4 | 2 | ∞ | 5 | ∞ |
| 3 | B (4) | 0 | 4 | 2 | 14 | 5 | ∞ |
| 4 | E (5) | 0 | 4 | 2 | **9** | 5 | ∞ |
| 5 | D (9) | 0 | 4 | 2 | 9 | 5 | 20 |
| 6 | F (20) | final | | | | | |
Shortest paths: B 4 (A→B), C 2 (A→C), E 5 (A→C→E), D 9 (A→C→E→D), F 20 (A→C→E→D→F).
Why Dijkstra fails with negative edges: a vertex is finalised when picked; a later negative edge could have made it cheaper.

### Bellman–Ford (handles negative weights, detects negative cycles)
Relax **every edge V−1 times**; then one more pass — if any edge still relaxes, there's a **negative cycle**. O(V·E).
**Example:** vertices S, A, B, C, D; edges in this order: S→A 4, S→B 5, A→C −3, B→A −2, C→D 4, B→D 6. Source S.
- Init: S 0, others ∞.
- Pass 1: S→A: A=4; S→B: B=5; A→C: C=1; B→A: A=min(4, 5−2)=3; C→D: D=5; B→D: 11 > 5 no. → S0 A3 B5 C1 D5
- Pass 2: A→C: C=3−3=0; C→D: D=4. → S0 A3 B5 C0 D4
- Pass 3: no change → stop early. Pass 5 check: no edge relaxes → **no negative cycle**.
- Paths: A via S→B→A (3), C via S→B→A→C (0), D via …→C→D (4).

### Floyd–Warshall (all-pairs shortest paths)
`D[i][j] = min(D[i][j], D[i][k] + D[k][j])` for k = 1..n (each k allows paths through vertex k). O(n³). Works with negative edges (no negative cycles; negative value on the diagonal = negative cycle).
**Example:** 1→2 3, 1→4 7, 2→1 8, 2→3 2, 3→1 5, 3→4 1, 4→1 2.
```
D0              D1 (via 1)      D2 (via 2)      D3 (via 3)      D4 (via 4) = answer
 0  3  ∞  7      0  3  ∞  7      0  3  5  7      0  3  5  6      0  3  5  6
 8  0  2  ∞      8  0  2 15      8  0  2 15      7  0  2  3      5  0  2  3
 5  ∞  0  1      5  8  0  1      5  8  0  1      5  8  0  1      3  6  0  1
 2  ∞  ∞  0      2  5  ∞  0      2  5  7  0      2  5  7  0      2  5  7  0
```
e.g. D4[2][1] = 5 via 2→3→4→1 (2+1+2).

| | Dijkstra | Bellman–Ford | Floyd–Warshall |
|---|---|---|---|
| Problem | single source | single source | all pairs |
| Negative edges | no | yes | yes |
| Negative cycle detection | no | yes | yes (diagonal < 0) |
| Time | O((V+E) log V) | O(V·E) | O(V³) |
| Method | greedy | relax all edges V−1 times | dynamic programming |

### Information diffusion (link analysis in social networks)
How information/influence spreads through a network (viral marketing, rumours, epidemics). Two classic models:
- **Independent Cascade (IC):** when node u becomes active it gets **one** chance to activate each inactive neighbour v with probability p(u,v); process stops when no new activations.
- **Linear Threshold (LT):** each node v has a threshold θv; v activates when the total weight of its active neighbours ≥ θv.
- **Influence maximisation:** choose k seed nodes to maximise expected spread (greedy approximation). Centrality measures: degree, closeness, betweenness, **PageRank** (a page is important if important pages link to it: PR(p) = (1−d)/N + d·Σ PR(q)/out(q), d≈0.85).
Graph DBs (Neo4j) are used for these because traversals (friends-of-friends, shortest path) are native.

**Likely questions:** Build an AVL tree from a sequence showing rotations. Find MST using Kruskal/Prim. Run Dijkstra from a source (show table). Run Bellman–Ford and detect negative cycle. Fill Floyd–Warshall matrices. Compare the three algorithms. Explain IC vs LT diffusion models.

---

## 9. Practice paper (3 hours style) — with model answers

### Section A — short questions (2 marks each)
1. Why is `_id` important and what does an ObjectId contain? → Unique, immutable primary key, auto-indexed; ObjectId = 12 bytes: 4-byte timestamp, 5-byte random/machine-process value, 3-byte counter (older docs: 3-byte machine + 2-byte process) → roughly time-ordered.
2. Difference between embedding and referencing? → Embedding stores related data inside one document (one read, atomic, duplication); referencing stores the other document's `_id` (no duplication, needs extra query/`$lookup`).
3. Define replication lag and one consequence. → Delay before a secondary applies a primary's write; reads from secondaries can be stale / un-replicated writes can roll back on failover.
4. What is a covered query? → All query and projected fields are in one index and `_id` excluded; served from the index only (`totalDocsExamined: 0`).
5. Why are hashed shard keys bad for range queries? → Hashing destroys key order, so a range maps to all shards (scatter-gather).
6. What is an arbiter? → Replica-set member that votes in elections but stores no data (breaks ties cheaply).
7. TTL index? → Index with `expireAfterSeconds` on a Date field; background task (every 60 s) deletes expired documents.
8. BASE stands for? → Basically Available, Soft state, Eventual consistency.
9. Which CAP choice does Cassandra make and why? → AP: always accepts reads/writes on any replica, reconciles later — availability over immediate consistency.
10. Role of the combiner in MapReduce? → Local reduce on mapper output to cut data sent over the network; must have same input/output types.
11. What does `IXSCAN` vs `COLLSCAN` mean in explain? → Index scan (uses an index) vs full collection scan (no usable index).
12. Dense vs sparse index (Silberschatz)? → Dense: an entry for every search-key value; sparse: only some (needs file sorted on the key).

### Section B — long questions

**Q1 (CLO-1, 10). Case study — "MediCare" hospital network** stores patients, doctors, appointments, prescriptions, lab reports (PDF/images) and real-time vitals from wearables (every 5 s). It runs on one Oracle server that is slowing down.
(a) Explain three limitations of the current centralised RDBMS. (b) Design a MongoDB schema for patients, doctors, appointments and vitals — justify embed/reference. (c) Which data stays relational/structured and which is semi-structured or object storage?

*Model answer:*
(a) Vertical-scaling ceiling and cost; single point of failure (no availability during failure/maintenance); rigid schema can't accommodate new device/report formats; high-frequency vitals inserts cause lock contention and huge tables; joins across large tables are slow.
(b)
```js
patients:  { _id: "P1001", name, dob, gender, contact: { phone, city },
             allergies: ["penicillin"],                    // small, bounded → embed
             recent_visits: [ { date, doctor_id, diagnosis } ] }   // subset pattern: last 10 only
doctors:   { _id: "D20", name, specialty, schedule: [ { day, start, end } ] }
appointments: { _id, patient_id: "P1001", doctor_id: "D20", datetime, status }  // reference both: many-to-many
prescriptions: { _id, patient_id, doctor_id, date, items: [ { drug, dose, days } ] } // embed items
vitals (bucket pattern): { patient_id: "P1001", hour: ISODate("2026-12-21T10:00Z"),
             readings: [ { t: ISODate(...), hr: 78, bp: "120/80" } ], count: 720, sum_hr: 56160 }
lab_reports: { _id, patient_id, test, date, file_url: "s3://…/report.pdf" }  // file in object storage
```
Embed bounded, always-read-together data (allergies, prescription items); reference shared or unbounded data (doctor, appointments, vitals); bucket the vitals per patient per hour to cut document count and index size; subset pattern keeps patient documents small. Indexes: `{patient_id:1, hour:-1}` on vitals, TTL on raw vitals after 30 days, `{doctor_id:1, datetime:1}` on appointments.
(c) Billing/payments and insurance claims can stay relational (ACID, strict integrity); patient profiles, prescriptions and reports metadata as JSON documents; vitals as time-series buckets; PDFs/images in object storage (S3/Blob) with only URLs in MongoDB.

**Q2 (CLO-3, 10).** An e-commerce platform expects millions of orders on sale day. Propose shard keys for `orders` and `products`, compare range vs hash sharding, and explain what happens when nodes go from 8 to 16.
*Model answer:* Orders: `{ customer_id: "hashed" }` (high cardinality, spreads writes, a customer's order-history query is targeted) or compound `{ customer_id: 1, order_date: 1 }` (keeps a customer's orders together and sorted). Avoid `order_date`/ObjectId alone (monotonic → hotspot on last shard). Products: `{ category: 1, product_id: 1 }` (category browsing is targeted, product_id gives cardinality) or hashed `product_id` if access is uniform.
Comparison: *distribution* — range can be skewed, hash even; *hotspots* — range has them with monotonic keys, hash avoids; *scalability* — hash spreads writes across all shards; *query locality* — range queries are targeted with range sharding, scatter-gather with hash; equality queries targeted with both.
Scaling 8→16: add new shards; the balancer migrates chunks to them in the background while existing shards stay online (mongos routes using updated config metadata). With consistent hashing, new nodes take over arcs of the ring from their neighbours → only data destined for new nodes moves (≈ half when doubling, none shuffled between old nodes); with mod-N hashing almost every key's location changes. Virtual nodes keep the load even.

**Q3 (CLO-3, 8).** A banking app reads balances from secondaries to reduce load. Customers sometimes see an old balance just after a transfer. Explain why and fix it, referring to CAP, read/write concern and replication.
*Model answer:* Replication is asynchronous; secondaries apply the oplog after a delay (replication lag), so reads from secondaries are eventually consistent → stale balances. Banking needs strong consistency (C over A): read balances with `readPreference: "primary"` (or `readConcern: "majority"` + causal consistency session), write with `w: "majority", j: true` so acknowledged transfers survive failover; do the debit + credit in a multi-document transaction (or one document) so they're atomic. Secondaries can still serve non-critical reads (statements history, analytics).

**Q4 (CLO-2, 8).** `db.zips.find({state:"NY", city:"NEW YORK", pop:{$gt:100000}}).sort({pop:-1})` scans 29,353 documents and returns 2. Propose the best index, show how explain changes, and make it a covered query.
*Model answer:* Create `db.zips.createIndex({state:1, city:1, pop:1})` — equality fields first, then the sort/range field. Explain goes from `COLLSCAN + SORT, totalDocsExamined 29353` to `IXSCAN (backward) → FETCH`, keys 2, docs 2, no in-memory SORT (index provides order). Add projection `{state:1, city:1, pop:1, _id:0}` → `IXSCAN → PROJECTION`, `totalDocsExamined: 0` (covered).

**Q5 (CLO-3, 10) — graphs.** (a) Insert 50, 40, 30, 60, 70, 55 into an AVL tree. (b) Dijkstra from A on: A–B 1, A–C 4, B–C 2, B–D 6, C–D 3 (undirected). (c) Why can't Dijkstra handle negative edges, and which algorithm can?
*Model answer:*
(a) 50, 40, 30 → LL at 50 → right rotate → 40 (30, 50). Insert 60 → 40 (30, 50 (–, 60)). Insert 70 → RR at 50 → left rotate → 40 (30, 60 (50, 70)). Insert 55 → path 40 → 60 → 50 → right of 50. Node 40: BF = 1 − 3 = −2; right child 60 is left-heavy (BF +1) → **RL** at 40: right rotate 60, then left rotate 40 → root **50**, left **40** (30, –), right **60** (55, 70).
(b) d: A0; pick A → B1, C4; pick B → C min(4, 1+2)=3, D 1+6=7; pick C(3) → D min(7, 3+3)=6; pick D. Result: B 1 (A–B), C 3 (A–B–C), D 6 (A–B–C–D).
(c) It finalises the smallest-distance vertex greedily; a negative edge found later could reduce an already finalised distance. Bellman–Ford (single source) or Floyd–Warshall (all pairs) handle negative edges and detect negative cycles.

**Q6 (CLO-1, 6).** Trace MapReduce word count on: "the cat sat / the cat ran". Show map, shuffle and reduce outputs. When is a combiner useful?
*Model answer:* Map 1: (the,1)(cat,1)(sat,1); Map 2: (the,1)(cat,1)(ran,1). Shuffle: cat [1,1], ran [1], sat [1], the [1,1]. Reduce: (cat,2)(ran,1)(sat,1)(the,2). A combiner pre-sums on each mapper (e.g. if one mapper saw "the" 1000 times it sends (the,1000) once), reducing network traffic; valid because sum is associative and commutative.

**Q7 (CLO-3, 6).** Explain 2PC between coordinator C and participants P1, P2, P3 when P2 votes ABORT. What is the blocking problem?
*Model answer:* C logs `<prepare T>` and sends PREPARE. P1, P3 log `<ready T>` and reply READY; P2 logs `<no T>` and replies ABORT. Since not all are ready, C logs `<abort T>` and sends GLOBAL_ABORT; all roll back and acknowledge. Blocking: if C crashes after participants voted READY but before sending the decision, they can neither commit nor abort on their own (in-doubt) and hold locks until C recovers; 3PC adds a pre-commit phase to avoid this.

**Q8 (CLO-2, 6).** Construct a B+-tree (n = 4, max 3 keys per leaf) by inserting 5, 15, 25, 35, 45, 20.
*Model answer:* [5,15,25] → 35 overflows → split [5,15] [25,35], root [25] → 45 → [25,35,45] → 20 → [5,15,20]. Final: root (25); leaves [5,15,20] → [25,35,45].

### Section C — quick self-test (answers below)
1. Which MongoDB index type can't be unique and is used for hash-based sharding? 2. Default write concern in MongoDB 5.0+? 3. Hierarchy of Cosmos DB resources? 4. Name DynamoDB's two key types. 5. Which lock does a writer place on the database level before writing a document? 6. In Floyd–Warshall what does a negative diagonal mean? 7. Which Hadoop 2 component manages cluster resources? 8. Which sharding strategy suffers hotspots with ObjectId keys? 9. What is the max BSON document size? 10. Which pattern stores the 10 latest reviews in the product document?

Answers: 1 hashed; 2 `w: "majority"`; 3 Account → Database → Container → Item; 4 partition key, sort key; 5 IX (intent exclusive); 6 negative cycle; 7 YARN ResourceManager; 8 range; 9 16 MB; 10 subset pattern.

---

## 10. Exam technique
- Case-study questions: **analyse → design → justify → trade-off.** Always end with a trade-off sentence ("this improves X at the cost of Y").
- Comparisons: draw a table (4–6 rows).
- Algorithms: show every step/iteration table — partial marks are on the steps.
- Write at least one code line (query, index, document) where it fits; it shows application (CLO "Applying").
- Use the course vocabulary: shard key, chunk, balancer, mongos, config server, oplog, election, replica set, write/read concern, IXSCAN/COLLSCAN, ESR, covered query, bucket/subset pattern, BASE, CAP.

Sources: CSC316 syllabus v3.1; Lectures 1–13 (Dr. Samra Siddiqui); Assignments 1–2; lab manuals; Silberschatz *Database System Concepts* 7e ch 11–12, 17–19 (standard material for units 4–5); worked graph examples computed and checked by script.
