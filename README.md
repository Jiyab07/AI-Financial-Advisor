## AI Financial Advisor

An AI-powered financial planning and analysis platform built with **Python**, **Flask**, **Streamlit**, **Plotly**, and **Google Gemini**.

The system analyzes a user's financial profile (income, expenses, savings, debts, and goals), computes key financial ratios, and generates structured financial advice using Gemini.

### Architecture Overview

- **Frontend (`frontend/dashboard.py`)**
  - Streamlit dashboard for user interaction.
  - Collects user inputs and calls the Flask backend API.
  - Renders interactive charts with Plotly (income vs expenses, savings progress, debt ratio, goal progress).

- **Backend (`backend/api.py`)**
  - Flask REST API with endpoints:
    - `POST /analyze_finances` – compute financial ratios and rule-based analysis.
    - `POST /goal_planner` – calculate required monthly savings and goal plan.
    - `POST /ai_advice` – call Gemini to generate structured financial advice.

- **Domain / Analytics**
  - `backend/financial_analysis.py`
    - Pure functions and dataclasses to compute:
      - Savings rate
      - Expense ratio
      - Debt-to-income ratio
    - Generates human-readable:
      - Financial health summary
      - Budget improvement suggestions
      - Debt management strategies
      - Savings improvement plan
  - `backend/goal_planner.py`
    - Computes monthly savings required for a goal:
      - `monthly_saving = goal_amount / (years * 12)`
    - Provides a narrative goal strategy.

- **AI Integration**
  - `backend/gemini_service.py`
    - Wraps `google-generativeai` and Gemini 2.0 Flash.
    - Builds a structured prompt from:
      - Income, expenses, savings, debt
      - Financial ratios
      - Goal, target_amount, years
    - Returns:
      - Financial health summary
      - Budget advice
      - Investment strategy
      - Debt reduction plan
      - Long term strategy

- **Visualization Utilities**
  - `utils/charts.py`
    - Plotly charts:
      - Income allocation pie
      - Savings progress gauge
      - Debt-to-income ratio indicator
      - Goal progress indicator

### Setup Instructions

#### 1. Clone / open the project

Place the project in your desired directory (already done if you are reading this in Cursor).

#### 2. Create and activate a virtual environment (recommended)

```bash
python -m venv .venv
.venv\Scripts\activate  # On Windows
# source .venv/bin/activate  # On macOS/Linux
```

#### 3. Install dependencies

```bash
pip install -r requirements.txt
```

#### 4. Configure environment variables

Create a `.env` file in the project root (next to `app.py`) based on `.env.example`:

```bash
copy .env.example .env  # On Windows
# cp .env.example .env  # On macOS/Linux
```

Then edit `.env` and set:

- `GEMINI_API_KEY` – your Google Gemini API key.
- Optionally adjust:
  - `GEMINI_MODEL_NAME` (default: `gemini-2.0-flash`)
  - `BACKEND_URL` (default: `http://localhost:8000`)
  - `FLASK_PORT` (default: `8000`)

> **Security note:** Never commit your real API key to version control.

#### 5. Load `.env` (optional but recommended)

If you prefer automatic loading of `.env`, you can use `python-dotenv` in your run commands or add:

```python
from dotenv import load_dotenv
load_dotenv()
```

in your own local entry script. (The core modules read from the environment and do not hardcode secrets.)

### Running the Application Locally

You typically run the backend and frontend in separate terminals.

#### Terminal 1 – Run Flask backend

From the project root:

```bash
set FLASK_PORT=8000  # On Windows (optional; defaults to 8000)
python -m backend.api
```

This starts the API at `http://localhost:8000`.

#### Terminal 2 – Run Streamlit frontend

From the project root:

```bash
streamlit run frontend/dashboard.py
```

This will open the dashboard in your browser (usually `http://localhost:8501`).

### API Endpoints

All endpoints accept and return JSON.

- **POST `/analyze_finances`**

  **Request:**

  ```json
  {
    "income": 7000,
    "expenses": 4000,
    "savings": 15000,
    "debt": 8000
  }
  ```

  **Response (shape):**

  ```json
  {
    "financial_ratios": {
      "savings_rate": 0.2143,
      "expense_ratio": 0.5714,
      "debt_to_income_ratio": 1.1429
    },
    "analysis_summary": {
      "summary": "...",
      "budget_suggestions": "...",
      "debt_strategies": "...",
      "savings_plan": "..."
    }
  }
  ```

- **POST `/goal_planner`**

  **Request:**

  ```json
  {
    "goal": "Buy a home",
    "target_amount": 100000,
    "years": 5
  }
  ```

  **Response (shape):**

  ```json
  {
    "monthly_saving_required": 1666.67,
    "goal_plan": {
      "summary": "...",
      "strategy": "..."
    }
  }
  ```

- **POST `/ai_advice`**

  **Request (shape):**

  ```json
  {
    "income": 7000,
    "expenses": 4000,
    "savings": 15000,
    "debt": 8000,
    "ratios": {
      "savings_rate": 0.2143,
      "expense_ratio": 0.5714,
      "debt_to_income_ratio": 1.1429
    },
    "goal": "Buy a home",
    "target_amount": 100000,
    "years": 5
  }
  ```

  **Response (shape):**

  ```json
  {
    "gemini_generated_advice": "Financial Health Summary\n- ...\n\nBudget Advice\n- ..."
  }
  ```

### Clean Architecture & Extensibility

- **Separation of concerns**
  - Pure financial logic lives in `backend/financial_analysis.py` and `backend/goal_planner.py`.
  - AI-specific logic is isolated in `backend/gemini_service.py`.
  - Transport concerns (HTTP, JSON) are handled in `backend/api.py`.
  - Presentation is in `frontend/dashboard.py`.

- **Future extensions**
  - Add predictive forecasting, risk assessment, or portfolio simulation by:
    - Creating additional modules in `backend/` (e.g., `forecasting.py`, `risk_profile.py`).
    - Exposing new endpoints in `backend/api.py`.
    - Adding new UI sections in `frontend/dashboard.py`.
  - Multi-user support and authentication can be implemented by introducing a user model
    and session handling layer (e.g., using a database and auth service) without changing
    the core analytics logic.

### Disclaimer

This application is for **educational and informational purposes only** and does **not**
constitute professional financial, investment, tax, or legal advice. Always consider
consulting a qualified professional before making major financial decisions.

