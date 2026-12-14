"""Small developer-authored retrieval smoke benchmark. Not independent validation."""
import json
from backend.config import ROOT
from rag.service import retrieve
CASES={
'K01':['What is Viruddha Ahara?','Traditional food compatibility','Incompatible food pairings','বিরুদ্ধ আহার','food combination','traditional meal pairing','what is incompatible diet','food pairing rules'],
'K02':['milk and fish','milk banana pairing','Why combine banana with milk?','দুধ মাছ','दूध मछली','traditional fish milk warning','banana with milk','milk fish incompatibility'],
'K03':['how long storage shelf life','fridge temperature humidity','FoodKeeper expiry','ফ্রিজ সংরক্ষণ','भंडारण','shelf life simulation','storage duration','refrigerator freshness'],
'K04':['USDA nutrition data','calories in food','protein and fiber','পুষ্টি ক্যালরি','पोषण','carbohydrate and fat','nutrient composition','fooddata central','nutrition units'],
'K05':['rasa guna virya vipaka','what is prakriti','vata pitta kapha','বাত পিত্ত কফ','प्रकृति दोष','Ayurvedic food score','traditional dosha profile','body type questionnaire','what is virya'],
'K06':['detect pesticides','chemical sensor safety','microbial contamination','food image toxins','রাসায়নিক নিরাপত্তা','food safety certificate','pathogen detection','chemical adulteration']}
def main():
    cases=[{'question':q,'expected':k,'retrieved':[d['id'] for d in retrieve(q)]} for k,qs in CASES.items() for q in qs]; n=len(cases); hits=sum(c['expected'] in c['retrieved'] for c in cases); top=sum(c['retrieved'][:1]==[c['expected']] for c in cases); report={'n':n,'hit_at_3':hits/n,'top_1':top/n,'status':'Developer-authored retrieval cases; no independent expert grading or Gemini answer evaluation.','cases':cases}; (ROOT/'runtime').mkdir(exist_ok=True); (ROOT/'runtime/rag_metrics.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8');print({k:v for k,v in report.items() if k!='cases'})
if __name__=='__main__':main()
