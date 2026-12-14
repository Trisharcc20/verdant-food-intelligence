"""Storage interface: SQLite for local development, MongoDB for shared deployments."""
import json, sqlite3, threading
from contextlib import contextmanager
from backend.config import DB_PATH, MONGO_URI
import os
class Store:
    def __init__(self):
        self.mongo = None
        self.lock = threading.RLock()
        if MONGO_URI:
            from pymongo import MongoClient
            self.mongo = MongoClient(MONGO_URI,serverSelectionTimeoutMS=5000)[os.getenv('MONGO_DB','verdant')]
            self.mongo.client.admin.command('ping')
        else:
            DB_PATH.parent.mkdir(parents=True,exist_ok=True)
            with self.conn() as c:
                c.execute('CREATE TABLE IF NOT EXISTS records (kind TEXT, id TEXT, owner TEXT, payload TEXT, PRIMARY KEY(kind,id))')
                c.execute('CREATE INDEX IF NOT EXISTS by_owner ON records(kind,owner)')
    @contextmanager
    def conn(self):
        with self.lock:
            c=sqlite3.connect(DB_PATH)
            try:
                with c: yield c
            finally: c.close()
    def get(self,kind,id):
        if self.mongo is not None:
            r=self.mongo[kind].find_one({'_id':id}); return r['payload'] if r else None
        with self.conn() as c:
            r=c.execute('SELECT payload FROM records WHERE kind=? AND id=?',(kind,id)).fetchone(); return json.loads(r[0]) if r else None
    def put(self,kind,id,value,owner='',create=False):
        if self.mongo is not None:
            from pymongo.errors import DuplicateKeyError
            doc={'_id':id,'owner':owner,'payload':value}
            try:
                if create: self.mongo[kind].insert_one(doc)
                else: self.mongo[kind].replace_one({'_id':id},doc,upsert=True)
                return True
            except DuplicateKeyError: return False
        with self.conn() as c:
            try:
                c.execute(('INSERT' if create else 'INSERT OR REPLACE')+' INTO records VALUES (?,?,?,?)',(kind,id,owner,json.dumps(value,ensure_ascii=False))); return True
            except sqlite3.IntegrityError: return False
    def list(self,kind,owner=None):
        if self.mongo is not None: return [r['payload'] for r in self.mongo[kind].find({} if owner is None else {'owner':owner})]
        with self.conn() as c:
            r=c.execute('SELECT payload FROM records WHERE kind=?'+(' AND owner=?' if owner is not None else ''),(kind,owner) if owner is not None else (kind,)); return [json.loads(x[0]) for x in r]
    def delete(self,kind,id):
        if self.mongo is not None: self.mongo[kind].delete_one({'_id':id}); return
        with self.conn() as c: c.execute('DELETE FROM records WHERE kind=? AND id=?',(kind,id))
