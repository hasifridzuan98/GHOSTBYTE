"""Opt-in local storage. Never automatically store module inputs."""
import sqlite3
import json
from datetime import datetime, timezone

class ReportStore:
    def __init__(self, path):
        self.path = path
        with sqlite3.connect(path) as db:
            db.execute("CREATE TABLE IF NOT EXISTS reports (id INTEGER PRIMARY KEY, created TEXT, module TEXT, result TEXT)")

    def save(self, module, result):
        if module == "ghostpass":
            raise ValueError("Password assessments are not stored")
        with sqlite3.connect(self.path) as db:
            cursor = db.execute("INSERT INTO reports(created,module,result) VALUES (?,?,?)", (datetime.now(timezone.utc).isoformat(), module, json.dumps(result)))
            return cursor.lastrowid

    def list(self):
        with sqlite3.connect(self.path) as db:
            return [{"id": i, "created": t, "module": m, "result": json.loads(r)} for i,t,m,r in db.execute("SELECT id,created,module,result FROM reports ORDER BY id DESC")]
