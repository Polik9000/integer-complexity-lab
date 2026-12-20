PRAGMA user_version=1;
CREATE TABLE metadata(key TEXT PRIMARY KEY,value TEXT NOT NULL) WITHOUT ROWID;
CREATE TABLE sources(id TEXT PRIMARY KEY,reference TEXT NOT NULL,sha256 TEXT) WITHOUT ROWID;
CREATE TABLE symbolic_families(
 id TEXT PRIMARY KEY, statement TEXT NOT NULL, status TEXT NOT NULL,
 source TEXT NOT NULL REFERENCES sources
) WITHOUT ROWID;
CREATE TABLE evidence(
 id TEXT PRIMARY KEY, source TEXT NOT NULL REFERENCES sources, locator TEXT NOT NULL,
 status TEXT NOT NULL, check_status TEXT NOT NULL, checked_on TEXT NOT NULL
) WITHOUT ROWID;
CREATE TABLE numbers(
 n TEXT PRIMARY KEY CHECK(typeof(n)='text' AND n GLOB '[1-9]*' AND n NOT GLOB '*[^0-9]*'),
 c_exact INTEGER, upper_bound INTEGER NOT NULL, lower_bound INTEGER NOT NULL,
 evidence_id TEXT NOT NULL REFERENCES evidence,
 root_scope TEXT NOT NULL CHECK(root_scope IN ('ALL','PARTIAL','LEAF','UNKNOWN')),
 CHECK(typeof(upper_bound)='integer' AND typeof(lower_bound)='integer'
       AND upper_bound>=lower_bound AND lower_bound>0),
 CHECK((c_exact IS NULL AND root_scope='UNKNOWN' AND lower_bound<upper_bound)
       OR (c_exact IS NOT NULL AND c_exact=lower_bound AND lower_bound=upper_bound)),
 CHECK((n='1')=(root_scope='LEAF'))
) WITHOUT ROWID;
CREATE TABLE root_splits(
 n TEXT REFERENCES numbers, op TEXT CHECK(op IN ('*','+')), a TEXT, b TEXT,
 ca INTEGER NOT NULL CHECK(ca>0), cb INTEGER NOT NULL CHECK(cb>0),
 PRIMARY KEY(n,op,a,b),
 CHECK(length(a)<length(b) OR (length(a)=length(b) AND a<=b)),
 CHECK(op='+' OR a<>'1')
) WITHOUT ROWID;
CREATE TABLE expressions(
 n TEXT PRIMARY KEY REFERENCES numbers, cost INTEGER NOT NULL,
 kind TEXT NOT NULL CHECK(kind IN ('leaf','dag','upper')),
 op TEXT,a TEXT,b TEXT,literal TEXT,
 FOREIGN KEY(n,op,a,b) REFERENCES root_splits(n,op,a,b),
 CHECK((kind='dag' AND literal IS NULL AND op IS NOT NULL AND a IS NOT NULL AND b IS NOT NULL)
   OR (kind IN ('leaf','upper') AND literal IS NOT NULL AND op IS NULL AND a IS NULL AND b IS NULL))
) WITHOUT ROWID;
CREATE TABLE features(
 n TEXT PRIMARY KEY REFERENCES numbers, factorization TEXT, factor_status TEXT NOT NULL,
 primality TEXT NOT NULL, omega_distinct INTEGER, omega_total INTEGER, p_min TEXT, p_max TEXT,
 v2 INTEGER, v3 INTEGER, v5 INTEGER, v7 INTEGER, len2 INTEGER, sum2 INTEGER,
 len3 INTEGER, sum3 INTEGER, defect REAL,
 category TEXT, root_add_possible INTEGER, root_mul_possible INTEGER,
 add_count INTEGER, mul_count INTEGER, plus_one INTEGER, plus_one_required INTEGER
) WITHOUT ROWID;
CREATE TABLE neighbours(
 n TEXT PRIMARY KEY REFERENCES numbers, c_prev INTEGER, c_next INTEGER,
 c_twice INTEGER, c_triple INTEGER, c_square INTEGER
) WITHOUT ROWID;
CREATE VIEW cross_relations AS
 SELECT t.*,c_triple-(c_exact+3) AS triple_gap FROM neighbours t JOIN numbers USING(n);
CREATE VIEW atlas AS
 SELECT c_exact,upper_bound,lower_bound,root_scope,evidence_id,status,check_status,
        f.*,c_prev,c_next,c_twice,c_triple,c_square,c_triple-(c_exact+3) AS triple_gap
 FROM numbers JOIN evidence ON evidence_id=evidence.id
 JOIN features f USING(n) JOIN neighbours USING(n);
