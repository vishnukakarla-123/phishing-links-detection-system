# ReNoteAI — URL Shield

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.x-092E20?logo=django&logoColor=white)
![XGBoost](https://img.shields.io/badge/ML-XGBoost-FF6600)
![Supabase](https://img.shields.io/badge/Auth-Supabase-3ECF8E?logo=supabase&logoColor=white)

A machine-learning-powered web application for detecting malicious and phishing URLs in real time, built with **Django** and **XGBoost**.

---

## Overview

**ReNoteAI — URL Shield** analyzes URLs using a 21-feature lexical extraction pipeline and a pre-trained XGBoost classifier (`model.pkl`) to classify links as **`SAFE`** or **`MALICIOUS`**. Known trusted domains are fast-pathed through an allowlist before model inference.

## How It Works

1. **Allowlist Check:** Incoming URLs are parsed and checked against `SAFE_DOMAINS` for instant verification of well-known trusted domains.
2. **Lexical Feature Extraction:** `scanner/utility.py` extracts 21 structural and statistical features directly from the URL string (such as IP address usage, URL/hostname/TLD lengths, special character counts, URL shorteners, and suspicious keywords) without making external requests to the target site.
3. **ML Classification:** The feature vector is passed to the pre-trained `XGBClassifier` (`model.pkl`, loaded once on Django startup), which returns `SAFE` or `MALICIOUS`.

### Key Features

- **Real-Time & Batch URL Scanning:** Submit one or multiple URLs via the web interface or the `POST /classify-url/` API endpoint.
- **21-Feature Lexical Analysis:** Extracts structural and statistical URL signals (IP address usage, URL/hostname/TLD lengths, special character counts, shortening services, suspicious keywords, etc.) without fetching the target site.
- **Fast-Path Allowlist:** Common trusted domains (`SAFE_DOMAINS`) are verified immediately prior to model inference.
- **Authentication & User Session:** Client-side sign-in and password reset flows powered by Supabase JS.
- **PDF Report Export & Theme Toggle:** Export scan results to PDF directly in the browser with `jsPDF`, and switch between dark and light themes.

---

## Tech Stack

- **Backend:** Python 3, Django
- **Machine Learning:** XGBoost (`XGBClassifier`), scikit-learn, NumPy, Pandas, Joblib, `tld`
- **Frontend:** HTML5, CSS3, Vanilla JavaScript, Google Fonts (`Syne`, `DM Mono`)
- **Client Integrations:** Supabase JS (`@supabase/supabase-js@2`), jsPDF

---

## Project Structure

```text
safe-gaurd/
├── run.bat                          # Windows launcher (starts Django on port 5000)
└── url-shield/
    ├── manage.py                    # Django CLI entry point
    ├── model.pkl                    # Pre-trained XGBoost model (21 features)
    ├── requirements.txt             # Python dependencies
    ├── url_shield/                  # Django project configuration
    │   ├── settings.py
    │   ├── urls.py
    │   ├── wsgi.py
    │   └── asgi.py
    └── scanner/                     # Core URL scanning Django app
        ├── apps.py                  # Loads model.pkl once at startup
        ├── urls.py                  # Page & API route mappings
        ├── views.py                 # Page views & /classify-url/ endpoint
        ├── utility.py               # 21-feature URL lexical extractor
        └── templates/
            └── scanner/
                ├── index.html       # Main scanner dashboard
                ├── login.html       # Sign-in page
                └── reset-password.html
```

---

## Getting Started

### Prerequisites

- Python 3.11+
- pip

### Installation

1. Navigate to the Django project directory:
   ```bash
   cd url-shield
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Start the development server:
   ```bash
   python manage.py runserver 0.0.0.0:5000
   ```
   *(On Windows, you can also double-click `run.bat` in the parent `safe-gaurd/` folder.)*

4. Open your browser and visit:
   ```
   http://localhost:5000
   ```

---

## API Reference

### `POST /classify-url/`

Classifies a single URL as `SAFE` or `MALICIOUS`.

**Request Body (`application/json`):**
```json
{
  "url": "https://example.com"
}
```

**Response (`200 OK`):**
```json
{
  "url": "https://example.com",
  "classification": "SAFE"
}
```

---

## Page Routes

| Route | Description |
| :--- | :--- |
| `/` or `/index` | Main URL Shield scanner dashboard |
| `/login` | User login page |
| `/reset-password` | Password reset page |
| `/classify-url/` | JSON API endpoint (`POST`) |
