# Quick start — relaunch the simulation (Ubuntu / WSL)

Every time you open Ubuntu to work on this project:

## 1. Pull latest changes from GitHub

```bash
cd ~/Jenga-Robot
git pull
```

## 2. Source ROS 2 and the xArm workspace
```bash
source /opt/ros/humble/setup.bash
source ~/xarm_ws/install/setup.bash
```
(These are normally already in `~/.bashrc`; run them if a new terminal
complains that ros2 or jenga_robot is not found.)

## 3. Launch Gazebo
``bash
ros2 launch jenga_robot jenga_world.launch.py
``

This starts Gazebo Classic 11 with:
- **xArm6** robot on the wooden table
- table at pose (0, -0.2086, 0)
- 3 blue Jenga blocks (2 bottom touching + 1 on top)

Stop it with `Ctrl+C` in the same terminal.

## 4. Optional — spawn an extra block
In a second terminal:
```bash
source /opt/ros/humble/setup.bash
source ~/xarm_ws/install/setup.bash
ros2 run gazebo_ros spawn_entity.py \
  -entity jenga_block_4 \
  -file ~/Jenga-Robot/simulation/ros2/jenga_robot/models/jenga_block/model.sdf \
  -x 0.30 -y 0.05 -z 1.20

```
Resting block center on the table is z $\approx$ 1.019945 m.

## 5. If something looks wrong
- `/spawn_entity unavailable` → leftover Gazebo process:

```bash
killall -9 gzserver gzclient
```
then relaunch.
- **Black Gazebo window** → add `export LIBGL_ALWAYS_SOFTWARE=1` and relaunch.
- **Block moves upward** → World → Physics → Gravity must be `0 0 -9.8`.

## 6. When done — commit and push from Ubuntu
```bash
cd ~/Jenga-Robot
git status
git add <changed files>
git commit -m "Week X: short description"
git push
```