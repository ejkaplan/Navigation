from dataclasses import dataclass

import shapely


@dataclass(frozen=True)
class WorldState:

    location: shapely.Point
    target: shapely.Point
