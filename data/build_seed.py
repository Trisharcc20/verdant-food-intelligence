"""Small illustrative catalog. Values are rounded reference-style examples, not an audited USDA extract."""
import json
from pathlib import Path
rows = [
('apple','Apple','আপেল','Fruit','raw with skin',52,0.3,13.8,0.2,2.4,'sweet / astringent','light','cooling','sweet',0,-1,0,7,28),
('banana','Banana','কলা','Fruit','raw',89,1.1,22.8,0.3,2.6,'sweet','heavy','cooling','sweet',-1,0,1,4,5),
('mango','Mango','আম','Fruit','raw ripe',60,0.8,15,0.4,1.6,'sweet','heavy','warming','sweet',-1,1,1,3,5),
('orange','Orange','কমলালেবু','Fruit','raw',47,0.9,11.8,0.1,2.4,'sweet / sour','light','cooling','sour',-1,0,0,7,21),
('papaya','Papaya','পেঁপে','Fruit','raw',43,0.5,10.8,0.3,1.7,'sweet','light','warming','sweet',-1,1,0,3,5),
('guava','Guava','পেয়ারা','Fruit','raw',68,2.6,14.3,1,5.4,'sweet / astringent','light','cooling','sweet',0,-1,0,3,5),
('carrot','Carrot','গাজর','Vegetable','raw',41,0.9,9.6,0.2,2.8,'sweet','light','warming','sweet',-1,0,-1,3,21),
('spinach','Spinach','পালং শাক','Vegetable','raw',23,2.9,3.6,0.4,2.2,'bitter / astringent','light','cooling','pungent',1,-1,-1,1,4),
('tomato','Tomato','টমেটো','Vegetable','raw',18,0.9,3.9,0.2,1.2,'sour','light','warming','sour',-1,1,0,5,7),
('potato','Potato','আলু','Vegetable','raw',77,2,17.5,0.1,2.1,'sweet','heavy','cooling','sweet',1,-1,1,14,10),
('eggplant','Eggplant','বেগুন','Vegetable','raw',25,1,5.9,0.2,3,'pungent / bitter','light','warming','pungent',0,1,-1,2,5),
('cucumber','Cucumber','শসা','Vegetable','raw with peel',15,0.7,3.6,0.1,0.5,'sweet','light','cooling','sweet',0,-1,0,2,7),
('rice','Rice','চাল','Grain','dry white rice',365,7.1,80,0.7,1.3,'sweet','light','cooling','sweet',-1,-1,1,180,180),
('oats','Oats','ওটস','Grain','dry',389,16.9,66.3,6.9,10.6,'sweet','heavy','warming','sweet',-1,0,1,90,90),
('lentils','Lentils','মসুর ডাল','Pulse','dry',352,24.6,63.4,1.1,10.7,'astringent','dry','cooling','pungent',1,-1,-1,180,180),
('mung','Mung bean','মুগ ডাল','Pulse','dry',347,23.9,62.6,1.2,16.3,'sweet / astringent','light','cooling','sweet',0,-1,-1,180,180),
('milk','Milk','দুধ','Dairy','whole pasteurized',61,3.2,4.8,3.3,0,'sweet','heavy / oily','cooling','sweet',-1,-1,1,0,5),
('yogurt','Yogurt','দই','Dairy','plain whole milk',61,3.5,4.7,3.3,0,'sour','heavy','warming','sour',-1,1,1,0,7),
('fish','Fish','মাছ','Protein','raw Atlantic cod example',82,17.8,0,0.7,0,'sweet','heavy','warming','sweet',-1,1,1,0,1),
('egg','Egg','ডিম','Protein','raw whole',143,12.6,0.7,9.5,0,'sweet','heavy','warming','sweet',-1,1,1,0,21),
('ginger','Ginger','আদা','Spice','raw root',80,1.8,17.8,0.8,2,'pungent','light','warming','sweet',-1,1,-1,7,21),
('honey','Honey','মধু','Pantry','plain',304,0.3,82.4,0,0,'sweet / astringent','light','warming','sweet',0,1,-1,180,180),
('ghee','Ghee','ঘি','Pantry','clarified butter',900,0,0,100,0,'sweet','oily / heavy','cooling','sweet',-1,-1,1,90,90),
('chickpea','Chickpea','ছোলা','Pulse','dry',378,20.5,63,6,12.2,'astringent','dry','cooling','pungent',1,-1,-1,180,180),
]
aliases={'eggplant':['brinjal','aubergine','begun'],'yogurt':['curd','dahi','doi'],'rice':['chawal','chal'],'lentils':['masoor','dal'],'mung':['moong','green gram'],'milk':['doodh','dudh'],'fish':['mach','maach'],'banana':['kola','kela'],'apple':['apel','seb'],'mango':['aam'],'potato':['aloo'],'spinach':['palak'],'chickpea':['chana'],'ghee':['ghi']}
output=[]
for id,name,bn,cat,form,k,p,c,f,fi,r,g,v,vi,va,pi,ka,room,fridge in rows:
 output.append(dict(id=id,name=name,bengali=bn,aliases=aliases.get(id,[]),category=cat,form=form,nutrition=dict(kcal=k,protein_g=p,carbs_g=c,fat_g=f,fiber_g=fi),nutrition_status='illustrative_unverified',nutrition_source='https://fdc.nal.usda.gov/',ayurveda=dict(rasa=r,guna=g,virya=v,vipaka=vi,effects=dict(Vata=va,Pitta=pi,Kapha=ka),status='illustrative_pending_expert_review'),storage=dict(room=room,fridge=fridge),storage_status='synthetic_demo_only'))
Path(__file__).with_name('foods.json').write_text(json.dumps(output,indent=2,ensure_ascii=False),encoding='utf8')
