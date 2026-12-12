# ros2-coverage-planner

Coverage path planning in ROS 2: a boustrophedon (lawnmower) planner that turns an occupancy grid map into waypoints and drives a TurtleBot3 over the whole free space with Nav2, with a simulated PX4 drone planned as the second platform.

> **Status:** work in progress. See [ROADMAP.md](ROADMAP.md) for the plan and current progress.

<!-- Add media/coverage.gif here once Phase 4 is done -->

## Stack

- Ubuntu 24.04 (WSL2 on Windows 11)
- ROS 2 Jazzy
- Gazebo Harmonic
- Nav2 + slam_toolbox
- TurtleBot3 (burger) simulation

## How to run

```bash
# 1. Build
cd ~/ros2-coverage-planner
colcon build --symlink-install
source install/setup.bash

# 2. Start the simulation
export TURTLEBOT3_MODEL=burger
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py

# 3. Start Nav2 on the saved map (then set "2D Pose Estimate" in RViz)
ros2 launch turtlebot3_navigation2 navigation2.launch.py \
    use_sim_time:=True map:=$HOME/ros2-coverage-planner/maps/tb3_world.yaml

# 4. Run the coverage planner
ros2 run coverage_planner coverage_node
```

## How the planner works

1. Load the occupancy grid (map yaml + pgm, or the `/map` topic).
2. Inflate obstacles by the robot radius plus a safety margin.
3. Lay parallel lanes across the map, `lane_spacing` apart.
4. Sample waypoints along each lane in free cells, splitting lanes at obstacles.
5. Alternate lane direction (snake order), convert cells to world coordinates and send the poses to Nav2's `followWaypoints`.

The core algorithm in `coverage_planner/planner.py` has no ROS dependencies, so it is unit-tested on its own and can be reused for the drone.

## Repository layout

```
maps/                    saved SLAM maps (.yaml + .pgm)
media/                   GIFs and screenshots
src/coverage_planner/    ROS 2 package (ament_python)
  coverage_planner/planner.py        map -> waypoint list (pure Python)
  coverage_planner/coverage_node.py  ROS 2 wrapper: waypoints -> Nav2
  config/coverage_params.yaml        lane_spacing, waypoint_step, inflation_radius
  launch/coverage.launch.py
  test/test_planner.py
```

## Next steps

- Coverage metric (% of free space covered)
- Automatic choice of lane orientation (fewest turns)
- Part 2: fly the same pattern with a PX4 SITL drone
