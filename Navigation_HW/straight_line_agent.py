import math
from queue import LifoQueue, Queue
from threading import Lock, Thread
from Mesh.nav_mesh import NavMesh
from agent_base import Agent
from world_state import WorldState


class StraightAgent(Agent):

    def __init__(
        self,
        world_map: NavMesh,
        max_speed: float,
    ):
        Agent.__init__(self, world_map, max_speed)

    def act(self, state: WorldState) -> tuple[float, float] | None:
        if state.location == state.target or not self.map.in_bounds(state.target):
            return
        dx, dy = (
            state.target.x - state.location.x,
            state.target.y - state.location.y,
        )
        distance = math.dist((dx, dy), (0, 0))
        speed = min(distance, self.max_speed)
        dx, dy = speed * dx / distance, speed * dy / distance
        return (dx, dy)
