"""Checks for the queries in advanced-database/EXAM-GUIDE.md (run: python3 -I exam_guide_checks.py).
Uses mongomock (pip install mongomock). Prints PASS/FAIL per check."""
import datetime as dt
import mongomock

db = mongomock.MongoClient().exam
ok = 0
def check(name, got, want):
    global ok
    if got == want:
        ok += 1; print("PASS", name)
    else:
        print("FAIL", name, "\n  got ", got, "\n  want", want)

# ---- Trips (Spring 2026 final Q3) ----
D = dt.datetime
db.trips.insert_many([
 {"trip_id":"T1","driver_id":"D209","city":"Lahore","distance_km":12.5,"fare":420,"status":"completed"},
 {"trip_id":"T2","driver_id":"D209","city":"Lahore","distance_km":7.5,"fare":300,"status":"completed"},
 {"trip_id":"T3","driver_id":"D310","city":"Lahore","distance_km":5.0,"fare":200,"status":"completed"},
 {"trip_id":"T4","driver_id":"D310","city":"Lahore","distance_km":9.0,"fare":999,"status":"cancelled"},
 {"trip_id":"T5","driver_id":"D411","city":"Karachi","distance_km":20.0,"fare":800,"status":"completed"},
])
q3a = list(db.trips.aggregate([
  {"$match": {"status": "completed"}},
  {"$group": {"_id": "$city", "total_trips": {"$sum": 1},
              "avg_fare": {"$avg": "$fare"}, "avg_distance": {"$avg": "$distance_km"}}},
  {"$sort": {"total_trips": -1}},
]))
check("Q3a per-city report", q3a, [
  {"_id":"Lahore","total_trips":3,"avg_fare":(420+300+200)/3,"avg_distance":(12.5+7.5+5.0)/3},
  {"_id":"Karachi","total_trips":1,"avg_fare":800.0,"avg_distance":20.0}])
q3b = list(db.trips.aggregate([
  {"$match": {"city": "Lahore", "status": "completed"}},
  {"$project": {"_id": 0, "driver_id": 1, "fare": 1}},
  {"$group": {"_id": "$driver_id", "total_trips": {"$sum": 1}, "avg_fare": {"$avg": "$fare"}}},
  {"$sort": {"total_trips": -1}},
]))
check("Q3b per-driver Lahore", q3b, [
  {"_id":"D209","total_trips":2,"avg_fare":360.0},
  {"_id":"D310","total_trips":1,"avg_fare":200.0}])

# ---- Orders (Spring 2026 final Q4) ----
db.orders.insert_many([
 {"order_id":"1","user_location":"Lahore","payment_status":"paid","order_date":D(2026,1,10),"total_amount":245.75,"delivery_priority":"high"},
 {"order_id":"2","user_location":"Lahore","payment_status":"paid","order_date":D(2026,1,12),"total_amount":150.0,"delivery_priority":"low"},
 {"order_id":"3","user_location":"Karachi","payment_status":"paid","order_date":D(2026,1,11),"total_amount":500.0,"delivery_priority":"high"},
 {"order_id":"4","user_location":"Lahore","payment_status":"pending","order_date":D(2026,1,13),"total_amount":90.0,"delivery_priority":"high"},
 {"order_id":"5","user_location":"Lahore","payment_status":"paid","order_date":D(2026,1,9),"total_amount":210.0,"delivery_priority":"high"},
])
r = [d["order_id"] for d in db.orders.find({"payment_status":"paid","user_location":"Lahore"}).sort("order_date",-1)]
check("Q4 paid Lahore newest first", r, ["2","1","5"])
r = [d["order_id"] for d in db.orders.find({"payment_status":"paid","delivery_priority":"high","total_amount":{"$gt":200}}).sort("order_date",1)]
check("Q4d ESR report query", r, ["5","1","3"])

# ---- Videos (Spring 2026 final Q2) ----
db.creators.insert_many([
 {"_id":101,"creator_name":"Ali Vlogs","country":"Pakistan","subscribers":500000},
 {"_id":102,"creator_name":"Tech Sara","country":"UAE","subscribers":90000}])
db.videos.insert_many([
 {"_id":5001,"title":"Lahore food tour","category":"Food","views":2500000,"creator_id":101,"creator_country":"Pakistan"},
 {"_id":5002,"title":"Short clip","category":"Food","views":40000,"creator_id":101,"creator_country":"Pakistan"},
 {"_id":5003,"title":"Phone review","category":"Tech","views":3000000,"creator_id":102,"creator_country":"UAE"}])
r = [d["_id"] for d in db.videos.find({"creator_country":"Pakistan","views":{"$gt":1000000}})]
check("Q2c extended reference query", r, [5001])
r = [d["_id"] for d in db.videos.aggregate([
  {"$match": {"views": {"$gt": 1000000}}},
  {"$lookup": {"from": "creators", "localField": "creator_id", "foreignField": "_id", "as": "creator"}},
  {"$unwind": "$creator"},
  {"$match": {"creator.country": "Pakistan"}},
  {"$project": {"title": 1, "views": 1, "creator.creator_name": 1}}])]
check("Q2c $lookup query", r, [5001])
ids = [c["_id"] for c in db.creators.find({"country":"Pakistan"},{"_id":1})]
r = [d["_id"] for d in db.videos.find({"creator_id":{"$in":ids},"views":{"$gt":1000000}})]
check("Q2c two-step query", r, [5001])

# ---- Reviews (Spring 2026 mid Q1a) ----
db.reviews.insert_many([
 {"review_id":1,"customer":"Ali","product_name":"T-Shirt","category":"Clothing","rating":5,"comment":"Excellent quality"},
 {"review_id":2,"customer":"Sara","product_name":"Jeans","category":"Clothing","rating":4,"comment":"Very comfortable"},
 {"review_id":3,"customer":"Usman","product_name":"Sneakers","category":"Footwear","rating":3,"comment":"Average quality"},
 {"review_id":4,"customer":"Ayesha","product_name":"Wrist Watch","category":"Accessories","rating":5,"comment":"Very stylish"},
 {"review_id":5,"customer":"Ali","product_name":"Backpack","category":"Travel Gear","rating":2,"comment":"Not durable"}])
r = list(db.reviews.aggregate([{"$match":{"category":"Clothing"}},
     {"$project":{"_id":0,"customer":1,"product_name":1,"rating":1}}]))
check("Mid Q1a(i) clothing", r, [{"customer":"Ali","product_name":"T-Shirt","rating":5},
                                {"customer":"Sara","product_name":"Jeans","rating":4}])
r = [d["product_name"] for d in db.reviews.find({"rating":5}).sort("product_name",1)]
check("Mid Q1a(ii) rating 5 sorted", r, ["T-Shirt","Wrist Watch"])

# ---- Practice: bucket average ----
bucket = {"driver_id":"D209","count":3,"sum_speed":120,"locations":[{"speed":30},{"speed":40},{"speed":50}]}
check("Bucket avg = sum/count", bucket["sum_speed"]/bucket["count"], sum(l["speed"] for l in bucket["locations"])/3)

# ---- Practice P3: unwind items, revenue per category ----
db.sales.insert_many([
 {"_id":1,"status":"paid","items":[{"category":"electronics","price":120.0,"quantity":1},{"category":"accessories","price":125.75,"quantity":1}]},
 {"_id":2,"status":"paid","items":[{"category":"electronics","price":50.0,"quantity":2}]},
 {"_id":3,"status":"pending","items":[{"category":"electronics","price":999.0,"quantity":1}]}])
r = list(db.sales.aggregate([{"$match":{"status":"paid"}},{"$unwind":"$items"},
  {"$group":{"_id":"$items.category","revenue":{"$sum":{"$multiply":["$items.price","$items.quantity"]}}}},
  {"$sort":{"revenue":-1}}]))
check("Practice unwind revenue", r, [{"_id":"electronics","revenue":220.0},{"_id":"accessories","revenue":125.75}])

# ---- Hash partitioning example x mod 3 ----
check("Hash mod 3", [x % 3 for x in (1001,1002,1003,1004)], [2,0,1,2])

# ---- Lock compatibility (multiple granularity) ----
C = {("IS","IS"):1,("IS","IX"):1,("IS","S"):1,("IS","X"):0,
     ("IX","IX"):1,("IX","S"):0,("IX","X"):0,("S","S"):1,("S","X"):0,("X","X"):0}
comp = lambda a,b: C.get((a,b), C.get((b,a)))
check("IX held, IS requested -> granted", comp("IX","IS"), 1)
check("IX+IS held, X requested -> waits", comp("IX","X") or comp("IS","X"), 0)
check("fsyncLock S held, insert needs IX -> blocked", comp("S","IX"), 0)
check("fsyncLock S held, read needs IS -> allowed", comp("S","IS"), 1)


# ---- Graded practice: traps ----
db.o2.insert_many([
 {"_id":1,"total_amount":300,"items":[{"category":"electronics"},{"category":"electronics"}]},
 {"_id":2,"total_amount":100,"items":[{"category":"electronics"},{"category":"books"}]},
 {"_id":3,"total_amount":50,"items":[{"category":"books"}]}])
wrong = list(db.o2.aggregate([{"$unwind":"$items"},{"$match":{"items.category":"electronics"}},
                              {"$group":{"_id":None,"rev":{"$sum":"$total_amount"}}}]))[0]["rev"]
right = list(db.o2.aggregate([{"$match":{"items.category":"electronics"}},
                              {"$group":{"_id":None,"rev":{"$sum":"$total_amount"}}}]))[0]["rev"]
check("Trap: $unwind double-counts order totals", (wrong, right), (700, 400))

db.p2.insert_many([{"_id":1,"phone":None},{"_id":2},{"_id":3,"phone":"0300"}])
check("Trap: {phone:null} matches null AND missing", sorted(d["_id"] for d in db.p2.find({"phone":None})), [1,2])
check("Only missing: $exists false", [d["_id"] for d in db.p2.find({"phone":{"$exists":False}})], [2])

db.prod.insert_one({"_id":"P1","recent_reviews":[{"n":i} for i in range(10)]})
db.prod.update_one({"_id":"P1"},{"$push":{"recent_reviews":{"$each":[{"n":10}],"$slice":-10}}})
r = db.prod.find_one({"_id":"P1"})["recent_reviews"]
check("Subset: $push $each $slice keeps last 10", (len(r), r[0]["n"], r[-1]["n"]), (10, 1, 10))

db.t3.insert_many([{"driver":"A","rating":5},{"driver":"A","rating":4},{"driver":"B","rating":5},
                   {"driver":"C","rating":3},{"driver":"C","rating":4},{"driver":"C","rating":5}])
r = list(db.t3.aggregate([{"$group":{"_id":"$driver","trips":{"$sum":1},"avg_rating":{"$avg":"$rating"}}},
   {"$match":{"trips":{"$gte":2}}},{"$sort":{"avg_rating":-1}},{"$limit":3}]))
check("Medium: drivers with >=2 trips by avg rating", [(d["_id"],d["avg_rating"]) for d in r], [("A",4.5),("C",4.0)])

n_dup = db.t3.count_documents({"rating":{"$gt":3}, "rating":{"$lt":5}})   # like JS: 2nd key wins
n_ok  = db.t3.count_documents({"rating":{"$gt":3, "$lt":5}})
check("Trap: duplicate key keeps only the last condition", (n_dup, n_ok), (3, 2))

# average of averages trap (combiner)
a=[10,20]; b=[30]
check("Trap: avg of mapper avgs != true avg", ((sum(a)/2+sum(b)/1)/2, sum(a+b)/3), (22.5, 20.0))

print(f"{ok} checks passed")
