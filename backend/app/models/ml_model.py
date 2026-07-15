import os
import xgboost as xgb
import pandas as pd


class Predictor:

    def __init__(self, model_path=None):

        self.model = None

        if model_path is None:
            model_path = os.path.join(
                os.path.dirname(__file__),
                "model.xgb"
            )

        self.model_path = model_path

        self._load_model()


    # -----------------------------
    # Load XGBoost model
    # -----------------------------
    def _load_model(self):

        if os.path.exists(self.model_path):

            try:
                self.model = xgb.Booster()

                self.model.load_model(
                    self.model_path
                )

                print(
                    "Fishing ML model loaded"
                )

            except Exception as e:

                print(
                    "Model loading failed:",
                    e
                )

                self.model = None

        else:

            print(
                "Model not found:",
                self.model_path
            )


    # -----------------------------
    # Convert weather to features
    # -----------------------------
    def _featurize(self, weather):

        return {

            "temperature":
                weather.get(
                    "temp",
                    298
                ) - 273.15,


            "humidity":
                weather.get(
                    "humidity",
                    70
                ),


            "wind_speed":
                weather.get(
                    "wind_speed",
                    5
                ),


            "rainfall":
                weather.get(
                    "rain_1h",
                    0
                ),


            "pressure":
                weather.get(
                    "pressure",
                    1013
                ),


            "weather_code":
                hash(
                    weather.get(
                        "weather_main",
                        "Clear"
                    )
                ) % 50

        }


    # -----------------------------
    # Species recommendation
    # -----------------------------
    def _recommend_species(self, probability, lat):

        if lat >= 12:

            if probability >= 0.75:

                return [
                    "Seer Fish",
                    "Tuna",
                    "Mackerel"
                ]

            elif probability >= 0.45:

                return [
                    "Sardine",
                    "Pomfret"
                ]

            else:

                return [
                    "Prawn",
                    "Crab"
                ]


        elif lat < 12 and lat > 8:

            if probability >= 0.75:

                return [
                    "Tuna",
                    "King Fish",
                    "Barracuda"
                ]

            elif probability >= 0.45:

                return [
                    "Sardine",
                    "Anchovy"
                ]

            else:

                return [
                    "Shrimp",
                    "Crab"
                ]


        return [
            "Tuna",
            "Mackerel"
        ]


    # -----------------------------
    # Prediction
    # -----------------------------
    def predict_from_weather(
            self,
            lat,
            lon,
            weather
    ):

        features = self._featurize(weather)


        # Use XGBoost model if available

        if self.model:

            try:

                dataframe = pd.DataFrame(
                    [features]
                )


                matrix = xgb.DMatrix(
                    dataframe
                )


                probability = float(
                    self.model.predict(matrix)[0]
                )


            except Exception as e:

                print(
                    "Prediction error:",
                    e
                )

                probability = 0.5


        # Fallback if model is missing

        else:

            wind = features["wind_speed"]
            rain = features["rainfall"]
            temp = features["temperature"]


            probability = (
                0.5
                +
                (temp - 25) * 0.02
                -
                wind * 0.03
                -
                rain * 0.1
            )


            probability = max(
                0,
                min(
                    1,
                    probability
                )
            )


        species = self._recommend_species(
            probability,
            lat
        )


        return {

            "fish_probability":
                round(
                    probability,
                    3
                ),

            "recommended_species":
                species

        }