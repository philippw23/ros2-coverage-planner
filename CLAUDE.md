# CLAUDE.md

Guidance for Claude Code when working in this repository.

## Project

Coverage path planning in ROS 2. Part 1: TurtleBot3 + Nav2 in Gazebo. Part 2 (later): PX4 SITL drone reusing the same planner. `ROADMAP.md` is the source of truth for phases and progress; tick its checkboxes when a step is done.

This is a learning / portfolio project with a tight time budget (~5 h for Part 1). Prefer the simplest working solution over generality.

**The user is learning ROS 2 with this project and writes the code themselves.** Do not implement nodes, the planner, launch files, configs or package files unless explicitly asked. Explain concepts, give hints, point to docs and review the user's code instead. Answer in German.

## Environment

- The repo lives on Windows (`d:\Life\Projekte\ros2-coverage-planner`), but ROS 2 runs in **WSL2 Ubuntu 24.04** with **ROS 2 Jazzy**, **Gazebo Harmonic**, Nav2.
- ROS commands (`colcon`, `ros2`, `gz`) are not available in the Windows shell. Do not try to run them there; give the user the command to run in WSL instead, or run via `wsl -d Ubuntu-24.04 -- bash -lc '...'` only if the user asks.
- Paths in docs and launch commands use the WSL home: `~/ros2-coverage-planner`.

## Layout and naming

- ROS 2 package: `src/coverage_planner` (ament_python)
- Main node / entry point: `coverage_node` (`coverage_planner/coverage_node.py`)
- Core algorithm: `coverage_planner/planner.py`
- Params: `config/coverage_params.yaml` (`lane_spacing`, `waypoint_step`, `inflation_radius`)
- Maps: `maps/` (`.yaml` + `.pgm`, committed). Media for README: `media/`.

## Design rules

- **`planner.py` must not import `rclpy` or any ROS package.** Input: occupancy grid as a numpy array + resolution + origin. Output: list of `(x, y)` world coordinates. Only numpy/scipy.
- All ROS glue (subscribing to `/map`, publishing `/coverage_path` as `nav_msgs/Path`, `BasicNavigator.followWaypoints`) lives in `coverage_node.py`.
- Keep tunables as ROS parameters, not hard-coded constants.

## Commands (run in WSL)

```bash
colcon build --symlink-install && source install/setup.bash
colcon test --packages-select coverage_planner && colcon test-result --verbose
python3 -m pytest src/coverage_planner/test   # planner tests, no ROS needed
ros2 run coverage_planner coverage_node
```

## Conventions

- Python 3.12, PEP 8, type hints in `planner.py`.
- Every change to `planner.py` should keep or extend `test/test_planner.py`.
- Don't commit `build/`, `install/`, `log/` (see `.gitignore`).
