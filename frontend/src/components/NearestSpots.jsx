import React from "react";

export default function NearestSpots({ spots }) {

    return (

        <div className="bg-white p-4 rounded shadow mt-4">

            <h2 className="text-xl font-bold mb-3">
                Nearest Fishing Spots
            </h2>

            {spots.length === 0 ? (

                <p>No nearby fishing spots found.</p>

            ) : (

                <ul>

                    {spots.map((spot, index) => (

                        <li
                            key={spot.id}
                            className="border-b py-2"
                        >

                            <strong>
                                {index + 1}. {spot.name}
                            </strong>

                            <br />

                            Habitat :
                            {spot.habitat}

                        </li>

                    ))}

                </ul>

            )}

        </div>

    );

}