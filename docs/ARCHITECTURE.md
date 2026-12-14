# Architecture and engineering specification

## Goal
1. Give food-specific reference composition and traditional property information in one workspace.
2. Track purchased items and remind users about their own entered dates.
3. Apply traditional pairing rules and a transparent illustrative profile score.
4. Explore regression models under food-group isolation, without claiming actual food safety.
5. Explain through retrieved evidence and optionally Gemini, keeping numeric data outside generated text.
6. Enable staged extension to real data, validated image recognition and sensor acquisition.

## System view
```mermaid
flowchart LR
    U[Browser user] --> R[React interface]
    R --> A[FastAPI API]
    A --> S[Session and authorization]
    A --> D[SQLite or MongoDB adapter]
    D --> C[(Users, sessions, foods, inventory)]
    A --> V[Traditional rule and profile engine]
    V --> W[Rule JSON and food properties]
    A --> M[Shelf regression service]
    M --> J[Locally trained model artifact]
    A --> N[Date reminder calculation]
    A --> T[Structured facts functions]
    A --> Q[Evidence retrieval service]
    K[Curated source notes] --> E[TF-IDF or optional multilingual embeddings]
    E --> I[In-memory vector index]
    I --> Q
    Q --> G[Optional Gemini generation]
    T --> O[Source-linked answer assembly]
    Q --> O
    G --> O
    O --> R
```

## Logical data entities (physical implementation uses JSON record envelopes)
```mermaid
erDiagram
 USER ||--o{ SESSION : authenticates
 USER ||--o| PROFILE : owns
 USER ||--o{ INVENTORY : owns
 FOOD ||--o{ INVENTORY : references
 FOOD ||--|| NUTRITION : has
 FOOD ||--|| AYURVEDA : has
 INVENTORY ||--o| NOTIFICATION : derives
 FOOD ||--o{ RULE_MEMBER : joins
 VIRUDDHA_RULE ||--|{ RULE_MEMBER : contains
 USER { string email PK }
 PROFILE { string user_email FK }
 FOOD { string id PK }
 INVENTORY { string id PK }
 NOTIFICATION { string inventory_id FK }
```
Profile is embedded in users, nutrition and Ayurveda embedded in food; notification is a derived view, not persisted; rules are JSON. The adapter stores users, sessions, foods and inventory collections/record kinds. Catalog is loaded from JSON on startup and read from in-memory immutable objects in this version; not a fully database-backed searchable catalog. A production revision should use indexed database reads, pagination, provenance fields, migration and role-based administration.

## Request flow
```mermaid
flowchart TD
 A[Search food] --> B[Resolve canonical food ID]
 B --> C[Get structured record]
 C --> D{User profile exists?}
 D -->|Yes| E[Deterministic demo score]
 D -->|No| F[Show profile invitation]
 E --> G[Render with evidence status]
 F --> G
 H[Ask assistant] --> I[Validate question and medical boundary]
 I --> J[Retrieve source passages and matching structured facts]
 J --> K{Optional Gemini enabled and budget available?}
 K -->|Yes| L[Generate with evidence only]
 K -->|No| M[Extractive evidence]
 L --> N[Check citation IDs]
 N --> O[Return evidence plus separate facts]
 M --> O
```

## Endpoints
| Method | Path | Access |
|---|---|---|
| GET | /api/health, /api/foods, /api/foods/{id} | Public |
| POST | /api/register, /api/login, /api/logout | Session creation/termination |
| GET | /api/me | Session |
| GET / PUT | /api/questions / /api/profile | Public / session |
| GET | /api/score/{id} | Session |
| GET / POST | /api/inventory | Session |
| PUT / DELETE | /api/inventory/{id} | Owner only |
| GET | /api/notifications | Session |
| POST | /api/combinations, /api/predict | Public research demo |
| GET | /api/metrics | Public |
| POST | /api/ask | Session; opt-in API |

## Design choices
- Same-origin web/API avoids unnecessary CORS and keeps key server-side.
- PBKDF2 600,000 rounds, random salt and opaque 7-day cookie sessions; store token digest, not token. Prototype does not implement password reset, email verification, account deletion or robust auth throttling. Use local-only or trusted test accounts until hardened.
- Model fitting selects by validation MAE, not test scores. Never load untrusted joblib files. Model service is separate from data persistence.
- RAG: six source-linked paraphrases, not scraped copyrighted translations. Citation IDs are mechanical guardrails, not semantic verification. Local mode has limited multilingual matching and returns English evidence; Gemini can generate multilingual wording but requires independent grading.
- No personal profile or inventory is sent to Gemini automatically; only user-entered question and retrieved public notes. The app warns against personal information. Rate budget is in process (5/minute, 40/day) and resets on restart.
- Sensor/CV extension: define immutable observation records with device ID, timestamp, calibration version, units and sample ID; pair with independently measured laboratory labels, benchmark modality ablation, validate calibration and uncertainty. Do not infer contaminants from appearance or general humidity data.
