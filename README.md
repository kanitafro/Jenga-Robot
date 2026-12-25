# Stability-Aware Robotic Block Stacking: Evaluating Placement Strategies for Reliable Tower Construction

**Contributor**: Kanita Tafro  
**Course**: Robotics Fundamentals

The project investigates whether a stability-aware block placement strategy
improves the success rate of autonomous Jenga-style tower construction
compared with conventional predefined placement positions, using the
xArm6 manipulator in simulation.

**Research questions:**
- **RQ1:** Does stability-aware placement improve the success rate of robotic
  block stacking compared with conventional predefined placement positions?
- **RQ2:** Does considering the tower's stability during placement reduce the number of failed placement attempts?

## Status

- **Week 1 (done):** simulation environment set up (ROS 2 Humble + Gazebo
  Classic 11 + xarm_ros2), Jenga block model with exact dimensions
  (5.11 × 1.70 × 0.99 cm), gravity/collision/stacking verified.
- **BabaCAD Robotics was evaluated and rejected** for dynamic multi-body
  stacking (object identity / pose write-back issues across contacts).
- **Next:** Week 2 — pick-and-place with the xArm6 and the stability
  evaluation algorithm.

<img src="figs/week1_update.png" alt="Current status of the project in Gazebo" width="700"> 

Current status of the project in Gazebo *(robot doesn't move)*

## Repository Structure

```bash
Jenga-Robot/
├── simulation/
│ ├── block_model/ # STL generator + Jenga block STL
│ ├── robot_model/ # (robot model comes from xarm_ros2)
│ ├── workcell/ # earlier BabaCAD workcell (kept for reference)
│ └── ros2/
│ └── jenga_robot/ # our ROS 2 package
│ ├── launch/ # jenga_world.launch.py + xarm launch copies
│ ├── models/ # jenga_block (SDF with mass/friction)
│ └── worlds/ # jenga_world.world (table pose + physics)
├── src/ # Python stability algorithm (sim-independent)
│ ├── block_state.py
│ ├── tower_state.py
│ ├── center_of_mass.py
│ ├── support_polygon.py
│ └── stability_evaluator.py
├── experiments/ # configurations, logs, results
├── analysis/ # metrics and plots
├── tests/ # unit tests
├── docs/ # setup and workflow notes
├── figs/ # figures for report
├── README.md
└── .gitignore
```

## Requirements

- **Ubuntu 22.04** (native or WSL 2 on Windows 10/11)
- **ROS 2 Humble**
- **Gazebo Classic 11** (`gazebo 11.x`)
- **MoveIt 2** (`ros-humble-moveit`)
- **xarm_ros2** (UFACTORY), branch `humble` — external dependency, not
  copied into this repo
- Python 3 [dependencies](requirements.txt)

## Environment setup (for cloning this repo fresh)

### 1. Install ROS 2 and Gazebo (Ubuntu 22.04)

Follow the official instructions for **ROS 2 Humble Desktop** and
**Gazebo Classic 11**. Then install helper packages:

```bash
sudo apt install -y \
  python3-colcon-common-extensions \
  ros-humble-gazebo-ros-pkgs \
  ros-humble-gazebo-plugins \
  ros-humble-gazebo-ros2-control \
  ros-humble-moveit \
  ros-humble-ament-lint-common \
  ros-humble-ament-pep257
```

### 2. Clone xarm_ros2 into a ROS 2 workspace
```bash
mkdir -p ~/xarm_ws/src
cd ~/xarm_ws/src
git clone -b humble https://github.com/xArm-Developer/xarm_ros2.git
cd xarm_ros2
git submodule update --init --recursive
```

Record the exact commit for reproducibility (see [Attribution](#attribution)):
```bash
git rev-parse HEAD
```

### 3. Clone this repository
```bash
cd ~
git clone https://github.com/kanitafro/Jenga-Robot.git
```

### 4. Link the ROS 2 package into the workspace and build
```bash
ln -s ~/Jenga-Robot/simulation/ros2/jenga_robot ~/xarm_ws/src/jenga_robot

cd ~/xarm_ws
rosdep install --from-paths src --ignore-src -r -y --rosdistro humble
colcon build --symlink-install
```

Add the sourcing lines to `~/.bashrc`:
```bash
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc
echo "source ~/xarm_ws/install/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

### 5. Run
```bash
ros2 launch jenga_robot jenga_world.launch.py
```

See [`docs/quickstart.md`](./docs/quickstart.md) for the day-to-day relaunch procedure and
common fixes.

----

## Simulation parameters (documented assumptions)
These are simulation assumptions, not measured properties of real
wooden blocks. They are kept configurable in
`simulation/ros2/jenga_robot/models/jenga_block/model.sdf` and
`worlds/jenga_world.world`.

|Parameter	|Value	|Note|
| --- | --- | --- |
|Block size	|0.0511 × 0.0170 × 0.0099 m	|project-specified|
Block mass	|0.0045 kg	|~523 kg/m³ wood density assumption|
|Friction μ, μ₂	|1.0, 1.0	|simulation assumption|
|Restitution	|0.1	|simulation assumption|
|Gravity	|0 0 −9.81 m/s²	|Gazebo default|
|ODE solver iterations	|150	|for stable box stacking|
|Table pose|	0, −0.2086, 0	|in jenga_world.world|
|Table size	 |0.60 × 0.40 × 0.02 m	|demo table from xarm_ros2|
|Block resting | z	≈ 1.019945 m	|on the xArm demo table|

## Repository workflow
This repo is used from two places — **Windows** and **WSL (Ubuntu)**. To avoid divergence:

- Source of truth for code is WSL (~/Jenga-Robot), where ROS 2 and Gazebo run.

- Before editing anything on Windows, run in PowerShell:
```powershell
cd C:\Users\Korisnik\kanita\Jenga-Robot
git pull
```
- After editing on Windows (e.g. to-do.md), commit and push from Windows.
- Before editing in WSL, run `git pull` in `~/Jenga-Robot`.
- After editing in WSL, commit and push from `~/Jenga-Robot`.
- Never commit build artifacts: keep `build/`, `install/`, `log/`,
`__pycache__/` in `.gitignore`.

- GitHub HTTPS authentication uses a Personal Access Token as the password (**Settings** → **Developer settings** *(on the very bottom of Settings)* → ***Personal access tokens*** → **Tokens (classic), *scope repo***). Store it once with:
    ```bash
    git config --global credential.helper store
    ```


## Attribution
External code and tools used as building blocks, not as original work:

- **xarm_ros2** — UFACTORY official ROS 2 packages for the xArm robot.
Repository: https://github.com/xArm-Developer/xarm_ros2, branch
`humble`. Used as-is for the robot description, Gazebo world, and
controllers. No modifications are committed to this repo; launch files
were copied into `simulation/ros2/jenga_robot/launch/` and the
simulation world path was changed to load our own `jenga_world.world`.

- **ROS 2 Humble, Gazebo Classic 11, MoveIt 2** — standard
robotics middleware / simulator / motion-planning framework.

- **numpy-stl** — optional, used in `simulation/block_model/generate_stl.py` to generate STL files (a pure-Python fallback is provided in the same script).


### Notes before you commit

- The README mentions the exact `xarm_ros2` commit should be recorded — once you have it, add a line under *Attribution*: `Tested with xarm_ros2 @ <commit hash>`.
- The README assumes the file paths `docs/quickstart.md`, `simulation/ros2/jenga_robot/{launch,models,worlds}`, and `src/*.py` placeholders exist. They do, based on your earlier setup.
- If `requirements.txt` does not exist yet, either create it with `numpy`, `matplotlib`, `pytest` (and `numpy-stl` optional) or remove the mention from the README. Do not leave the README referring to a missing file.






