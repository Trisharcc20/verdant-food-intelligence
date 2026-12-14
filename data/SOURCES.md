# Dataset and source register (checked 2026-12-14)

| Source | URL | License / status | Scope / use |
|---|---|---|---|
| USDA FoodData Central | https://fdc.nal.usda.gov/download-datasets/ | CC0 according to https://fdc.nal.usda.gov/ | Verified source exists; no full dataset downloaded. 24 rounded example rows are NOT verified record extracts. |
| Indian Food Composition Tables 2017 | https://www.fao.org/food-composition/tables-and-databases/detail/%28country--date%29-title-9/en | Source exists; redistribution rights not established here | 528 foods per published reference; do not import until rights and mapping reviewed. |
| USDA FSIS FoodKeeper | https://catalog.data.gov/dataset/fsis-foodkeeper-data | US government catalog entry exists; verify download terms before redistributing | Last catalog update shown Jan 22, 2025; storage guidance dataset, not controlled lab measurements. Not downloaded here. |
| Mukund Sabnis, Viruddha Ahara: A critical view, AYU 2012;33:332–336 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3665091/ | Original paraphrases only, linked paper | 2 pair examples: milk/fish and milk/banana. Traditional claims, not clinical proof. |
| NCCIH Ayurveda | https://www.nccih.nih.gov/health/ayurvedic-medicine-in-depth | Original paraphrase / reference | Clinical evidence boundary. |
| Food-101 | https://data.vision.ee.ethz.ch/cvl/datasets_extra/food-101/ | Verify dataset/image rights before training or redistribution | Optional future research; not downloaded. |
| Charaka Samhita, Bhavaprakasha | Named in mentor roadmap | Translation/edition rights not verified | No full texts copied; qualified reviewer needed. |
| Project catalog | data/foods.json, data/build_seed.py | Project-created illustrative fixtures | 24 foods, categories, canonical IDs, aliases; 5 nutrients and 4 traditional properties, 3 dosha effects. |
| Synthetic shelf data | ml/train.py | Project-created simulation | 1,680 rows, 24 food groups. No laboratory or real-world labels. |
| RAG notes | rag/knowledge.json | Original project notes / paraphrases | 6 short passages with IDs and source links. |

## Ingestion protocol
1. Download original datasets separately; record release, checksum, access date, license and exact citation. Keep originals immutable.
2. Match canonical food name AND preparation form. Do not map a raw grain to cooked grain, or a single fish species to all fish. Record source IDs, unit conversion, missingness and reviewer. Use null for missing, not zero.
3. For USDA, obtain an API key; set `$env:FDC_API_KEY='YOUR_KEY'` in PowerShell. Fill `data/fdc_mapping.csv` with exact matched FoodData Central IDs after manually reviewing the records. Run `python -m data.import_usda --mapping data/fdc_mapping.csv`. This writes raw responses and `runtime/foods.staged.json` only; it never overwrites the catalog.
4. Have a qualified reviewer audit the staged values, source, preparation and units. Add verified data with an explicit reviewed status and update labels in frontend and tests. Preserve old seed as a fixture.
5. Store Ayurveda source edition, chapter, original term, translated term, reviewer and evidence status for every property. Do not create labels using an LLM then describe them as source ground truth.
6. For shelf-life research, collect actual observed time-to-defined-quality-endpoint data with food identity, batch, temperature, humidity, packaging, observation cadence and censoring. FoodKeeper guidance ranges are not lab measurements. CSV training input header: `food_id,category,storage,temperature,humidity,packaging,days`. Use `python -m ml.train --csv YOUR.csv` only after auditing; API continues to label predictions experimental. Do not use predictions for actual safety decisions.
