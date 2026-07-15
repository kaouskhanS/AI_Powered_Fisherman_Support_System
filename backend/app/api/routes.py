import csv
import os

from fastapi import APIRouter, HTTPException
from typing import List

from app.api.schemas import (
    Spot,
    PredictRequest,
    PredictResponse,
    AlertResponse
)

from app.models.ml_model import Predictor
from app.services.weather import get_current_weather
from app.services.alerts import should_alert, alert_message
from app.core import settings


router = APIRouter(
    prefix="/api",
    tags=["Fishing Spots"]
)


predictor = Predictor(
    model_path=settings.ML_MODEL_PATH
)


# -----------------------------
# Get all fishing spots
# -----------------------------

@router.get(
    "/spots",
    response_model=List[Spot]
)
async def get_spots():

    path = settings.MONITORED_SPOTS_CSV

    if not os.path.exists(path):
        raise HTTPException(
            status_code=404,
            detail="Spots CSV not found"
        )


    spots = []


    with open(path, newline="") as f:

        reader = csv.DictReader(f)

        for i, row in enumerate(reader, start=1):

            spots.append(
                Spot(
                    id=i,
                    name=row.get(
                        "name",
                        "Fishing Spot"
                    ),

                    lat=float(row["lat"]),
                    lon=float(row["lon"]),

                    habitat=row.get(
                        "habitat",
                        None
                    )
                )
            )


    return spots



# -----------------------------
# Predict fishing probability
# -----------------------------

@router.post(
    "/predict",
    response_model=PredictResponse
)
async def predict(
    req: PredictRequest
):

    weather = await get_current_weather(
        req.lat,
        req.lon
    )


    result = predictor.predict_from_weather(
        req.lat,
        req.lon,
        weather
    )


    return PredictResponse(

        fish_probability=float(
            result.get(
                "fish_probability",
                0
            )
        ),


        recommended_species=result.get(
            "recommended_species",
            []
        )

    )



# -----------------------------
# Latest Alert
# -----------------------------

@router.get(
    "/alerts/latest",
    response_model=AlertResponse
)
async def alerts_latest():


    path = settings.MONITORED_SPOTS_CSV


    if not os.path.exists(path):

        return AlertResponse(
            should_alert=False,
            message="No monitored spots"
        )


    with open(path,newline="") as f:

        reader = csv.DictReader(f)

        spot = next(
            reader,
            None
        )


    if not spot:

        return AlertResponse(
            should_alert=False,
            message="No spots available"
        )


    lat = float(
        spot["lat"]
    )

    lon = float(
        spot["lon"]
    )


    weather = await get_current_weather(
        lat,
        lon
    )


    if should_alert(weather):

        return AlertResponse(
            should_alert=True,
            message=alert_message(weather)
        )


    return AlertResponse(
        should_alert=False,
        message="No alert"
    )




# -----------------------------
# Dashboard API
# -----------------------------

@router.get(
    "/dashboard"
)
async def dashboard(
    lat: float,
    lon: float
):

    try:

        weather = await get_current_weather(
            lat,
            lon
        )


        prediction = predictor.predict_from_weather(
            lat,
            lon,
            weather
        )


        alert_status = should_alert(
            weather
        )


        message = (

            alert_message(weather)

            if alert_status

            else "Good fishing conditions"

        )


        return {


            "location": {

                "latitude": lat,

                "longitude": lon

            },


            "weather": weather,


            "fishing_prediction": prediction,


            "alert": {

                "status": alert_status,

                "message": message

            }


        }



    except Exception as e:


        raise HTTPException(

            status_code=500,

            detail=f"Dashboard error: {str(e)}"

        )



# -----------------------------
# Health Check
# -----------------------------

@router.get(
    "/health"
)
async def health():

    return {

        "status": "ok"

    }