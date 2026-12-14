from datetime import date, datetime, timedelta, timezone
from pathlib import Path
import json, hashlib, hmac, secrets, os, re, threading
from typing import Literal
from fastapi import FastAPI, HTTPException, Depends, Request, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
import joblib
from backend.config import ROOT, DATA, GEMINI_KEY, GEMINI_MODEL, MONGO_URI
from backend.store import Store
from rag.service import answer
app=FastAPI(title='Verdant | Food Intelligence',version='1.0.0')
store=Store()
FOODS=json.loads((DATA/'foods.json').read_text(encoding='utf8')); RULES=json.loads((DATA/'rules.json').read_text(encoding='utf8')); BY={f['id']:f for f in FOODS}
for f in FOODS: store.put('foods',f['id'],f)
MODEL=None; MODEL_LOCK=threading.Lock()
QUESTIONS=[('Body frame','Slender','Medium','Broad'),('Weight pattern','Changes easily','Relatively steady','Changes slowly'),('Skin tendency','Dry','Warm','Moist'),('Hair texture','Dry or fine','Fine or soft','Thick'),('Appetite','Variable','Strong','Steady'),('Meal rhythm','Irregular','Regular and urgent','Slow and steady'),('Sleep','Light','Moderate','Deep'),('Activity','Quick bursts','Focused','Steady'),('Speech','Fast','Clear and direct','Measured'),('Learning','Quick to pick up','Analytical','Gradual'),('Memory','Variable','Sharp','Long-lasting'),('Weather preference','Warm','Cool','Dry and warm'),('Daily energy','Variable','Intense','Stable'),('Routine','Flexible','Organised','Consistent'),('Pace','Fast','Purposeful','Calm'),('Response to change','Quick','Decisive','Gradual'),('Thirst','Variable','Frequent','Moderate'),('Rest preference','Quiet and warm','Cool and calm','Active then rest'),('Work style','Creative and varied','Goal-oriented','Methodical'),('Decision style','Spontaneous','Direct','Deliberate')]
DOSHAS=['Vata','Pitta','Kapha']
class Credentials(BaseModel):
    email:str=Field(min_length=5,max_length=150); password:str=Field(min_length=8,max_length=128); name:str=Field(default='',max_length=60)
class Profile(BaseModel):
    answers:list[int]=Field(min_length=20,max_length=20); allergies:str=Field(default='',max_length=300); restrictions:str=Field(default='',max_length=300)
class Inventory(BaseModel):
    food_id:str; quantity:float=Field(gt=0,le=10000); unit:Literal['g','kg','pieces','L','mL']; purchase_date:date; expiry_date:date; storage:Literal['room','fridge','freezer']
class Pair(BaseModel): foods:list[str]=Field(min_length=2,max_length=24)
class Prediction(BaseModel):
    food_id:str; storage:Literal['room','fridge']; temperature:float=Field(ge=1,le=32); humidity:float=Field(ge=35,le=95); packaging:Literal['open','sealed','ventilated']
class Chat(BaseModel): question:str=Field(min_length=2,max_length=600); use_gemini:bool=False

def error(code,msg): raise HTTPException(code,msg)
def food(id):
    f=BY.get(id)
    if not f: error(404,'Food not found')
    return f

def password_hash(password,salt): return hashlib.pbkdf2_hmac('sha256',password.encode(),bytes.fromhex(salt),600000).hex()
def email_clean(email):
    email=email.strip().lower()
    if not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+',email): error(422,'Enter a valid email address')
    return email

def session(response,user):
    token=secrets.token_urlsafe(32); digest=hashlib.sha256(token.encode()).hexdigest(); store.put('sessions',digest,{'email':user['email'],'expires':(datetime.now(timezone.utc)+timedelta(days=7)).timestamp()}); response.set_cookie('verdant_session',token,httponly=True,samesite='strict',secure=os.getenv('COOKIE_SECURE','false').lower()=='true',max_age=604800,path='/'); return public(user)
def public(u): return {k:u[k] for k in ('email','name','profile')}
def current(request:Request):
    tok=request.cookies.get('verdant_session',''); s=store.get('sessions',hashlib.sha256(tok.encode()).hexdigest()) if tok else None
    if not s or s['expires']<datetime.now(timezone.utc).timestamp(): error(401,'Please sign in')
    u=store.get('users',s['email']);
    if not u: error(401,'Please sign in')
    return u
@app.get('/api/health')
def health(): return {'status':'ok','database':'MongoDB' if MONGO_URI else 'SQLite','gemini_configured':bool(GEMINI_KEY),'gemini_model':GEMINI_MODEL,'ml_ready':(ROOT/'runtime/shelf.joblib').exists(),'catalog_count':len(FOODS)}
@app.post('/api/register',status_code=201)
def register(body:Credentials,response:Response):
    email=email_clean(body.email); salt=secrets.token_hex(16); u={'email':email,'name':body.name.strip() or email.split('@')[0],'salt':salt,'hash':password_hash(body.password,salt),'profile':None}
    if not store.put('users',email,u,create=True): error(409,'Account already exists')
    return session(response,u)
@app.post('/api/login')
def login(body:Credentials,response:Response):
    u=store.get('users',email_clean(body.email)); salt=u['salt'] if u else '00'*16; hashed=password_hash(body.password,salt)
    if not u or not hmac.compare_digest(hashed,u['hash']): error(401,'Incorrect email or password')
    return session(response,u)
@app.post('/api/logout')
def logout(request:Request,response:Response):
    tok=request.cookies.get('verdant_session',''); store.delete('sessions',hashlib.sha256(tok.encode()).hexdigest()); response.delete_cookie('verdant_session'); return {'ok':True}
@app.get('/api/me')
def me(u=Depends(current)): return public(u)
@app.get('/api/foods')
def catalog(q:str='',category:str=''):
    q=q.strip().casefold(); return [f for f in FOODS if (not category or category==f['category']) and (not q or q in ' '.join([f['name'],f['bengali'],f['category'],*f['aliases']]).casefold())]
@app.get('/api/foods/{id}')
def detail(id:str): return food(id)
@app.get('/api/questions')
def questions(): return [{'id':i,'question':q[0],'options':list(q[1:])} for i,q in enumerate(QUESTIONS)]
@app.put('/api/profile')
def profile(body:Profile,u=Depends(current)):
    if any(a not in (0,1,2) for a in body.answers): error(422,'Invalid response')
    counts={d:body.answers.count(i) for i,d in enumerate(DOSHAS)}; high=max(counts.values()); dominant=[d for d,c in counts.items() if c==high]; u['profile']={'counts':counts,'dominant':dominant,'allergies':body.allergies,'restrictions':body.restrictions,'status':'unvalidated demonstration questionnaire'}; store.put('users',u['email'],u); return u['profile']
@app.get('/api/score/{id}')
def score(id:str,u=Depends(current)):
    f=food(id); p=u['profile'];
    if not p: return {'score':None,'label':'Complete the questionnaire first'}
    effects=f['ayurveda']['effects']; avg=sum(effects[d] for d in p['dominant'])/len(p['dominant']); n=f['nutrition']; bonus=min(10,n['fiber_g']*2+n['protein_g']*.25); s=round(max(0,min(100,65-25*avg+bonus))); return {'score':s,'label':'Higher demo alignment' if s>=75 else 'Moderate demo alignment' if s>=50 else 'Lower demo alignment','reason':f"Traditional effect weight for {', '.join(p['dominant'])}: {avg:.1f}; illustrative fiber/protein bonus: {bonus:.1f}. Not a dietary recommendation or validated health score. Allergies/restrictions are recorded, not automatically screened.",'status':'experimental deterministic rule'}
@app.post('/api/combinations')
def combinations(body:Pair):
    ids=set(body.foods)
    if len(ids)<2: error(422,'Select at least two distinct foods')
    for id in ids: food(id)
    return {'matches':[r for r in RULES if set(r['foods'])<=ids],'checked':len(ids),'message':'Traditional rules only; no match does not establish safety.'}
def decorate(item):
    days=(date.fromisoformat(item['expiry_date'])-date.today()).days; return {**item,'food_name':food(item['food_id'])['name'],'days_left':days,'status':'Past entered date' if days<0 else 'Due soon' if days<=2 else 'Tracked'}
@app.get('/api/inventory')
def inventory(u=Depends(current)): return sorted([decorate(i) for i in store.list('inventory',u['email'])],key=lambda i:i['expiry_date'])
def save_item(body,u,id,create=False):
    food(body.food_id)
    if body.expiry_date<body.purchase_date: error(422,'Expiry cannot precede purchase')
    if body.purchase_date>date.today(): error(422,'Purchase date cannot be in the future')
    item={**body.model_dump(mode='json'),'id':id}; store.put('inventory',id,item,u['email'],create=create); return decorate(item)
@app.post('/api/inventory',status_code=201)
def add(body:Inventory,u=Depends(current)): return save_item(body,u,secrets.token_hex(12),True)
def owned(id,u):
    if id not in {x['id'] for x in store.list('inventory',u['email'])}: error(404,'Inventory item not found')
@app.put('/api/inventory/{id}')
def edit(id:str,body:Inventory,u=Depends(current)): owned(id,u); return save_item(body,u,id)
@app.delete('/api/inventory/{id}')
def remove(id:str,u=Depends(current)): owned(id,u); store.delete('inventory',id); return {'ok':True}
@app.get('/api/notifications')
def notifications(u=Depends(current)): return [{'id':i['id'],'title':i['food_name'],'message':f"Entered date: {i['expiry_date']} · {i['status']}",'days_left':i['days_left']} for i in inventory(u) if i['days_left']<=2]
@app.post('/api/predict')
def predict(body:Prediction):
    global MODEL
    f=food(body.food_id)
    if (body.storage=='room' and body.temperature<20) or (body.storage=='fridge' and body.temperature>8): error(422,'For the demo use 20–32°C room or 1–8°C fridge; this is not a safe temperature recommendation.')
    if not (ROOT/'runtime/shelf.joblib').exists(): error(503,'Run python -m ml.train first')
    with MODEL_LOCK:
        if MODEL is None: MODEL=joblib.load(ROOT/'runtime/shelf.joblib')
    value=max(0,float(MODEL.predict([[f['category'],body.storage,body.temperature,body.humidity,body.packaging]])[0])); return {'days':round(value,1),'lookup_days':f['storage'][body.storage],'status':'Synthetic simulation only','message':'Not a use-by date or a safety assessment. Do not use to decide whether food is safe; follow official storage guidance.','source':'https://www.foodsafety.gov/keep-food-safe/foodkeeper-app'}
@app.get('/api/metrics')
def metrics():
    p=ROOT/'runtime/metrics.json'; return json.loads(p.read_text()) if p.exists() else {'scores':[],'warning':'Train the model first.'}
@app.post('/api/ask')
def ask(body:Chat,u=Depends(current)):
    q=body.question.casefold(); found=[f for f in FOODS if any(re.search(r'(?<!\w)'+re.escape(a.casefold())+r'(?!\w)',q) for a in [f['name'],f['bengali'],*f['aliases']])]; facts=[]
    if found: facts=[{'food':f['name'],'nutrition':f['nutrition'],'status':f['nutrition_status'],'source':f['nutrition_source']} for f in found[:5]]
    if len(found)>=2:
        facts.extend([{'rule':r['reason'],'source':r['source']} for r in RULES if set(r['foods'])<={f['id'] for f in found}])
    return answer(body.question,facts,body.use_gemini)
app.mount('/',StaticFiles(directory=ROOT/'frontend',html=True),name='frontend')
