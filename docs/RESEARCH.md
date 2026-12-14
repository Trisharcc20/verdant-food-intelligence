# Comparative study and results

## Scope and novelty
The mentor roadmap is the working software baseline, not a claim to have completed the earlier multimodal electrochemical/visual proposal. The practical research question is whether a single traceable pipeline can integrate structured food reference information, explicitly traditional decision rules, inventory date management, group-held-out storage experiments and grounded explanation. The contribution is integration and transparent evaluation, not the invention of Ayurvedic scoring, RAG or food tracking. Do not claim first-in-market or clinical improvement.

## Existing application review (public descriptions checked 14 December 2026)
Not a hands-on feature audit; "not documented" means the reviewed listing did not establish the feature, not absence.

| Application | Observed publicly described functions | Comparison with Verdant |
|---|---|---|
| MyFitnessPal | Calorie, nutrient and food tracking | Strong nutrition logging; not a direct comparison of database size or accuracy. | 
| USDA FoodKeeper | Food/beverage storage guidance | Authoritative guidance reference; Verdant adds an experimental ML workflow rather than replacing it. |
| Āhāra | Dosha-based meal planning, seasonal guidance and nutrition/dosha reports | Direct overlap with traditional decisions. |
| Anvi | Dosha quiz, food and routine guidance, menu scan, conversational advice | Direct overlap with personalization/chat. |
| Ayurveda Food Compass | Food reference, quiz and dosha-based evaluation | Direct overlap with structured traditional food scoring. |
| Nidarshana Vedh Viruddha Ahara Checker | Classical text pair compatibility lookup | Direct overlap with pair checking. |

Sources:
- https://play.google.com/store/apps/details?id=com.myfitnesspal.android
- https://www.foodsafety.gov/keep-food-safe/foodkeeper-app
- https://play.google.com/store/apps/details?id=com.yogictradition.ahara
- https://play.google.com/store/apps/details?id=com.utopianvisions.anvi
- https://ayurveda-food.com/
- https://ayurveda.nidarshanavedh.com/tools/viruddha-ahara-checker/

## Shelf-life regression results (actual run, synthetic)
Group split: 18 training/validation foods, 6 held-out test foods, 1,680 generated records. Validation MAE determines model selection; the test set is reported once. The synthetic generator encodes author-chosen assumptions and is not measured. Values in days.

| Model | Validation MAE | Test MAE | RMSE | R² |
|---|---:|---:|---:|---:|
| Median baseline | 35.669 | 57.902 | 84.216 | -0.867 |
| Ridge | 9.218 | 45.998 | 61.296 | 0.011 |
| Random Forest | 7.716 | 58.283 | 84.608 | -0.885 |
| Extra Trees | 7.685 | 57.855 | 84.107 | -0.863 |
| Histogram Gradient Boosting | 7.723 | 58.422 | 84.514 | -0.881 |
| XGBoost | 7.508 | 58.397 | 84.738 | -0.891 |

**Interpretation:** XGBoost won validation, but performed worse than the median baseline on unseen food groups. Ridge had the lowest test MAE in this run, but choosing it from this test set would compromise the holdout. The very wide difference between validation and test suggests food/category distribution shift and insufficient features. Test R² below zero is not acceptable evidence of prediction usefulness. Retain these negative results. Next: collect multiple real batches, add physical covariates and food-form features, use repeated grouped CV for tuning, reserve independent test batches and report category-level errors, uncertainty intervals, MAPE only for positive targets, and residual plots. The UI shows the food-specific illustrative lookup as a baseline comparison, not a validated prediction.

## Ayurvedic missing-property experiment
24 unreviewed example labels, 8 held-out foods. Multi-label encoding for rasa, virya and vipaka. Model inference is NOT exposed to users because the sample is insufficient.

| Model | Macro F1 | Micro F1 | Exact match |
|---|---:|---:|---:|
| Most frequent | 0.248 | 0.720 | 0.250 |
| Random Forest | 0.219 | 0.600 | 0.125 |
| Extra Trees | 0.225 | 0.556 | 0.250 |

The baseline outperformed learned classifiers on macro-F1; source validation and label coverage must precede modeling. A future property model must explicitly label predictions, retain unknowns, report label support and be reviewed by an Ayurvedic expert. Nutrition alone cannot establish traditional properties.

## RAG retrieval experiment
50 author-created questions across six source notes, including limited Bengali/Hindi keywords. Hit@3 = 49/50 (98%); top-1 = 49/50 (98%). This is an easy smoke test, not an independently constructed benchmark. No live Gemini calls or answer faithfulness grading occurred. `retrieval-benchmark.json` records each query and actual retrieved IDs.

Future comparison: freeze a held-out set of at least 50 independently written questions with expert-labelled relevant passages; compare plain LLM vs RAG-only vs RAG+structured facts using hit@k, MRR, grounded claim rate, unsupported claim rate, numerical accuracy, refusal accuracy, response latency and cost. Obtain user consent before sending questions to Google. Do not use medical advice tasks to test actual recommendations.

## Validation plan
- Guide confirms revised roadmap versus proposal; if sensor work remains mandatory, define target analyte and supervised calibration experiment with lab support.
- Nutrition record audit against exact USDA/IFCT food form and units. Review all traditional properties, questionnaire and pair sources with a qualified Ayurvedic practitioner.
- Recruit 20–30 consenting testers; use fictional account data, scripted tasks and a short usability questionnaire. Record real responses; do not invent feedback.
- Test mobile responsiveness, bad inputs, account isolation, prompt injection, unsupported questions, rate limits and dependency vulnerabilities before public deployment.
