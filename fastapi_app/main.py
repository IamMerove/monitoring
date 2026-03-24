import joblib
import psutil
from dotenv import load_dotenv
from fastapi import FastAPI, Form
from loguru import logger
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Gauge, generate_latest
from starlette.responses import Response

load_dotenv()
app = FastAPI()

# Monitoring
REQUEST_COUNT = Counter("app_requests_total", "Total requests", ["method", "endpoint"])
CPU_USAGE = Gauge("system_cpu_usage", "Usage CPU")

logger.add("/logs/fastapi.log", rotation="500 MB")

# Chargement du modele
# On charge le modele une seule fois pour optimiser la ram

try:
    model = joblib.load("model.pkl")
    logger.info("Modele de ML chargé avec succés.")
except Exception as e:
    logger.error(f"Erreur critique lors du chargement du modele: {e}")
    model = None


@app.get("/")
async def root():
    REQUEST_COUNT.labels(method="GET", endpoint="/").inc()
    return {"status": "up"}


@app.post("/predict")
async def predict(data: str = Form(...)):
    REQUEST_COUNT.labels(method="POST", endpoint="/predict").inc()

    if model is None:
        logger.warning("Tentative de prédiction alors que le modèle est absent.")
        return {"error": "Modele non chargé sur le serveur"}
    # Logique de prediction

    try:
        val_input = float(data)
        prediction = model.predict([[val_input]])
        result = float(prediction[0])

        logger.info(f"Requete reçue : {data} | Résultat prédiction : {result}")
        return {"prediction": "Succés", "input_donnee": val_input, "value": result}
    except ValueError:
        logger.error(f"Donnée invalide reçue: {data}")
        return {"error":"La donnée envoyée doit être un nombre."}
    except Exception as e:
        logger.error(f"Erreur de prediction : {e}")
        return {"error": "str(e)"}


@app.get("/metrics")
async def metrics():
    CPU_USAGE.set(psutil.cpu_percent())
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
