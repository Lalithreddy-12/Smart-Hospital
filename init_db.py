import sqlite3
import os

DB = 'data/hospital.db'
os.makedirs('data', exist_ok=True)
if os.path.exists(DB):
    print('Removing old DB...')
    os.remove(DB)

conn = sqlite3.connect(DB)
c = conn.cursor()

c.execute('''CREATE TABLE hospitals (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    city TEXT,
    address TEXT
)''')

c.execute('''CREATE TABLE beds (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    hospital_id INTEGER,
    ward TEXT,
    bed_number TEXT,
    is_occupied INTEGER DEFAULT 0,
    FOREIGN KEY(hospital_id) REFERENCES hospitals(id)
)''')

c.execute('''CREATE TABLE tokens (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    hospital_id INTEGER,
    patient_name TEXT,
    priority TEXT,
    status TEXT DEFAULT 'waiting',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(hospital_id) REFERENCES hospitals(id)
)''')

# Sample data
hospitals = [
    ('City General Hospital','Metroville','123 Main St'),
    ('St Marys Hospital','Metroville','55 Church Rd'),
    ('Northside Clinic','Northville','9 North Ave')
]
c.executemany('INSERT INTO hospitals (name,city,address) VALUES (?,?,?)', hospitals)

beds = [
    (1,'ICU','ICU-1',1),
    (1,'General','G-101',0),
    (1,'General','G-102',0),
    (2,'ICU','ICU-1',0),
    (2,'General','G-201',1),
    (3,'General','G-301',0)
]
c.executemany('INSERT INTO beds (hospital_id,ward,bed_number,is_occupied) VALUES (?,?,?,?)', beds)

conn.commit()
conn.close()
print('Database initialized at', DB)
