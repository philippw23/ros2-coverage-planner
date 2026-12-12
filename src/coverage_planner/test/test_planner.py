import numpy as np
import pytest

from coverage_planner import planner


@pytest.mark.skip(reason='Phase 3b: planner not implemented yet')
def test_waypoints_avoid_obstacle():
    grid = np.zeros((40, 40), dtype=bool)
    grid[15:25, 15:25] = True  # square obstacle in the middle
    resolution = 0.1
    origin = (0.0, 0.0)

    waypoints = planner.plan(grid, resolution, origin, lane_spacing=0.4, inflation_radius=0.1)

    assert waypoints
    for x, y in waypoints:
        col = int((x - origin[0]) / resolution)
        row = int((y - origin[1]) / resolution)
        assert not grid[row, col]
