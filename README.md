# 🌱 Soil Health Analyzer

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.61%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.6%2B-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![Pandas](https://img.shields.io/badge/Pandas-3.0%2B-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-3.11%2B-11557C?style=for-the-badge)](https://matplotlib.org/)

A Streamlit web application for evaluating soil quality from key soil parameters—pH, organic matter, N-P-K (nitrogen, phosphorus, potassium), moisture content, and bulk density—with interactive nutrient visualizations, agronomic recommendations, and a downloadable soil test CSV template.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Running the Application](#running-the-application)
- [Screenshots](#screenshots)
- [Current Behavior & Known Limitations](#current-behavior--known-limitations)
- [Datasets & Model Artifacts](#datasets--model-artifacts)
- [Author](#author)

---

## Project Overview

**Soil Health Analyzer** (`soil_health_app.py`) provides an interactive sidebar-driven interface where farmers, agronomists, and learners can adjust soil test parameters and view an immediate soil health summary, nutrient balance feedback, and primary nutrient bar charts.

---

## Features

- **Interactive Soil Parameter Controls:** Sidebar sliders for:
  - pH Level (`3.0` – `10.0`)
  - Organic Matter (`0.1%` – `10.0%`)
  - Nitrogen (`0` – `200` ppm)
  - Phosphorus (`0` – `150` ppm)
  - Potassium (`0` – `300` ppm)
  - Moisture Content (`5%` – `50%`)
  - Bulk Density (`1.0` – `2.0` g/cm³)
- **Parameter Table Preview:** Displays entered soil values in a highlighted DataFrame.
- **Soil Health Assessment & Recommendations:** Computes a health score (`0–100`), displays status tiers (`Poor`, `Moderate`, `Good`), and provides management guidance.
- **N-P-K Ratio Analysis:** Evaluates `(Nitrogen + Phosphorus) / Potassium` and flags potential nutrient imbalances.
- **Primary Nutrient Visualization:** Generates a Matplotlib bar chart for Nitrogen, Phosphorus, and Potassium levels.
- **Educational Reference & CSV Template:** Includes an expandable soil health guide and a downloadable `soil_test_template.csv` file.

---

## Technology Stack

| Layer | Technology |
|---|---|
| **UI Framework** | Streamlit (`streamlit`) |
| **Data Processing** | Pandas (`pandas`), NumPy (`numpy`) |
| **Machine Learning** | scikit-learn (`scikit-learn`), Joblib (`joblib`) |
| **Visualization** | Matplotlib (`matplotlib`) |
| **Language** | Python `3.11.9` (tested) |

---

## Architecture

```mermaid
flowchart TD
    UI["Streamlit Sidebar Inputs (pH, OM, N, P, K, Moisture, Bulk Density)"] --> DF["Pandas DataFrame (7 Features)"]
    MODEL["soil_health_model.pkl (RandomForestClassifier - 13 Features)"] --> LOAD["joblib.load on App Startup"]
    DF --> BTN["Analyze Soil Health Button"]
    LOAD --> BTN
    BTN --> SCALE["StandardScaler().fit_transform(df_soil)"]
    SCALE --> PRED{"model.predict(scaled_data)"}
    PRED -->|"7 vs 13 Feature Mismatch (ValueError)"| DEMO["Demo Heuristic Formula Fallback"]
    PRED -->|"If Compatible Model"| SCORE["Health Score & Status Tier"]
    DEMO --> OUT["Estimated Health Score (0-100)"]
    SCORE --> OUT
    DF --> CHART["Matplotlib N-P-K Bar Chart"]
    DF --> CSV["Downloadable soil_test_template.csv"]
```

---

## Project Structure

```text
Soil_health_analyzer/
├── soil_health_app.py           # Main Streamlit web application
├── soil_health_model.pkl        # Pre-trained RandomForestClassifier (13 features)
├── soil_model.pkl               # Additional RandomForestClassifier artifact (13 features)
├── scaler.pkl                   # Pre-fitted StandardScaler artifact (13 features)
├── soil_scaler.pkl              # Additional StandardScaler artifact (13 features)
├── combined_soil_dataset.csv    # Combined soil dataset (13 columns)
├── soildataset.csv              # Soil nutrient dataset (7 columns)
├── screenshots/                 # Application screenshots
├── requirements.txt             # Python package dependencies
├── .gitignore                   # Git exclusion rules
└── README.md                    # Project documentation
```

---

## Getting Started

### Prerequisites

- Python `3.11+`
- `pip` package manager

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/gopikrishna-04/Soil_health_analyzer.git
   cd Soil_health_analyzer
   ```

2. **Create and activate a virtual environment (recommended):**
   ```bash
   python -m venv .venv
   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1
   # macOS / Linux
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## Running the Application

Start the Streamlit server from the project root:

```bash
streamlit run soil_health_app.py
```

The app will open in your default browser (typically at `http://localhost:8501`).

---

## Screenshots

### 1. Main Dashboard & Soil Parameter Controls
![Main Dashboard](screenshots/01_home_dashboard.jpg)

### 2. Soil Health Analysis & Primary Nutrient Chart
![Soil Health Analysis and Chart](screenshots/02_analysis_and_chart.jpg)

### 3. Soil Health Information & Sample Data Download
![Soil Health Information and Download](screenshots/03_soil_info_and_download.jpg)

### 4. Downloaded Soil Test CSV Template
![Downloaded CSV Template](screenshots/04_csv_template.jpg)

### 5. Updated Parameters & High Score Evaluation
![Updated Parameters High Score](screenshots/05_high_score_analysis.jpg)

### 6. USDA NRCS Soil Health Reference Link
![USDA NRCS Soil Health Resource](screenshots/06_usda_soil_health_resource.jpg)

---

## Current Behavior & Known Limitations

> **Important Note on ML Model Predictions:**
> While `soil_health_app.py` successfully loads `soil_health_model.pkl` on startup, **trained model inference currently falls back to Demo Mode** when clicking **Analyze Soil Health**:
>
> - **Feature Count Mismatch:** `soil_health_model.pkl` is a `RandomForestClassifier` trained on **13 features** (`n_features_in_ = 13`), whereas `soil_health_app.py` constructs a **7-feature** input DataFrame (`pH`, `Organic_Matter`, `Nitrogen`, `Phosphorus`, `Potassium`, `Moisture`, `Bulk_Density`) and fits a new `StandardScaler()` on that single row.
> - **Runtime Behavior:** Calling `model.predict(scaled_data)` raises:
>   `ValueError: X has 7 features, but RandomForestClassifier is expecting 13 features as input.`
> - **Demo Fallback:** The application catches this exception in a `try/except` block and automatically computes an estimated score using its built-in heuristic formula, displaying:
>   `⚠️ Using demo calculations (install model for accurate predictions)`
> - **scikit-learn Serialization Warning:** The `.pkl` model and scaler artifacts were serialized with `scikit-learn 1.6.1`. Loading them on newer versions (such as `1.9.0`) emits an `InconsistentVersionWarning`.

---

## Datasets & Model Artifacts

- **`combined_soil_dataset.csv`**: Contains 13 columns (`nitrogen`, `phosphorus`, `potassium`, `ph`, `ec`, `organic_carbon`, `s`, `zn`, `fe`, `cu`, `mn`, `b`, `soil_health_index`).
- **`soildataset.csv`**: Contains 7 columns (`Id`, `Nitrogen`, `Phosphorous`, `Potassium`, `Content of Nitrogen`, `Content of Phosphorous`, `Content of Potassium`).
- **`soil_health_model.pkl` / `soil_model.pkl`**: `RandomForestClassifier` models expecting 13 input features.
- **`scaler.pkl` / `soil_scaler.pkl`**: `StandardScaler` transformers expecting 13 input features (currently not loaded by `soil_health_app.py`).

---

## Author

- **GitHub:** [@gopikrishna-04](https://github.com/gopikrishna-04)
