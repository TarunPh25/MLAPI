# 🏆 Athlete Prediction API

> A lightweight Machine Learning API that predicts whether a person qualifies as an **Athlete** based on their training and diet habits — powered by **FastAPI** and **Gradio**.

---

## 📌 Overview

This project exposes a trained **Decision Tree Classifier** through two interfaces:

| Interface | Tool | Port | Use Case |
|-----------|------|------|----------|
| REST API | FastAPI + Uvicorn | `8000` | Programmatic / Backend use |
| Web UI | Gradio | `7860` | Interactive / Demo use |

The model takes two binary inputs — **Training** and **Diet** — and classifies the subject as either an **Athlete** or **Not an Athlete**.

---

## 🧠 ML Model

- **Algorithm:** Decision Tree Classifier (`sklearn`)
- **Features:**
  - `training` — Does the person train? (`1` = Yes, `0` = No)
  - `diet` — Is their diet good? (`1` = Good, `0` = Poor)
- **Label:** `1` = Athlete, `0` = Not an Athlete

### Training Data

| Training | Diet | Label |
|----------|------|-------|
| 1 | 1 | Athlete ✅ |
| 1 | 0 | Athlete ✅ |
| 0 | 1 | Not an Athlete ❌ |
| 0 | 0 | Not an Athlete ❌ |
| 1 | 1 | Athlete ✅ |
| 0 | 0 | Not an Athlete ❌ |

---

## 📁 Project Structure

```
3.MLAPI/
├── fastapi_app.py     # FastAPI REST API with /predict endpoint
├── gradio_app.py      # Gradio web UI for interactive prediction
├── venv/              # Python virtual environment
└── README.md          # Project documentation
```

---

## 🚀 Getting Started

### 1. Clone / Navigate to the Project

```bash
cd 3.MLAPI
```

### 2. Create & Activate a Virtual Environment

```bash
# Create
python -m venv venv

# Activate (macOS/Linux)
source venv/bin/activate

# Activate (Windows)
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install fastapi uvicorn scikit-learn numpy pydantic gradio
```

---

## ▶️ Running the Apps

### Option A — FastAPI REST API

```bash
python fastapi_app.py
```

The server starts at: **http://localhost:8000**

Interactive API docs available at: **http://localhost:8000/docs**

#### Sample Request

```bash
curl -X POST "http://localhost:8000/predict" \
     -H "Content-Type: application/json" \
     -d '{"training": 1, "diet": 1}'
```

#### Sample Response

```json
{
  "prediction": 1,
  "meaning": "Athlete"
}
```

---

### Option B — Gradio Web UI

```bash
python gradio_app.py
```

The web interface opens at: **http://localhost:7860**

Simply enter `1` or `0` for each field and click **Submit** to get your prediction instantly.

---

## 🔌 API Reference

### `POST /predict`

**Request Body:**

| Field | Type | Values | Description |
|-------|------|--------|-------------|
| `training` | `int` | `0` or `1` | `1` = Trains regularly, `0` = Does not train |
| `diet` | `int` | `0` or `1` | `1` = Good diet, `0` = Poor diet |

**Response:**

| Field | Type | Description |
|-------|------|-------------|
| `prediction` | `int` | `1` = Athlete, `0` = Not an Athlete |
| `meaning` | `str` | Human-readable label |

---

## 🛠️ Tech Stack

- **[FastAPI](https://fastapi.tiangolo.com/)** — High-performance REST API framework
- **[Uvicorn](https://www.uvicorn.org/)** — ASGI server for FastAPI
- **[Gradio](https://gradio.app/)** — Instant ML web UI builder
- **[scikit-learn](https://scikit-learn.org/)** — Decision Tree Classifier
- **[NumPy](https://numpy.org/)** — Numerical array handling
- **[Pydantic](https://docs.pydantic.dev/)** — Request validation & schema

---

## 📄 License

This project is open-source and available for educational and demonstration purposes.

---

> **Built with ❤️ using FastAPI & scikit-learn**
