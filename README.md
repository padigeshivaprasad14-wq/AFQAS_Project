# AFQAS – Farmer Query Support and Advisory System

## Features in this starter
- Farmer registration/login with password hashing
- MySQL farmer and query storage
- Agricultural query intent routing and a small starter knowledge base
- Weather lookup using OpenWeather (API key required)
- Crop image upload and optional Keras inference hook
- JSON advisory endpoint

## Setup (Windows / VS Code)
1. Install Python 3.10+, MySQL Server and MySQL Workbench.
2. In Workbench, open and execute `schema.sql`.
3. Open this folder in VS Code terminal:
   `python -m venv venv`
4. PowerShell: `venv\\Scripts\\Activate.ps1` (CMD: `venv\\Scripts\\activate`)
5. `pip install -r requirements.txt`
6. Copy `.env.example` to `.env`. Add MySQL password and a long random SECRET_KEY. Add WEATHER_API_KEY if you want weather lookup. Never upload `.env` to GitHub.
7. Run `python app.py`.
8. Open `http://127.0.0.1:5000`.

## Test
Register -> login -> dashboard -> ask "My tomato leaves have yellow spots" -> try irrigation/fertilizer questions -> configure weather API -> upload a crop image. Without a trained CNN, the app must state that no diagnosis was made.

## Folder guide
- `app.py`: Flask routes
- `config.py`: MySQL connection
- `services/advisory.py`: intent matching and starter knowledge base
- `services/weather.py`: external weather API
- `services/disease.py`: optional CNN inference
- `templates/`: HTML pages
- `static/css/`: styles
- `schema.sql`: MySQL schema and sample row
- `train_intent_model.py`: optional supervised NLP baseline
- `models/`: trained model location

## Report features to add in later phases
The report also proposes RAG/vector search, a fully trained CNN, multilingual voice input/output, IoT sensors, predictive analytics, market-price integration, admin management, deployment and scaling. Those are not falsely represented as finished here; each needs datasets, credentials, hardware and validation.

Agricultural safety: this educational prototype is not a substitute for an agricultural expert. Verify pesticide, fertilizer and disease-treatment advice with a qualified local source.
