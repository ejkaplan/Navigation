import math
from pathlib import Path
import pickle
import sys
import pygame
import pygame.locals
import shapely

path_to_src = Path(__file__).parent.parent
sys.path.insert(0, str(path_to_src))

from Mesh.nav_mesh import NavMesh
from agent_base import Agent
from straight_line_agent import StraightAgent
from world_state import WorldState


MAX_SPEED = 6


def main():
    fps = 60
    fps_clock = pygame.time.Clock()

    parent_dir = Path.cwd()
    with open(parent_dir / "maps/maze_10.pkl", "rb") as f:
        mesh: NavMesh = pickle.load(f)
    collider = mesh.polygon.buffer(1e-6)

    min_x, min_y, max_x, max_y = mesh.polygon.bounds
    width, height = max_x - min_x, max_y - min_y

    position = mesh.random_position()
    target = position

    player: Agent = StraightAgent(mesh, MAX_SPEED)
    player.start()

    pygame.init()
    screen = pygame.display.set_mode((width, height))
    bg = mesh.render(screen, True)

    while True:

        for event in pygame.event.get():
            if event.type == pygame.locals.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.locals.MOUSEBUTTONDOWN:
                target = shapely.Point(pygame.mouse.get_pos())

        screen.blit(bg, (0, 0))
        pygame.draw.circle(screen, "#00ff00", target.coords[0], 10)

        if player._next_move:
            with player._lock:
                dx, dy = player._next_move
                player._next_move = None
            d = math.dist((dx, dy), (0, 0))
            if d > MAX_SPEED * (1 + 1e-6):
                continue
            next_position = shapely.affinity.translate(position, dx, dy)
            line = shapely.LineString([position, next_position])
            if not collider.contains(line):
                continue
            position = shapely.affinity.translate(position, dx, dy)
        with player._lock:
            player._state = WorldState(position, target)
        pygame.draw.circle(screen, "#0000ff", position.coords[0], 7)

        pygame.display.flip()
        fps_clock.tick(fps)


if __name__ == "__main__":
    main()
