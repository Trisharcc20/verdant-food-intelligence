
<div align="center">

# V E R D A N T

### Food Intelligence & Personalized Dietary Analysis

`Applied AI` · `Machine Learning` · `Knowledge Engineering`

*Know what you eat. Understand how you store it.*

---

**Python / FastAPI / React / Groq / Gemini / RAG / SQLite**

**Final Year Research Project · Group 26**

Department of Information Technology  
RCC Institute of Information Technology

</div>

---

## 01 — Project Overview

Verdant is a modular food intelligence platform
that combines structured nutritional data,
traditional Ayurvedic knowledge, experimental
machine learning and retrieval-augmented
generative AI within a unified application.

The system is designed around a hybrid intelligence
architecture where deterministic algorithms handle
structured decisions and cloud-based language models
provide contextual explanations.

Rather than requiring large-scale local AI training,
Verdant utilizes Groq and Google Gemini for
real-time cloud inference.

### Engineering Objectives

- Reduce local computational requirements.
- Integrate traditional knowledge into food decisions.
- Provide transparent, source-linked explanations.
- Explore personalized dietary recommendations.
- Evaluate lightweight machine learning algorithms.
- Support English and Bengali interactions.
- Maintain a modular and extensible architecture.

---

## 02 — System Architecture

```mermaid
flowchart TD
    U["USER"]
    UI["React Presentation Layer"]
    API["FastAPI Application Gateway"]

    U --> UI
    UI <--> API

    subgraph CORE["CORE APPLICATION SERVICES"]
        AUTH["Authentication"]
        FOOD["Food Intelligence"]
        DOSHA["Prakriti and Dosha"]
        PAIR["Viruddha Ahara"]
        INV["Inventory Management"]
    end

    API --> AUTH
    API --> FOOD
    API --> DOSHA
    API --> PAIR
    API --> INV

    subgraph DATA["DATA AND KNOWLEDGE LAYER"]
        DB[("SQLite / MongoDB Adapter")]
        KB[("Curated Knowledge Base")]
        RULE["Traditional Food Rules"]
    end

    AUTH --> DB
    FOOD --> DB
    INV --> DB
    DOSHA --> RULE
    PAIR --> RULE

    subgraph INTELLIGENCE["INTELLIGENCE LAYER"]
        ML["Experimental ML Engine"]
        RAG["Retrieval-Augmented Generation"]
        ROUTER["Hybrid AI Router"]
    end

    API --> ML
    API --> RAG

    RAG --> KB
    RAG --> ROUTER

    subgraph CLOUD["CLOUD INFERENCE"]
        GROQ["Groq API"]
        GEMINI["Google Gemini API"]
    end

    ROUTER --> GROQ
    ROUTER -. Fallback .-> GEMINI

    GROQ --> RESULT["Evidence-Linked Response"]
    GEMINI --> RESULT
    RAG --> RESULT

    RESULT --> API

    classDef primary fill:#173E35,color:#ffffff,stroke:#173E35,stroke-width:2px
    classDef service fill:#DFE9D8,color:#173E35,stroke:#789D87
    classDef database fill:#F6EBD2,color:#594722,stroke:#C9A96B
    classDef cloud fill:#E0EAF8,color:#17365D,stroke:#6488BC
    classDef output fill:#245846,color:#ffffff,stroke:#173E35

    class U,UI,API primary
    class AUTH,FOOD,DOSHA,PAIR,INV,ML,RAG,ROUTER service
    class DB,KB,RULE database
    class GROQ,GEMINI cloud
    class RESULT output
```

---

## 03 — Hybrid AI Intelligence Engine

Verdant uses a provider-independent inference layer.

Groq serves as the primary text-generation provider,
while Gemini is implemented as a secondary fallback.

When cloud generation is unavailable or a response
fails preliminary citation checks, the application
returns available local evidence.

### Animated Intelligence Pipeline

```mermaid
flowchart TD
    A["User Food Query"]
    B["Food Identification"]
    C["Structured Records"]
    D["Knowledge Retrieval"]
    E["Context and Prompt Construction"]
    F{"Cloud AI Enabled?"}
    G["Groq Inference"]
    H{"Generation Successful?"}
    I["Gemini Fallback"]
    J{"Generation Successful?"}
    K["Citation and Safety Checks"]
    L["Local Evidence Response"]
    M["Final Response"]

    A e1@--> B
    B e2@--> C
    C e3@--> D
    D e4@--> E
    E e5@--> F

    F -- Yes --> G
    F -- No --> L

    G --> H
    H -- Yes --> K
    H -- No --> I

    I --> J
    J -- Yes --> K
    J -- No --> L

    K -- Accepted --> M
    K -- Rejected --> L

    L e6@--> M

    classDef motion stroke:#52A675,stroke-width:3px,stroke-dasharray:8\,5,animation:dash 20s linear infinite
    class e1,e2,e3,e4,e5,e6 motion

    classDef primary fill:#173E35,color:#fff,stroke:#173E35
    classDef process fill:#DFE9D8,color:#173E35,stroke:#789D87
    classDef decision fill:#F6EBD2,color:#594722,stroke:#C9A96B
    classDef provider fill:#E0EAF8,color:#17365D,stroke:#6488BC

    class A,M primary
    class B,C,D,E,K,L process
    class F,H,J decision
    class G,I provider
```

### Provider Responsibilities

| Component | Responsibility |
|:---|:---|
| Groq | Primary real-time text generation |
| Gemini | Secondary generation fallback |
| Local RAG | Knowledge retrieval and evidence context |
| Prompt Engine | Language, grounding and response instructions |
| Citation Validator | Preliminary source identifier checks |
| Rule Engine | Repeatable traditional food decisions |
| Database | Structured food and application information |

Groq generation has been independently tested.
End-to-end hybrid AI verification and live Gemini
fallback validation remain ongoing.

---

## 04 — Request Lifecycle

```mermaid
sequenceDiagram
    autonumber

    actor User
    participant UI as React Frontend
    participant API as FastAPI
    participant DB as Food Records
    participant RAG as Retrieval Engine
    participant AI as AI Router
    participant Groq
    participant Gemini

    User->>UI: Enter food-related question
    UI->>API: Submit question
    API->>DB: Identify matching food
    DB-->>API: Available structured records
    API->>RAG: Retrieve relevant evidence
    RAG-->>API: Context and source identifiers

    alt Cloud AI enabled and evidence available
        API->>AI: Question and context
        AI->>Groq: Generate grounded response

        alt Groq succeeds
            Groq-->>AI: Generated explanation
        else Groq unavailable
            AI->>Gemini: Fallback request
            Gemini-->>AI: Response or error
        end

        AI-->>API: Generation result
        API->>API: Preliminary citation checks
    else Local retrieval mode
        API->>API: Prepare local evidence response
    end

    API-->>UI: Answer and sources
    UI-->>User: Display structured result
```

---

## 05 — Application Modules

| Module | Function | Status |
|:---|:---|:---:|
| Authentication | Registration and user sessions | Implemented |
| Food Catalog | Structured food information | Implemented |
| Nutrition Engine | Nutrient composition lookup | Implemented |
| Ayurveda Engine | Traditional food properties | Prototype |
| Prakriti Assessment | Dosha questionnaire | Prototype |
| Compatibility Engine | Viruddha Ahara rules | Prototype |
| Smart Inventory | Food and expiry tracking | Implemented |
| Freshness Laboratory | Experimental shelf-life estimates | Prototype |
| Ask Verdant | Knowledge-grounded assistant | Implemented |
| Groq Integration | Cloud text generation | Tested |
| Gemini Integration | Secondary provider | Pending validation |
| Semantic RAG | Multilingual vector retrieval | Planned |
| Visual Recognition | API-powered food identification | Planned |
| Conversation Memory | Persistent chat history | Planned |

---

## 06 — Ayurvedic Decision Engine

Traditional food properties are represented as
structured attributes rather than unstructured
AI-generated recommendations.

```mermaid
flowchart TD
    A["Food Selection"]
    B["Food Properties"]
    C["User Prakriti Profile"]

    B --> RASA["Rasa"]
    B --> GUNA["Guna"]
    B --> VIRYA["Virya"]
    B --> VIPAKA["Vipaka"]

    C --> VATA["Vata"]
    C --> PITTA["Pitta"]
    C --> KAPHA["Kapha"]

    A --> B

    RASA --> D["Deterministic Rule Engine"]
    GUNA --> D
    VIRYA --> D
    VIPAKA --> D

    VATA --> D
    PITTA --> D
    KAPHA --> D

    D --> E["Experimental Food Alignment Score"]

    E --> F["Suitable"]
    E --> G["In Moderation"]
    E --> H["Better to Limit"]

    classDef primary fill:#173E35,color:#fff
    classDef neutral fill:#DFE9D8,color:#173E35
    classDef positive fill:#D1EBD6,color:#245846
    classDef caution fill:#FFF0C2,color:#725500
    classDef limit fill:#F5DADA,color:#8A3030

    class A,D,E primary
    class B,C,RASA,GUNA,VIRYA,VIPAKA,VATA,PITTA,KAPHA neutral
    class F positive
    class G caution
    class H limit
```

These classifications represent experimental
traditional-knowledge alignment, not clinical
dietary prescriptions.

Independent Ayurvedic expert validation is pending.

---

## 07 — Machine Learning Research

The experimental research layer investigates
lightweight machine learning approaches for
food storage and shelf-life estimation.

### Model Development Pipeline

```mermaid
flowchart LR
    A["Dataset"]
    B["Data Cleaning"]
    C["Feature Engineering"]
    D["Food-Level Split"]
    E["Baseline"]
    F["Model Training"]
    G["Evaluation"]
    H["Model Selection"]
    I["FastAPI Inference"]

    A --> B --> C --> D
    D --> E
    D --> F
    E --> G
    F --> G
    G --> H --> I

    classDef primary fill:#173E35,color:#fff
    classDef process fill:#DFE9D8,color:#173E35
    classDef evaluation fill:#F6EBD2,color:#594722

    class A,I primary
    class B,C,D,E,F process
    class G,H evaluation
```

### Comparative Models

| Algorithm | Category |
|:---|:---|
| Median Baseline | Reference estimator |
| Ridge Regression | Regularized regression |
| Random Forest | Bagging ensemble |
| Extra Trees | Randomized ensemble |
| Gradient Boosting | Sequential boosting |
| XGBoost | Optimized gradient boosting |

<details>
<summary><b>Evaluation metrics and mathematical formulation</b></summary>

### Mean Absolute Error

$$
MAE = \frac{1}{n}\sum_{i=1}^{n}|y_i-\hat{y}_i|
$$

### Root Mean Squared Error

$$
RMSE = \sqrt{\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat{y}_i)^2}
$$

### Coefficient of Determination

$$
R^2 = 1-\frac{\sum_{i=1}^{n}(y_i-\hat{y}_i)^2}{\sum_{i=1}^{n}(y_i-\bar{y})^2}
$$

Classification experiments additionally use:

- Macro-F1
- Micro-F1

Food-level splitting is used to investigate
generalization to previously unseen foods.

</details>

Initial experiments use explicitly labeled synthetic
data. Poor generalization to unseen foods remains
an important research limitation.

These models must not be interpreted as validated
food-safety or spoilage detection systems.

---

## 08 — Technology Stack

```text
PRESENTATION
    React
    JavaScript
    Responsive CSS

APPLICATION
    Python
    FastAPI
    Uvicorn
    REST APIs

ARTIFICIAL INTELLIGENCE
    Groq API
    Google Gemini API
    Prompt Engineering
    Retrieval-Augmented Generation

MACHINE LEARNING
    NumPy
    Scikit-learn
    XGBoost
    Joblib

DATA MANAGEMENT
    SQLite
    MongoDB Adapter
    Structured JSON
    Curated Knowledge Base

ENGINEERING
    Git
    GitHub
    Pytest
    GitHub Actions
    Docker
```

---

## 09 — Repository Architecture

```text
verdant-food-intelligence/
│
├── .github/
│   └── workflows/
│
├── backend/
│   ├── main.py
│   ├── config.py
│   ├── store.py
│   ├── ai_service.py
│   └── .env.example
│
├── frontend/
│   ├── index.html
│   ├── app.js
│   ├── styles.css
│   └── vendor/
│
├── data/
│   ├── foods.json
│   ├── rules.json
│   └── SOURCES.md
│
├── ml/
│   ├── train.py
│   └── property_experiment.py
│
├── rag/
│   ├── service.py
│   ├── knowledge.json
│   └── eval.py
│
├── notebooks/
├── docs/
├── tests/
│
├── requirements.txt
├── requirements-research.txt
├── Dockerfile
├── compose.yaml
├── setup-windows.bat
├── start-windows.bat
├── .gitignore
└── README.md
```

---

## 10 — Installation and Execution

### Prerequisites

| Requirement | Recommendation |
|:---|:---|
| Python | 3.11 or 3.12 |
| Git | Installed |
| Database | SQLite for local execution |
| Internet | Required for cloud AI |
| API Credentials | Groq and optionally Gemini |

### Clone the Repository

```bash
git clone https://github.com/Trisharcc20/verdant-food-intelligence.git
cd verdant-food-intelligence
```

### Create Virtual Environment

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
set PYTHONUTF8=1
```

### Install Dependencies

```cmd
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Configure Environment

```cmd
copy backend\.env.example backend\.env
notepad backend\.env
```

Configure your own credentials:

```dotenv
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=qwen/qwen3.8-27b

GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=your_supported_gemini_model

AI_PROVIDER=groq
RAG_ENGINE=local

MONGO_URI=
MONGO_DB=verdant

COOKIE_SECURE=false
```

API credentials:

- [Groq Developer Console](https://console.groq.com/keys)
- [Google AI Studio](https://aistudio.google.com/apikey)

> Never commit real API credentials.
> Keep them exclusively in your private environment file.

### Prepare Experimental Models

```cmd
python -m ml.train
```

### Launch Application

```cmd
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

### Local Services

| Service | Endpoint |
|:---|:---|
| Application | http://127.0.0.1:8000 |
| Swagger Documentation | http://127.0.0.1:8000/docs |
| System Health | http://127.0.0.1:8000/api/health |

---

## 11 — API Reference

| Method | Endpoint | Description |
|:---:|:---|:---|
| GET | `/api/health` | Application health |
| GET | `/api/foods` | Food catalog |
| GET | `/api/questions` | Prakriti questionnaire |
| GET | `/api/me` | Current user profile |
| GET | `/api/metrics` | Experimental ML metrics |
| POST | `/api/predict` | Shelf-life simulation |
| POST | `/api/ask` | Knowledge-grounded assistant |

For complete request schemas and authentication
requirements, refer to the Swagger documentation.

<details>
<summary><b>Example assistant request</b></summary>

```json
{
    "question": "What is the nutrition of apple?",
    "use_gemini": true
}
```

The existing `use_gemini` field is retained for
compatibility with the current interface. It enables
the hybrid cloud-generation pathway.

</details>

---

## 12 — Data Sources

| Resource | Application |
|:---|:---|
| [USDA FoodData Central](https://fdc.nal.usda.gov/) | Nutritional composition |
| [FoodKeeper](https://www.foodsafety.gov/keep-food-safe/foodkeeper-app) | Storage guidance |
| Indian Food Composition Tables | Indian food research |
| Traditional Ayurvedic literature | Traditional food properties |
| Synthetic experimental datasets | ML methodology development |

The initial food catalog contains illustrative records.

Expanded data ingestion, source-level verification,
licensing review and expert validation are ongoing.

---

## 13 — Testing and Continuous Integration

```mermaid
flowchart LR
    A["Local Changes"]
    B["Git Commit"]
    C["GitHub Push"]
    D["GitHub Actions"]
    E["Install Dependencies"]
    F["Automated Tests"]
    G{"Tests Passed?"}
    H["Successful Build"]
    I["Review and Fix"]

    A --> B --> C --> D --> E --> F --> G
    G -- Yes --> H
    G -- No --> I
    I --> A

    classDef primary fill:#173E35,color:#fff
    classDef process fill:#DFE9D8,color:#173E35
    classDef pass fill:#D1EBD6,color:#245846
    classDef fail fill:#F5DADA,color:#8A3030

    class A,D primary
    class B,C,E,F,G process
    class H pass
    class I fail
```

### Run Automated Tests

```cmd
python -m pip install pytest
python -m pytest -q tests
```

External API credentials should not be required
for offline automated tests.

---

## 14 — Security and Privacy

```text
Application Credentials
        |
        v
Private backend/.env
        |
        v
Backend Configuration
        |
        v
Authorized Cloud API Requests
```

Security considerations:

- Environment files excluded from version control.
- Password hashing and session management.
- Account-specific inventory access.
- Local database and runtime exclusions.
- Cloud inference consent.
- Provider rate-limit handling.
- Local evidence fallback.

Cloud AI providers may receive questions and
retrieved evidence when cloud inference is enabled.

Sensitive personal or medical information should
not be submitted.

---

## 15 — Development Roadmap

- [x] Full-stack application architecture
- [x] Authentication and user management
- [x] Structured food catalog
- [x] Nutrition information retrieval
- [x] Prakriti and Dosha assessment
- [x] Traditional food compatibility
- [x] Inventory and expiry tracking
- [x] Experimental ML pipeline
- [x] Local knowledge retrieval
- [x] Groq generation service
- [x] Gemini fallback implementation
- [ ] End-to-end hybrid AI validation
- [ ] Expanded verified food datasets
- [ ] English and Bengali semantic retrieval
- [ ] API-powered food image recognition
- [ ] Persistent conversational memory
- [ ] Advanced personalization
- [ ] Electrochemical sensor integration
- [ ] Independent expert evaluation
- [ ] Production cloud deployment

---

## 16 — Research Limitations

Verdant is currently an academic research prototype.

The project acknowledges the following limitations:

- Initial catalog records are illustrative.
- Shelf-life experiments use synthetic data.
- Ayurvedic rules require expert validation.
- AI-generated explanations may contain errors.
- Citation checks cannot guarantee factual accuracy.
- Cloud inference depends on provider availability.
- Real-world food safety cannot be established
  through the current application.

The platform does not provide medical diagnosis,
treatment recommendations or food safety guarantees.

---

## 17 — Project Contributors

### Group 26

| Contributor |
|:---|
| Akash Bhattacharjee |
| Trisha Chakrabarti |
| Sandipan Das |
| Tirthankar Tirtha Debnath |

### Faculty Supervisor

**Dr. Dipan Bandyopadhyay**

Assistant Professor  
Department of Information Technology  
RCC Institute of Information Technology

---

## 18 — Contribution Workflow

```bash
git checkout -b feature/module-name

git add .

git commit -m "feat: implement module improvement"

git push -u origin feature/module-name
```

Contributions should include meaningful commit
messages, appropriate documentation and reproducible
testing.

### Commit Convention

```text
feat:      New functionality
fix:       Bug correction
docs:      Documentation improvement
refactor:  Internal code restructuring
test:      Automated testing
chore:     Development maintenance
```

---

## 19 — License and Academic Use

A distribution license has not yet been selected.

Third-party datasets, libraries and software remain
subject to their respective licenses.

---

<div align="center">

# V E R D A N T

**Food Intelligence · Knowledge Engineering · Applied AI**

Research-driven development by Group 26

Department of Information Technology  
RCC Institute of Information Technology

</div>
