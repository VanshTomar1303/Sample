# FastAPI Sample Application

A simple FastAPI application with TOON (Token Oriented Object Notation) support.

## Features

- FastAPI web framework
- TOON configuration parsing with toon-python
- Docker support
- GitHub Actions workflow for automated Docker image building

## Endpoints

- `GET /` - Welcome message
- `GET /config` - Example TOON configuration parsing
- `GET /health` - Health check endpoint

## Local Development

### Install dependencies
```bash
pip install -r requirements.txt
```

### Run the application
```bash
python main.py
```

Or with uvicorn directly:
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

## Docker

### Build the image
```bash
docker build -t myapp:latest .
```

### Run the container
```bash
docker run -p 8000:8000 myapp:latest
```

### Save image as TAR
```bash
docker save myapp:latest -o myapp-image.tar
```

## GitHub Actions

The workflow automatically builds and exports the Docker image as a TAR file when code is pushed to the `deployment` branch.

To use it:
1. Push your code to the `deployment` branch
2. The workflow will build the Docker image
3. Download the TAR artifact from the Actions tab
