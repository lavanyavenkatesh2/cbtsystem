# Virtual CBT System for Juvenile Rehabilitation

A research-grade, full-stack AI mental health support system based on Beck’s Cognitive Model.

## Architecture

- **Frontend**: React.js + Tailwind CSS (Therapy Chat UI)
- **Backend**: FastAPI + PostgreSQL + Redis (Cognitive Engine)
- **ML**: DistilBERT Multi-task Classifier (Emotion, Distortion, Intent, Triad)
- **Infrastructure**: Docker Compose, MLflow

## Setup & Deployment

1.  **Prerequisites**: Docker & Docker Compose installed.
2.  **Environment**:
    ```bash
    cp .env.example .env
    ```
3.  **Run with Docker**:
    ```bash
    docker-compose up --build
    ```
4.  **Access the System**:
    - Frontend: `http://localhost:3000`
    - Backend API: `http://localhost:8000/docs`
    - MLflow: `http://localhost:5000`

## Components

### ML Pipeline (`ml/train.py`)
Run the training script (requires Python env if running outside Docker):
```bash
python ml/train.py
```
This fine-tunes DistilBERT on simulated data for 4 simultaneous tasks.

### CBT Engine (`backend/app/core/cbt_logic.py`)
Implements the hybrid dialogue manager:
Situation -> Thoughts -> Emotion -> Distortion -> Restructuring -> Adaptive Response

## Ethical Disclaimer
**NOT FOR MEDICAL USE.** This software is a research prototype designed to demonstrate AI-assisted CBT techniques. It is not a substitute for professional mental health care.
