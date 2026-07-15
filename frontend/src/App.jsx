import React, { useEffect, useState } from "react";

import MapView from "./components/MapView";
import WeatherAlert from "./components/WeatherAlert";
import NearestSpots from "./components/NearestSpots";

import { getSpots } from "./services/api";


export default function App() {

  const [spots, setSpots] = useState([]);


  useEffect(() => {

    async function loadSpots(){

      try{

        const data = await getSpots();

        setSpots(data);

      }
      catch(error){

        console.error(
          "Failed to load fishing spots:",
          error
        );

      }

    }


    loadSpots();

  }, []);



  return (

    <div className="min-h-screen bg-slate-50 p-4">


      <header className="mb-4">

        <h1 className="text-2xl font-semibold">

          AI Fishing Spot Recommender

        </h1>

        <p className="text-gray-600">

          Weather based fishing prediction system

        </p>

      </header>



      <WeatherAlert pollInterval={30000} />



      <main className="grid grid-cols-1 lg:grid-cols-3 gap-4">


        <div className="lg:col-span-2">


          <MapView spots={spots} />


        </div>



        <div>


          <NearestSpots spots={spots} />


        </div>


      </main>


    </div>

  );

}