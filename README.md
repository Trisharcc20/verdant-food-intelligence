

<div align="center">



\# VERDANT



\### Intelligent Food Analysis \& Personalized Dietary Guidance



\*Know what you eat. Understand how you store it.\*



!\[Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)

!\[FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge\&logo=fastapi\&logoColor=white)

!\[React](https://img.shields.io/badge/React-20232A?style=for-the-badge\&logo=react\&logoColor=61DAFB)

!\[Groq](https://img.shields.io/badge/Groq-F55036?style=for-the-badge)

!\[Gemini](https://img.shields.io/badge/Gemini-4285F4?style=for-the-badge\&logo=google\&logoColor=white)

!\[Scikit Learn](https://img.shields.io/badge/Scikit\_Learn-F7931E?style=for-the-badge\&logo=scikitlearn\&logoColor=white)

!\[SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge\&logo=sqlite\&logoColor=white)



!\[Status](https://img.shields.io/badge/Status-Active\_Development-245846)

!\[Research](https://img.shields.io/badge/Project-Academic\_Research-C9A96B)

!\[Languages](https://img.shields.io/badge/Languages-English\_%26\_Bengali-blue)



\*\*A hybrid AI-powered food intelligence platform\*\*



Final Year Project | Group 26  

Department of Information Technology  

RCC Institute of Information Technology



</div>



\---



\## Overview



Verdant is a modular food intelligence platform designed

to integrate nutritional analysis, traditional Ayurvedic

knowledge, personalized food guidance, experimental

machine learning and retrieval-augmented generation

within a unified web application.



The system combines structured food records,

deterministic decision rules, lightweight predictive

models and cloud-based generative AI.



Verdant uses Groq and Google Gemini for cloud inference,

reducing the requirement for computationally expensive

local language model training.



\## Research Motivation



Conventional food applications primarily focus on

individual problems such as calorie tracking,

nutrition information or food storage.



Verdant investigates an integrated approach that connects

these capabilities with traditional food compatibility,

personalized dietary guidance and source-linked

AI explanations.



\## Key Features



| Module | Capability |

|---|---|

| Food Intelligence | Search and explore food composition |

| Nutrition Analysis | Structured nutritional information |

| Ayurveda Engine | Rasa, Guna, Virya and Vipaka |

| Prakriti Assessment | Questionnaire-based Dosha profiling |

| Food Compatibility | Traditional Viruddha Ahara checking |

| Smart Inventory | Food storage and expiry management |

| Freshness Laboratory | Experimental shelf-life estimation |

| Ask Verdant | Retrieval-augmented AI explanations |

| Hybrid AI Router | Groq generation and Gemini fallback |

| Research Dashboard | Model comparison and evaluation |

| Authentication | Individual user accounts |



\## System Architecture



```mermaid

flowchart TD

&#x20;   U\["User"]

&#x20;   UI\["React Application"]

&#x20;   API\["FastAPI Backend"]



&#x20;   U --> UI

&#x20;   UI <--> API



&#x20;   API --> AUTH\["Authentication"]

&#x20;   API --> FOOD\["Food Intelligence"]

&#x20;   API --> ML\["Machine Learning"]

&#x20;   API --> RULE\["Ayurvedic Rule Engine"]

&#x20;   API --> INV\["Smart Inventory"]

&#x20;   API --> RAG\["Knowledge Retrieval"]



&#x20;   AUTH <--> DB\[("Application Database")]

&#x20;   FOOD <--> DB

&#x20;   INV <--> DB



&#x20;   ML --> MODEL\["Experimental Models"]

&#x20;   RULE --> KNOWLEDGE\["Traditional Food Rules"]



&#x20;   RAG --> KB\[("Knowledge Base")]

&#x20;   RAG --> ROUTER\["Hybrid AI Router"]



&#x20;   ROUTER --> GROQ\["Groq API"]

&#x20;   ROUTER -. Fallback .-> GEMINI\["Gemini API"]

&#x20;   ROUTER --> LOCAL\["Local Evidence"]



&#x20;   GROQ --> RESULT\["Source-Linked Response"]

&#x20;   GEMINI --> RESULT

&#x20;   LOCAL --> RESULT



&#x20;   RESULT --> API



&#x20;   classDef primary fill:#173E35,color:#fff,stroke:#173E35

&#x20;   classDef service fill:#DFE9D8,color:#173E35,stroke:#789D87

&#x20;   classDef storage fill:#F6EBD2,color:#594722,stroke:#C9A96B



&#x20;   class U,UI,API,RESULT primary

&#x20;   class AUTH,FOOD,ML,RULE,INV,RAG,ROUTER,GROQ,GEMINI,LOCAL service

&#x20;   class DB,MODEL,KNOWLEDGE,KB storage

```



\## Hybrid AI Workflow



```mermaid

flowchart TD

&#x20;   A\["User Question"]

&#x20;   B\["Food Identification"]

&#x20;   C\["Structured Data Retrieval"]

&#x20;   D\["Knowledge Base Retrieval"]

&#x20;   E\["Context-Aware Prompt"]

&#x20;   F{"Cloud AI Enabled?"}

&#x20;   G\["Groq Inference"]

&#x20;   H{"Generation Successful?"}

&#x20;   I\["Gemini Fallback"]

&#x20;   J{"Generation Successful?"}

&#x20;   K\["Citation and Safety Checks"]

&#x20;   L\["Local Evidence Response"]

&#x20;   M\["Final Response"]



&#x20;   A --> B --> C --> D --> E --> F

&#x20;   F -- Yes --> G --> H

&#x20;   F -- No --> L

&#x20;   H -- Yes --> K

&#x20;   H -- No --> I --> J

&#x20;   J -- Yes --> K

&#x20;   J -- No --> L

&#x20;   K -- Accepted --> M

&#x20;   K -- Rejected --> L

&#x20;   L --> M



&#x20;   classDef green fill:#173E35,color:#fff

&#x20;   classDef sage fill:#DFE9D8,color:#173E35

&#x20;   class A,M green

&#x20;   class B,C,D,E,G,I,K,L sage

```



\### AI Engineering Approach



\- Cloud-based generative AI inference

\- English and Bengali prompt engineering

\- Automatic catalog food identification

\- Evidence-grounded response generation

\- Dual-provider fallback architecture

\- Local retrieval when cloud services fail

\- Structured nutrition data integration

\- Citation checks and uncertainty disclosure

\- API credentials managed through environment variables



Groq generation has been tested independently.

End-to-end hybrid RAG and Gemini fallback validation

remain ongoing.



\## Technology Stack



| Layer | Technologies |

|---|---|

| Frontend | React, JavaScript, CSS |

| Backend | Python, FastAPI |

| Database | SQLite |

| Database Extension | MongoDB adapter |

| Machine Learning | Scikit-learn, XGBoost |

| Generative AI | Groq, Google Gemini |

| Retrieval | Local RAG pipeline |

| API Communication | REST, HTTPX |

| Model Serialization | Joblib |

| Testing | Pytest |

| Deployment Configuration | Docker |

| Version Control | Git, GitHub |



\## Repository Structure



```text

verdant-food-intelligence/

|

|-- backend/

|   |-- main.py

|   |-- config.py

|   |-- store.py

|   |-- ai\_service.py

|   |-- .env.example

|

|-- frontend/

|   |-- index.html

|   |-- app.js

|   |-- styles.css

|   |-- mark.svg

|   |-- vendor/

|

|-- data/

|   |-- foods.json

|   |-- rules.json

|   |-- SOURCES.md

|

|-- ml/

|   |-- train.py

|   |-- property\_experiment.py

|

|-- rag/

|   |-- service.py

|   |-- knowledge.json

|   |-- eval.py

|

|-- notebooks/

|-- tests/

|-- docs/

|-- .github/

|

|-- requirements.txt

|-- requirements-research.txt

|-- Dockerfile

|-- compose.yaml

|-- setup-windows.bat

|-- start-windows.bat

|-- .gitignore

|-- README.md

```



\## Machine Learning Research



The experimental shelf-life prediction pipeline

compares multiple regression algorithms.



| Model | Research Purpose |

|---|---|

| Median Baseline | Reference performance |

| Ridge Regression | Regularized linear regression |

| Random Forest | Ensemble-based prediction |

| Extra Trees | Randomized ensemble prediction |

| Gradient Boosting | Sequential ensemble learning |

| XGBoost | Optimized gradient boosting |



\### Evaluation Metrics



\- Mean Absolute Error (MAE)

\- Root Mean Squared Error (RMSE)

\- Coefficient of Determination (R-squared)

\- Macro-F1

\- Micro-F1



\### Experimental Pipeline



```mermaid

flowchart LR

&#x20;   A\["Data Collection"]

&#x20;   B\["Preprocessing"]

&#x20;   C\["Food-Level Split"]

&#x20;   D\["Baseline"]

&#x20;   E\["ML Models"]

&#x20;   F\["Evaluation"]

&#x20;   G\["Model Selection"]

&#x20;   H\["API Inference"]



&#x20;   A --> B --> C

&#x20;   C --> D --> F

&#x20;   C --> E --> F

&#x20;   F --> G --> H



&#x20;   classDef green fill:#173E35,color:#fff

&#x20;   class A,H green

```



Initial experiments use explicitly labeled synthetic

data. Their results demonstrate the research pipeline,

not validated real-world food freshness prediction.



\## Data Sources



| Resource | Purpose |

|---|---|

| \[USDA FoodData Central](https://fdc.nal.usda.gov/) | Nutritional composition |

| \[USDA FoodKeeper](https://www.foodsafety.gov/keep-food-safe/foodkeeper-app) | Food storage guidance |

| Indian Food Composition Tables | Indian food composition |

| Traditional Ayurvedic literature | Traditional knowledge |

| Synthetic experimental data | ML pipeline development |



The initial catalog contains illustrative records.

Expanded dataset ingestion, licensing verification,

source attribution and expert validation are ongoing.



\## Installation and Setup



\### Prerequisites



\- Python 3.11 or 3.12 recommended

\- Git

\- Internet connection for cloud inference

\- Groq API key

\- Google Gemini API key for fallback



\### 1. Clone the Repository



```bash

git clone https://github.com/Trisharcc20/verdant-food-intelligence.git

cd verdant-food-intelligence

```



\### 2. Create a Virtual Environment



```cmd

python -m venv .venv

.venv\\Scripts\\activate.bat

set PYTHONUTF8=1

```



\### 3. Install Dependencies



```cmd

python -m pip install -r requirements.txt

```



\### 4. Configure Environment Variables



```cmd

copy backend\\.env.example backend\\.env

notepad backend\\.env

```



Configure your own API credentials:



```dotenv

GROQ\_API\_KEY=your\_groq\_api\_key

GROQ\_MODEL=qwen/qwen3.8-27b



GEMINI\_API\_KEY=your\_gemini\_api\_key

GEMINI\_MODEL=your\_supported\_gemini\_model



AI\_PROVIDER=groq

RAG\_ENGINE=local

MONGO\_URI=

MONGO\_DB=verdant

COOKIE\_SECURE=false

```



API credentials are available from:



\- \[Groq Developer Console](https://console.groq.com/keys)

\- \[Google AI Studio](https://aistudio.google.com/apikey)



Never commit actual API credentials.



\### 5. Prepare Experimental ML Models



```cmd

python -m ml.train

```



\### 6. Run the Application



```cmd

python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000

```



\### Application Endpoints



| Service | URL |

|---|---|

| Verdant Application | http://127.0.0.1:8000 |

| Swagger Documentation | http://127.0.0.1:8000/docs |

| System Health | http://127.0.0.1:8000/api/health |



\## Security and Privacy



\- Private API credentials excluded from Git

\- Public environment configuration template

\- Password hashing and session management

\- Account-specific inventory records

\- Local database and runtime exclusions

\- Cloud AI consent controls

\- API usage and quota management



Cloud inference may transmit questions and retrieved

evidence to the configured AI provider. Users should

not submit sensitive personal or medical information.



\## Development Roadmap



\- \[x] Full-stack web application

\- \[x] Food intelligence catalog

\- \[x] User authentication

\- \[x] Food inventory management

\- \[x] Prakriti and Dosha questionnaire

\- \[x] Traditional food compatibility

\- \[x] Experimental shelf-life models

\- \[x] Local knowledge retrieval

\- \[x] Groq text generation service

\- \[x] Gemini fallback implementation

\- \[ ] End-to-end hybrid AI verification

\- \[ ] Expanded verified food datasets

\- \[ ] Semantic vector search

\- \[ ] API-powered food image recognition

\- \[ ] Persistent conversation history

\- \[ ] Advanced personalized recommendations

\- \[ ] Electrochemical sensor integration

\- \[ ] Independent expert validation

\- \[ ] Production deployment



\## Future Scope



Verdant is designed for further research into

multimodal food intelligence, API-powered visual

recognition, environmental data fusion, multilingual

semantic retrieval and scalable dietary guidance.



\## Project Contributors



\### Group 26



| Name |

|---|

| Akash Bhattacharjee |

| Trisha Chakrabarti |

| Sandipan Das |

| Tirthankar Tirtha Debnath |



\### Faculty Guide



\*\*Dr. Dipan Bandyopadhyay\*\*



Assistant Professor  

Department of Information Technology  

RCC Institute of Information Technology



\## Contribution Guidelines



Team members should use independent feature branches,

meaningful commits and reproducible testing.



```bash

git checkout -b feature/module-name

git add .

git commit -m "feat: implement module improvement"

git push -u origin feature/module-name

```



\## Research Disclaimer



Verdant is an academic research prototype.



Traditional Ayurvedic knowledge is not equivalent

to clinically established medical evidence.



Experimental predictions and AI-generated responses

must not be used to determine food safety, diagnose

medical conditions or replace professional advice.



\## License



A project distribution license has not yet been selected.

Third-party software and datasets remain subject to

their respective licenses.



\---



<div align="center">



\### VERDANT



\*\*Food Intelligence | Applied AI | Research Engineering\*\*



Developed by Group 26  

RCC Institute of Information Technology



</div>



