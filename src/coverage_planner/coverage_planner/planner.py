"""Boustrophedon (lawnmower) coverage planner.

Pure Python: no rclpy or other ROS imports, so it can be unit-tested on its
own and reused unchanged for other platforms (e.g. the PX4 drone).
"""

import numpy as np


def plan(
    grid: np.ndarray,
    resolution: float,
    origin: tuple[float, float],
    lane_spacing: float = 0.4,
    waypoint_step: float = 0.5,
    inflation_radius: float = 0.15,
) -> list[tuple[float, float]]:
    """Return coverage waypoints in world coordinates.

    Args:
        grid: 2D occupancy grid, True/1 = occupied, False/0 = free.
        resolution: cell size in metres.
        origin: world (x, y) of grid cell (0, 0).
        lane_spacing: distance between parallel lanes in metres.
        waypoint_step: distance between waypoints along a lane in metres.
        inflation_radius: obstacle inflation (robot radius + margin) in metres.

    Returns:
        Ordered list of (x, y) waypoints in snake order.
    """
    raise NotImplementedError('Phase 3b: implement boustrophedon planner')
