from fastapi import FastAPI
from toon import loads, dumps

app = FastAPI()

@app.get("/")
async def root():
    return {
        "message": "Welcome to FastAPI with TOON support!",
        "status": "success"
    }

@app.get("/config")
async def get_config():
    """Example endpoint that uses toon-python to parse a config"""
    sample_toon = """
    app {
        name: "FastAPI Sample"
        version: "1.0.0"
    }
    
    server {
        host: "0.0.0.0"
        port: 8000
    }
    """
    
    config = loads(sample_toon)
    return {
        "config": config,
        "parsed_by": "toon-python"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
