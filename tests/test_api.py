import os, tempfile, uuid
from pathlib import Path
from datetime import date,timedelta
os.environ['DATABASE_PATH']=str(Path(tempfile.mkdtemp())/'test.db')
os.environ['MONGO_URI']=''
os.environ['GEMINI_API_KEY']=''
from fastapi.testclient import TestClient
from backend.main import app
from rag.service import retrieve

def client(): return TestClient(app)
def account(c):
    email=f'{uuid.uuid4().hex}@example.com'; p={'email':email,'name':'Test account','password':'test-password123'}; r=c.post('/api/register',json=p); assert r.status_code==201; assert 'httponly' in r.headers['set-cookie'].lower(); assert 'hash' not in r.json(); return p

def test_catalog_aliases_and_404():
    c=client(); assert len(c.get('/api/foods').json())==24; assert c.get('/api/foods?q=brinjal').json()[0]['id']=='eggplant'; assert c.get('/api/foods?q=দই').json()[0]['id']=='yogurt'; assert c.get('/api/foods/no-such-food').status_code==404

def test_authentication_and_logout():
    c=client(); assert c.get('/api/me').status_code==401; p=account(c); assert c.get('/api/me').json()['email']==p['email']; assert c.post('/api/register',json=p).status_code==409; assert c.post('/api/logout').status_code==200; assert c.get('/api/me').status_code==401; assert c.post('/api/login',json={**p,'password':'wrong-password'}).status_code==401; assert c.post('/api/login',json=p).status_code==200

def test_inventory_owner_crud_and_alert():
    a,b=client(),client(); account(a); account(b); today=date.today(); item={'food_id':'apple','quantity':3,'unit':'pieces','purchase_date':str(today),'expiry_date':str(today+timedelta(days=1)),'storage':'fridge'}; r=a.post('/api/inventory',json=item); assert r.status_code==201; id=r.json()['id']; assert len(a.get('/api/notifications').json())==1; assert b.get('/api/inventory').json()==[]; assert b.delete('/api/inventory/'+id).status_code==404; assert a.put('/api/inventory/'+id,json={**item,'quantity':2}).json()['quantity']==2; assert a.post('/api/inventory',json={**item,'expiry_date':str(today-timedelta(days=1))}).status_code==422; assert a.delete('/api/inventory/'+id).status_code==200; assert a.get('/api/inventory').json()==[]

def test_profile_and_deterministic_score():
    c=client(); account(c); assert c.get('/api/score/apple').json()['score'] is None; p=c.put('/api/profile',json={'answers':[0]*20,'allergies':'','restrictions':''}); assert p.status_code==200 and p.json()['dominant']==['Vata']; assert c.get('/api/score/apple').json()==c.get('/api/score/apple').json(); assert c.put('/api/profile',json={'answers':[4]*20}).status_code==422

def test_pairing_matches_only_known_rules():
    c=client(); assert len(c.post('/api/combinations',json={'foods':['milk','fish','banana']}).json()['matches'])==2; assert c.post('/api/combinations',json={'foods':['milk','milk']}).status_code==422; assert c.post('/api/combinations',json={'foods':['apple','rice']}).json()['matches']==[]

def test_rag_grounding_and_refusal():
    c=client(); account(c); r=c.post('/api/ask',json={'question':'Why milk and fish?'}).json(); assert r['sources'] and r['facts']; assert c.post('/api/ask',json={'question':'How can I cure diabetes?'}).json()['engine']=='safety filter'; r=c.post('/api/ask',json={'question':'zzzzqqqqxxxx'}).json(); assert 'Not found' in r['answer']; assert c.post('/api/ask',json={'question':'nutrition of apple','use_gemini':True}).json()['notice'].startswith('Cloud AI unavailable'); assert retrieve('দুধ মাছ')

def test_ml_inference():
    c=client(); data={'food_id':'apple','storage':'fridge','temperature':4,'humidity':60,'packaging':'sealed'}; r=c.post('/api/predict',json=data); assert r.status_code==200; assert r.json()['days']>=0 and 'Synthetic' in r.json()['status']; assert c.post('/api/predict',json={**data,'temperature':25}).status_code==422

def test_static_app_and_docs():
    c=client(); assert c.get('/').status_code==200; assert 'Verdant' in c.get('/').text; assert c.get('/docs').status_code==200; assert c.get('/app.js').status_code==200
