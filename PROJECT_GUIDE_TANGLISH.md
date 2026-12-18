# Smart Water AI — Project Guide (Tanglish)

Indha document **Smart Water AI** project-oda complete overview, folder structure, and pudhu system-la clone panni epdi run pannanum nu step-by-step-aa explain pannudhu.

---

## 1. Indha Project Enna Pannudhu? (Project Overview)

**Smart Water AI** oru Machine Learning + Web Dashboard project. Idhu oru district-oda:
- **Rainfall** (`Rainfall_mm`)
- **Groundwater Level** (`Groundwater_Level_m`)
- **Water Storage %** (`Water_Storage_Percent`)
- **Water Demand** (`Water_Demand_MLD`)

indha 4 inputs-aiyum vachu **Water Availability %** evlo irukkum nu predict pannum, adhu high/moderate/low scarcity risk-aa nu sollum, and suggestions-um kudukkum. Adhoda:
- Prediction history-a **SQLite database** (`backend/water_database.db`) la save pannum.
- Oru simple **rule-based Chatbot** (`backend/chatbot.py`) irukku.
- **FastAPI** backend + **HTML/CSS/JS** frontend (`frontend/index.html`) use pannirukku.

---

## 2. Folder & File Structure

- `backend/` — Backend API, database, chatbot, and helper scripts:
  - `api.py` — Main FastAPI server (`/` home, `/predict` prediction, `/history` saved history).
  - `database.py` — SQLite database (`water_database.db`) create panni predictions-a save pannum.
  - `chatbot.py` — Simple keyword-based water assistant chatbot.
  - `main.py`, `predict.py`, `train_model.py`, `availability_prediction.py`, `water_prediction.py`, `check_dataset.py`, `view_history.py` — Training, testing, and helper scripts.
- `ml_models/` — Trained ML models:
  - `availability_model.pkl` — `api.py` load panra main RandomForest model.
  - `availability_model.py` — `dataset/water_availability.csv`-a vachu model-a train panni `.pkl` save panra script.
  - `water_model.pkl` — Another saved model file.
- `dataset/`
  - `water_availability.csv` — Model training-ku use panra dataset.
- `frontend/`
  - `index.html` — Browser-la open aagura dashboard UI.
- `requirement.txt` — Install panna vendiya Python packages list.
- `start.bat` — Windows-la oru click-la `.venv` activate panni, packages check panni, frontend + backend-a start panra script.

---

## 3. Pudhu System-la Clone Panna Enna Pannanum? (Step-by-Step Setup)

Neenga vera laptop/PC-la indha project-a `git clone` panni run panna keela irukura steps-a follow pannunga:

### Step 1: Prerequisites Check Pannunga
1. **Python** install aagirukkanum (Python 3.10 or 3.11+ recommended).
   - Check panna terminal-la: `python --version`
2. **Git** install aagirukkanum (repo clone panna).

### Step 2: Project-a Clone Pannunga
```bash
git clone <your-repo-url>
cd smart_water_ai
```

### Step 3: Virtual Environment (`.venv`) Create & Activate Pannunga
Pudhu system-la `.venv` folder irukkadhu (Git-la ignore panniruppom). So neenga pudhusa create pannanum:

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
*(PowerShell-la execution policy error vandha, Command Prompt `cmd` open panni `.venv\Scripts\activate.bat` run pannunga.)*

**Mac / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 4: Required Packages Install Pannunga
`.venv` activate aanadhukku apram, `requirement.txt`-la irukura packages-a install pannunga:
```bash
pip install -r requirement.txt
```
Idhu keela irukura packages-a install pannum:
- `fastapi`
- `uvicorn`
- `pydantic`
- `joblib`
- `pandas`
- `scikit-learn`

*(Note: File peru `requirement.txt` nu irukku, `requirements.txt` illa — adha gnabagam vachukonga!)*

### Step 5: Project-a Run Pannunga

#### Option A: Easy Way (Windows Only)
Project folder-la irukura `start.bat` file-a double-click pannunga (or terminal-la `.\start.bat` run pannunga). Adhuve:
1. `.venv` irundha activate pannum.
2. `fastapi` illana `requirement.txt`-la irundhu install pannum.
3. `frontend/index.html`-a browser-la open pannum.
4. Backend server-a `http://127.0.0.1:8000`-la start pannum.

#### Option B: Manual Way (Windows / Mac / Linux)
1. Terminal-la (`.venv` active-aa irukkumbodhu) backend server-a start pannunga:
   ```bash
   python -m uvicorn backend.api:app --host 127.0.0.1 --port 8000 --reload
   ```
2. Browser-la `http://127.0.0.1:8000` open panni `"Smart Water Availability API is Running!"` nu varudhaa nu check pannunga.
   - API docs paakka: `http://127.0.0.1:8000/docs`
3. `frontend/index.html` file-a browser-la open pannunga (double-click or drag & drop to Chrome/Edge).

---

## 4. Optional: Model-a Re-train Pannanum na?

Already `ml_models/availability_model.pkl` repo-la irundha re-train panna thevai illa. Aana dataset update panni pudhu model create pannanum na:
```bash
python ml_models/availability_model.py
```

---

## 5. Common Errors & Fixes (Troubleshooting)

- **`ModuleNotFoundError: No module named 'fastapi'` (or `pandas`, `sklearn`)**:
  - `.venv` activate pannama run panniruppinga. `.venv` activate panni `pip install -r requirement.txt` run pannunga.
- **`uvicorn` command not found**:
  - Direct `uvicorn` ku badhila `python -m uvicorn backend.api:app --reload` nu run pannunga.
- **Frontend-la API connect aagala**:
  - Backend server (`http://127.0.0.1:8000`) terminal-la run aagudhaa nu check pannunga. Server stop aayiduchuna frontend work aagadhu.
