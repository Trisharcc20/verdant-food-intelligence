"""Audit-ready USDA importer. Requires explicit reviewed ID mapping; writes a staging file only.
Usage: python -m data.import_usda --mapping data/fdc_mapping.csv
"""
import csv, json, os, argparse, time
from pathlib import Path
import httpx
BASE=Path(__file__).resolve().parent
NUTRIENTS={1008:'kcal',1003:'protein_g',1005:'carbs_g',1004:'fat_g',1079:'fiber_g'}
UNITS={'kcal':'KCAL','protein_g':'G','carbs_g':'G','fat_g':'G','fiber_g':'G'}
def main():
    p=argparse.ArgumentParser();p.add_argument('--mapping',required=True);a=p.parse_args(); key=os.environ.get('FDC_API_KEY');
    if not key: raise SystemExit('Set FDC_API_KEY in your terminal first (https://fdc.nal.usda.gov/api-key-signup).')
    original=json.loads((BASE/'foods.json').read_text(encoding='utf8')); by={f['id']:f for f in original}; raw=BASE.parent/'runtime'/'fdc_raw'; raw.mkdir(parents=True,exist_ok=True); done=0
    with httpx.Client(timeout=30) as client:
        for row in csv.DictReader(open(a.mapping,encoding='utf-8-sig')):
            if not row.get('fdc_id'): continue
            food=by[row['food_id']]; id=int(row['fdc_id']); r=client.get(f'https://api.nal.usda.gov/fdc/v1/food/{id}',params={'api_key':key});r.raise_for_status(); doc=r.json();
            if doc.get('dataType') not in ('SR Legacy','Foundation','Survey (FNDDS)'): raise ValueError('Expected a non-branded composition record')
            values={};
            for entry in doc.get('foodNutrients',[]):
                n=entry.get('nutrient',{}); k=NUTRIENTS.get(n.get('id'))
                if k and entry.get('amount') is not None and str(n.get('unitName','')).upper()==UNITS[k]: values[k]=entry['amount']
            (raw/f'{id}.json').write_text(json.dumps(doc,ensure_ascii=False,indent=2),encoding='utf8');
            if set(values)!=set(NUTRIENTS.values()): print('Missing nutrient(s)',id,values);continue
            food.update(nutrition=values,nutrition_status='staged_pending_form_review',nutrition_source=f'https://fdc.nal.usda.gov/food-details/{id}/nutrients',fdc_id=id,fdc_description=doc.get('description'));done+=1; time.sleep(.2)
    path=BASE.parent/'runtime'/'foods.staged.json';path.write_text(json.dumps(original,ensure_ascii=False,indent=2),encoding='utf8'); print(f'{done} staged records at {path}; compare food form, values, units and source before replacing any catalog data.')
if __name__=='__main__': main()
