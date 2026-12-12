# ROADMAP — ros2-coverage-planner
 
Coverage path planning in ROS 2: first on a ground robot (TurtleBot3 + Nav2 in Gazebo), then on a drone (PX4 SITL).
 
**Time budget for Part 1:** ~5 hours
**Stack:** Windows 11 → WSL2 → Ubuntu 24.04 → ROS 2 Jazzy → Gazebo Harmonic → Nav2
 
---
 
## Naming
 
| What | Name |
|---|---|
| GitHub repo | `ros2-coverage-planner` |
| ROS 2 package | `coverage_planner` (ament_python) |
| Main node | `coverage_node` |
| Core algorithm (no ROS dependencies) | `coverage_planner/planner.py` |
 
Why this name: the repo is named after the problem you solve (coverage), not the robot. The TurtleBot3 is just the first platform, and the PX4 drone becomes the second platform in the same repo.
 
---
 
## Repo structure (target)
 
```
ros2-coverage-planner/
├── README.md
├── ROADMAP.md
├── media/                      # GIFs, screenshots for README
├── maps/                       # saved SLAM maps (.yaml + .pgm)
└── src/
    └── coverage_planner/
        ├── package.xml
        ├── setup.py
        ├── launch/
        │   └── coverage.launch.py
        ├── config/
        │   └── coverage_params.yaml
        ├── coverage_planner/
        │   ├── planner.py      # pure Python: map -> waypoint list
        │   └── coverage_node.py# ROS 2 wrapper: waypoints -> Nav2
        └── test/
            └── test_planner.py
```
 
Design rule: `planner.py` contains no `rclpy` imports. It takes an occupancy grid (numpy array, resolution, origin) and returns a list of (x, y) points. That makes it unit-testable, and it can be reused unchanged for the drone later.
 
---
 
## Phase 0 — Environment setup (~1.5 h)
 
- [ ] Install WSL2 with Ubuntu 24.04 (PowerShell as admin): `wsl --install -d Ubuntu-24.04`
- [ ] Check that GUI apps work (WSLg): `sudo apt install x11-apps && xeyes`
- [ ] Install ROS 2 Jazzy desktop following the official guide (docs.ros.org → Jazzy → Ubuntu deb packages)
- [ ] Add `source /opt/ros/jazzy/setup.bash` to `~/.bashrc`
- [ ] Install Nav2 and the TurtleBot sim packages:
  ```bash
  sudo apt install ros-jazzy-navigation2 ros-jazzy-nav2-bringup \
                   ros-jazzy-nav2-minimal-tb* ros-jazzy-slam-toolbox
  ```
- [ ] Smoke test: `ros2 launch nav2_bringup tb3_simulation_launch.py headless:=False`
  Gazebo and RViz should open, and a "Nav2 Goal" click in RViz should make the robot drive.
 
**Done when:** the robot drives to a goal you clicked in RViz.
 
Pitfalls: if Gazebo is very slow in WSL2, update your GPU driver and run `wsl --update`. If processes hang, run `pkill -9 gz` before relaunching.
 
---
 
## Phase 1 — Map a world with SLAM (~1 h)
 
- [ ] Get the ROBOTIS TurtleBot3 packages (if the apt binaries are missing, build the `jazzy` branches of `turtlebot3`, `turtlebot3_msgs` and `turtlebot3_simulations` with colcon)
- [ ] `export TURTLEBOT3_MODEL=burger` (add it to `~/.bashrc`)
- [ ] Terminal 1: `ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py`
- [ ] Terminal 2: `ros2 launch slam_toolbox online_async_launch.py use_sim_time:=True`
- [ ] Terminal 3: `ros2 run turtlebot3_teleop teleop_keyboard`, then drive until the map is complete
- [ ] Save the map: `ros2 run nav2_map_server map_saver_cli -f ~/ros2-coverage-planner/maps/tb3_world`
- [ ] Take a screenshot of the map in RViz and save it to `media/`
 
**Done when:** `maps/tb3_world.yaml` and `maps/tb3_world.pgm` exist and look clean.
 
---
 
## Phase 2 — Navigate on the saved map (~0.5 h)
 
- [ ] Launch Nav2 with your map:
  ```bash
  ros2 launch turtlebot3_navigation2 navigation2.launch.py \
      use_sim_time:=True map:=$HOME/ros2-coverage-planner/maps/tb3_world.yaml
  ```
- [ ] Set the initial pose in RViz ("2D Pose Estimate")
- [ ] Send 2–3 goals by hand and watch the costmaps and planned path
- [ ] Check the topics you will need later: `ros2 topic list`, `ros2 topic echo /amcl_pose --once`
 
**Done when:** the robot localizes on the saved map and reaches goals you set by hand.
 
---
 
## Phase 3 — Coverage planner node (~1.5 h) ← your own contribution
 
### 3a. Package skeleton (15 min)
- [ ] `ros2 pkg create --build-type ament_python coverage_planner --dependencies rclpy nav2_simple_commander geometry_msgs nav_msgs`
- [ ] `colcon build --symlink-install` and source `install/setup.bash`
 
### 3b. `planner.py`: boustrophedon (lawnmower) path (45 min)
- [ ] Input: occupancy grid (from the map yaml + pgm, or `/map`), resolution, origin
- [ ] Inflate obstacles by robot radius + margin (`scipy.ndimage.binary_dilation`)
- [ ] Create parallel lanes with spacing `lane_spacing` (parameter, e.g. 0.4 m)
- [ ] Along each lane, sample points in free cells and split the lane at obstacles
- [ ] Alternate lane direction (snake order) so the robot doesn't jump back each time
- [ ] Convert grid cells to world coordinates
- [ ] `test_planner.py`: a small synthetic grid with one obstacle → the waypoints avoid it
 
### 3c. `coverage_node.py`: send waypoints to Nav2 (30 min)
- [ ] Use `BasicNavigator` from `nav2_simple_commander`
- [ ] Get the map from `/map` (or load the yaml), call `planner.plan(...)`
- [ ] Publish the planned path as `nav_msgs/Path` on `/coverage_path` so it shows in RViz
- [ ] Execute it with `navigator.followWaypoints(poses)`, log progress and failed waypoints
- [ ] Parameters in `config/coverage_params.yaml`: `lane_spacing`, `waypoint_step`, `inflation_radius`
 
**Done when:** `ros2 run coverage_planner coverage_node` makes the robot drive the full lawnmower pattern over the map with no manual input.
 
---
 
## Phase 4 — Package it up (~0.5 h)
 
- [ ] Record a GIF of RViz while the robot covers the map (e.g. with ScreenToGif on Windows) → `media/coverage.gif`
- [ ] README: one-sentence summary, the GIF, stack, how to run (3–4 commands), how the planner works (5 lines), next steps
- [ ] Push to GitHub, add topics: `ros2`, `nav2`, `coverage-path-planning`, `turtlebot3`, `gazebo`
 
**Done when:** a stranger could clone the repo and understand what it does from the README alone in 30 seconds.
 
---
 
## Stretch goals (only if time is left)
 
- [ ] Coverage metric: track the robot's footprint on a grid, report % covered when finished
- [ ] Compare lane orientation 0° vs 90° and pick the one with fewer turns automatically
- [ ] Load the map from `/map` live instead of a file
 
---
 
## Part 2 — Drone (next project, separate time budget)
 
Goal: reuse `planner.py` without changes and fly the same coverage pattern with a simulated drone.
 
- [ ] PX4 SITL + Gazebo + Micro XRCE-DDS Agent running in WSL2
- [ ] `px4_ros_com` / `px4_msgs` built, `/fmu/out/vehicle_status` visible in ROS 2
- [ ] Offboard node: arm → take off → fly a square → land
- [ ] Feed `planner.py` waypoints (fixed altitude) into the offboard node
- [ ] Add `src/coverage_planner_px4/` (or a `platform` parameter) and update the README with a second GIF
 
---
 
## Cover letter sentence (only once Phase 3 works)
 
> "I am currently teaching myself ROS 2 and have set up SLAM and autonomous navigation for a TurtleBot3 in Gazebo, including a small node that plans and executes coverage paths with Nav2."
 