import sqlite3, os

class DataManager:
    def __init__(self, db_path="students_data/students.db"):
        self.db_path = db_path
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        self._init_db()

    def _conn(self):
        return sqlite3.connect(self.db_path)

    def _init_db(self):
        with self._conn() as c:
            cur = c.cursor()
            cur.execute("""
              CREATE TABLE IF NOT EXISTS users(
                  reg_no TEXT PRIMARY KEY,
                  password TEXT NOT NULL,
                  role TEXT NOT NULL
              )""")
            cur.execute("""
              CREATE TABLE IF NOT EXISTS students(
                  reg_no TEXT PRIMARY KEY,
                  name TEXT,
                  dept TEXT,
                  room_no TEXT,
                  father_name TEXT,
                  father_phone TEXT
              )""")
            # seed default accounts
            cur.execute("INSERT OR IGNORE INTO users(reg_no,password,role) VALUES(?,?,?)",
                        ("99220041142", "student@123", "student"))
            cur.execute("INSERT OR IGNORE INTO users(reg_no,password,role) VALUES(?,?,?)",
                        ("PSBCSE", "faculty@123", "faculty"))
            cur.execute("INSERT OR IGNORE INTO students(reg_no,name,dept,room_no,father_name,father_phone) VALUES(?,?,?,?,?,?)",
                        ("99220041142","Demo Student","CSE","A-101","Mr. Kumar","9876543210"))
            c.commit()

    def verify_user(self, reg_no, password):
        with self._conn() as c:
            cur = c.cursor()
            cur.execute("SELECT role FROM users WHERE reg_no=? AND password=?", (reg_no, password))
            r = cur.fetchone()
            return r[0] if r else None

    def update_user_password(self, reg_no, old_password, new_password):
        with self._conn() as c:
            cur = c.cursor()
            cur.execute("SELECT password FROM users WHERE reg_no=?", (reg_no,))
            row = cur.fetchone()
            if not row:
                return False, "User not found"
            current_password = row[0]
            if current_password != old_password:
                return False, "Old password is incorrect"
            cur.execute("UPDATE users SET password=? WHERE reg_no=?", (new_password, reg_no))
            c.commit()
            return True, "Password updated successfully"

    def update_student(self, reg_no, name, dept, room_no, father_name, father_phone):
        with self._conn() as c:
            cur = c.cursor()
            cur.execute("""
                INSERT INTO students(reg_no,name,dept,room_no,father_name,father_phone) VALUES(?,?,?,?,?,?)
                ON CONFLICT(reg_no) DO UPDATE SET
                name=excluded.name, dept=excluded.dept, room_no=excluded.room_no,
                father_name=excluded.father_name, father_phone=excluded.father_phone
            """, (reg_no, name, dept, room_no, father_name, father_phone))
            c.commit()

    def get_student(self, reg_no):
        with self._conn() as c:
            cur = c.cursor()
            cur.execute("SELECT reg_no,name,dept,room_no,father_name,father_phone FROM students WHERE reg_no=?", (reg_no,))
            r = cur.fetchone()
            if not r: return None
            keys = ["reg_no","name","dept","room_no","father_name","father_phone"]
            return dict(zip(keys, r))

    def get_all_students(self):
        with self._conn() as c:
            cur = c.cursor()
            cur.execute("SELECT reg_no,name,dept,room_no,father_name,father_phone FROM students")
            rows = cur.fetchall()
            keys = ["reg_no","name","dept","room_no","father_name","father_phone"]
            return [dict(zip(keys, r)) for r in rows]

    def get_students_dict(self):
        return {s["reg_no"]: s for s in self.get_all_students()}
