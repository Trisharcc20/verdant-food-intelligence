"""Experimental multiclass/multilabel comparison on illustrative labels. Not deployed."""
import json
from pathlib import Path
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import MultiLabelBinarizer, OneHotEncoder, StandardScaler
from sklearn.model_selection import GroupShuffleSplit
from sklearn.pipeline import make_pipeline
from sklearn.multioutput import MultiOutputClassifier
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier, ExtraTreesClassifier
from sklearn.metrics import f1_score, accuracy_score
ROOT=Path(__file__).resolve().parents[1]
def run():
    rows=json.loads((ROOT/'data/foods.json').read_text(encoding='utf8')); X=np.array([[f['category'],*f['nutrition'].values()] for f in rows],dtype=object); groups=[f['id'] for f in rows]; tr,te=next(GroupShuffleSplit(n_splits=1,test_size=.33,random_state=42).split(X,groups=groups)); enc=MultiLabelBinarizer(); y=enc.fit_transform([['rasa:'+r.strip() for r in f['ayurveda']['rasa'].split('/')]+['virya:'+f['ayurveda']['virya'],'vipaka:'+f['ayurveda']['vipaka']] for f in rows]); results=[]
    for name,model in [('Most frequent',DummyClassifier(strategy='most_frequent')),('Random Forest',RandomForestClassifier(n_estimators=100,random_state=42)),('Extra Trees',ExtraTreesClassifier(n_estimators=100,random_state=42))]:
        prep=ColumnTransformer([('cat',OneHotEncoder(handle_unknown='ignore',sparse_output=False),[0]),('num',StandardScaler(),list(range(1,6)))]); pipe=make_pipeline(prep,MultiOutputClassifier(model));pipe.fit(X[tr],y[tr]); pred=pipe.predict(X[te]); results.append({'model':name,'macro_f1':round(float(f1_score(y[te],pred,average='macro',zero_division=0)),3),'micro_f1':round(float(f1_score(y[te],pred,average='micro',zero_division=0)),3),'exact_match':round(float(accuracy_score(y[te],pred)),3)})
    out={'records':len(rows),'test_records':len(te),'labels':list(enc.classes_),'status':'Illustrative labels only; too small and unvalidated for deployment.','scores':results}; (ROOT/'runtime').mkdir(exist_ok=True); (ROOT/'runtime/property_metrics.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
if __name__=='__main__': run()
