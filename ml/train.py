"""Reproducible model comparison; default training uses SYNTHETIC data only."""
import json, csv, argparse
from pathlib import Path
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.ensemble import RandomForestRegressor,ExtraTreesRegressor,HistGradientBoostingRegressor
from sklearn.linear_model import Ridge
from sklearn.model_selection import GroupShuffleSplit
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score
from sklearn.dummy import DummyRegressor
import joblib
ROOT=Path(__file__).resolve().parents[1]
FEATURES=['category','storage','temperature','humidity','packaging']
CATS=['category','storage','packaging']
NUMS=['temperature','humidity']
def synthetic():
    rng=np.random.default_rng(42); foods=json.loads((ROOT/'data/foods.json').read_text()); rows=[]
    for food in foods:
        for storage in ['room','fridge']:
            for i in range(35):
                temp=float(rng.uniform(20,32) if storage=='room' else rng.uniform(1,8)); humidity=float(rng.uniform(35,95)); pack=str(rng.choice(['open','sealed','ventilated'])); base=food['storage'][storage]
                days=max(0,base*np.exp(-0.035*(temp-(25 if storage=='room' else 4)))*(1-0.004*(humidity-60))*({'open':0.85,'sealed':1.05,'ventilated':1}[pack])*rng.uniform(.8,1.2)); rows.append({'food_id':food['id'],'category':food['category'],'storage':storage,'temperature':temp,'humidity':humidity,'packaging':pack,'days':days})
    return rows
def train(rows=None, provenance='synthetic demonstration only'):
    rows=synthetic() if rows is None else rows
    X=np.array([[r[f] for f in FEATURES] for r in rows],dtype=object); y=np.array([float(r['days']) for r in rows]); groups=np.array([r['food_id'] for r in rows]);
    tr,te=next(GroupShuffleSplit(n_splits=1,test_size=.25,random_state=42).split(X,y,groups)); assert not set(groups[tr])&set(groups[te]);
    models={'Median baseline':DummyRegressor(strategy='median'),'Ridge':Ridge(alpha=5),'Random Forest':RandomForestRegressor(n_estimators=100,random_state=42,min_samples_leaf=4,n_jobs=2),'Extra Trees':ExtraTreesRegressor(n_estimators=100,random_state=42,min_samples_leaf=4,n_jobs=2),'Histogram Gradient Boosting':HistGradientBoostingRegressor(random_state=42,max_iter=100)}
    try:
        from xgboost import XGBRegressor
        models['XGBoost']=XGBRegressor(n_estimators=100,max_depth=4,random_state=42,n_jobs=2)
    except ImportError: pass
    scores=[]; fitted={}
    # A separate group validation split selects model; held-out test is reporting only.
    a,b=next(GroupShuffleSplit(n_splits=1,test_size=.25,random_state=17).split(X[tr],y[tr],groups[tr])); a,b=tr[a],tr[b]
    for name,model in models.items():
        prep=ColumnTransformer([('cat',OneHotEncoder(handle_unknown='ignore',sparse_output=False),[0,1,4]),('num',StandardScaler(),[2,3])]); p=make_pipeline(prep,model); p.fit(X[a],y[a]); val=mean_absolute_error(y[b],np.maximum(0,p.predict(X[b]))); p.fit(X[tr],y[tr]); pred=np.maximum(0,p.predict(X[te])); scores.append({'model':name,'validation_mae':round(float(val),3),'mae':round(float(mean_absolute_error(y[te],pred)),3),'rmse':round(float(np.sqrt(mean_squared_error(y[te],pred))),3),'r2':round(float(r2_score(y[te],pred)),3)}); fitted[name]=p
    best=min(scores,key=lambda r:r['validation_mae'])['model']; out=ROOT/'runtime'; out.mkdir(exist_ok=True); joblib.dump(fitted[best],out/'shelf.joblib'); report={'provenance':provenance,'rows':len(rows),'train_foods':len(set(groups[tr])),'test_foods':len(set(groups[te])),'test_food_ids':sorted(set(groups[te])),'selected':best,'scores':scores,'warning':'Synthetic benchmark does not demonstrate real-world freshness or safety.'}; (out/'metrics.json').write_text(json.dumps(report,indent=2)); return report
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--csv'); a=p.parse_args(); rows=list(csv.DictReader(open(a.csv,encoding='utf8'))) if a.csv else None; print(json.dumps(train(rows,'user-supplied CSV; audit required' if rows else 'synthetic demonstration only'),indent=2))
