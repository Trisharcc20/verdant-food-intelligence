from pathlib import Path
import os
ROOT = Path(__file__).resolve().parents[1]
# Environment variables take precedence over local .env.
for line in (ROOT/'backend'/'.env').read_text(encoding='utf-8-sig').splitlines() if (ROOT/'backend'/'.env').exists() else []:
    if '=' in line and not line.lstrip().startswith('#'):
        key, value = line.split('=',1); os.environ.setdefault(key.strip(),value.strip().strip('"').strip("'"))
DATA = ROOT/'data'
DB_PATH = Path(os.getenv('DATABASE_PATH', str(ROOT/'runtime'/'verdant.db')))
MONGO_URI = os.getenv('MONGO_URI','')
GEMINI_KEY = os.getenv('GEMINI_API_KEY','')
GEMINI_MODEL = os.getenv('GEMINI_MODEL','gemini-3.8-flash')
