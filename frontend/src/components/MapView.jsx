import React, { useState } from "react";
import { MapContainer, TileLayer, Marker, Popup } from "react-leaflet";
import "leaflet/dist/leaflet.css";

import { predict } from "../services/api";


export default function MapView({ spots }) {

  const [prediction, setPrediction] = useState(null);


  async function handlePredict(spot){

    try{

      const result = await predict(
        spot.lat,
        spot.lon
      );

      setPrediction({
        spot: spot.name,
        ...result
      });

    }
    catch(error){

      console.error(
        "Prediction error:",
        error
      );

    }

  }



  return (

    <div className="bg-white rounded-xl shadow p-3">


      <h2 className="text-lg font-semibold mb-2">

        Fishing Locations

      </h2>



      <MapContainer

        center={[11.5,79.5]}

        zoom={7}

        style={{
          height:"500px",
          width:"100%"
        }}

      >


        <TileLayer

          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"

          attribution="&copy; OpenStreetMap"

        />



        {spots.map((spot)=>(


          <Marker

            key={spot.id}

            position={[
              spot.lat,
              spot.lon
            ]}

          >


            <Popup>


              <div>


                <h3 className="font-semibold">

                  {spot.name}

                </h3>


                <p>

                  Habitat: {spot.habitat}

                </p>


                <button

                  className="bg-blue-600 text-white px-3 py-1 rounded"

                  onClick={()=>handlePredict(spot)}

                >

                  Predict Fishing

                </button>


              </div>


            </Popup>


          </Marker>


        ))}


      </MapContainer>



      {prediction && (

        <div className="mt-3 bg-green-50 p-3 rounded">


          <h3 className="font-semibold">

            Prediction: {prediction.spot}

          </h3>


          <p>

            Fish Probability:
            {" "}
            {prediction.fish_probability * 100}%

          </p>


          <p>

            Recommended:

          </p>


          <ul>

            {prediction.recommended_species.map(
              (fish,index)=>(

              <li key={index}>

                🐟 {fish}

              </li>

            ))}

          </ul>


        </div>

      )}


    </div>

  );

}