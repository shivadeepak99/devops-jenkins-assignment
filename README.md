# Lab Container CI/CD

This repo contains a simple Flask application and supporting files for a container-based CI/CD lab.

## Structure

```
lab-container-ci-cd/
├─ app.py
├─ templates/
│  └─ index.html
├─ requirements.txt
├─ Dockerfile
├─ .dockerignore
├─ Jenkinsfile
├─ student_info.txt
└─ README.md
```

## Running Locally

1. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```
2. Run the app:
   ```bash
   python app.py
   ```
3. Visit `http://localhost:5000` in your browser.

## Building Docker Image

```bash
docker build -t lab-container-ci-cd .
```

## Jenkins Pipeline

The `Jenkinsfile` includes stages for build, test, and deploy. Customize as needed.
