
# WEEK 1 (21.12.-27.12.)
**Goal**: Have a functioning simulation environment containing the robot, table, and individual blocks.

- [x] Inspect BabaCAD and verify the available robot models.
- [x] Determine whether the **xArm6** can be used directly or requires an imported model.
- [x] Verify whether the required physics interactions are supported.
  - Result: FAILED in BabaCAD Robotics. Multi-body dynamic simulation exhibits object transform/identity swaps; cannot reliably track block poses after contact.
- [x] Decide on the primary simulation architecture.
  - Decision: **ROS 2 + Gazebo + MoveIt 2** using the official xarm_ros2 packages.
- [x]  Install and configure only the necessary software.
  - [x] Install Ubuntu
  - [x] Install ROS2 and Gazebo
- [x]  Create the simulation workcell.
  - With `ros2 launch jenga_robot jenga_world.launch.py`
- [x]  Add the table.
    - position of table at launch: `x=0, y=-0.208600, z=0`
- [x]  Model the Jenga blocks using the specified dimensions.
    - **jenga_block_1**: `x = 0.250000, y = -0.008500, z = 1.020000`
    - **jenga_block_2**: `x = 0.250000, y =  0.008500, z = 1.020000`
    - **jenga_block_3**: `x = 0.250000, y =  0.000000, z = 1.030900`
- [x]  Configure visual and collision geometry.
- [x]  Define gravity and initial physical parameters.
- [x]  Arrange individual blocks on the table. **[tested on 3]**
- [x]  Verify that the blocks interact correctly with the environment.

Running Gazebo again:
```
source /opt/ros/humble/setup.bash
```
```
source ~/xarm_ws/install/setup.bash
```
```
ros2 launch jenga_robot jenga_world.launch.py
```

Spawning new blocks (change the name after `-entity`: e.g. `-entity jenga_block_4`): 
```
ros2 run gazebo_ros spawn_entity.py  -entity jenga_block_1 -file ~/Jenga-Robot/simulation/ros2/jenga_robot/models/jenga_block/model.sdf -x 0.0 -y 0.0 -z 1.20 
```

Initial top of the jenga block: `z = 1.019945` (top of the table: `z = 1.015`)

Commit to Github (from Ubuntu):
```
cd ~/Jenga-Robot
git add simulation/ros2/jenga_robot/
git commit -m "Week 1: blue Jenga block model verified in Gazebo Classic; stacking and gravity tested"
git push
```

***[WEEK 1 FINISHED ON 25.12.2026.]***

---


# WEEK 2 (28.12.-3.1.)
Goal: Make the robot perform basic pick-and-place operations and implement a working stability calculation.

**Part A: Pick-and-place**
1. Configure the robot end effector or gripper.
2. Define a grasp pose.
3. Define an approach pose.
4. Implement grasping.
5. Lift the block.
6. Move it to a target position.
7. Release the block.
8. Verify that the block remains in the intended location.
9. Repeat with several blocks.

Start with a single block before attempting complete tower construction.

**Part B: Tower construction**
1. Define the target tower geometry.
2. Implement the three-block-per-layer arrangement.
3. Alternate layer orientation by 90 degrees.
4. Define predefined target coordinates.
5. Test construction of a short tower.

**Part C: Stability algorithm**
1. Implement block-state representation.
2. Implement individual block center-of-mass calculations.
3. Implement combined center-of-mass calculations.
4. Identify supporting contact regions.
5. Implement support-polygon calculation.
6. Check projected center of mass against the support polygon.
7. Test the algorithm using manually defined tower configurations.
8. Test stable and deliberately unstable configurations.


---

# WEEK 3 (4.1.-10.1.)

**Goal**: Complete both placement strategies and connect the stability algorithm to the robot's placement decisions.

**Tasks**
1. Implement the conventional baseline.
2. Make the baseline place blocks at predefined positions.
3. Implement candidate placement generation or evaluation.
4. Connect candidate placement evaluation to the stability algorithm.
5. Implement the stability-aware strategy.
6. Reject candidate placements that violate the stability constraint.
7. Select an acceptable candidate.
8. Execute the corresponding pick-and-place operation.
9. Update the tower state after each placement.
10. Test complete tower construction using both strategies.
11. Fix integration and manipulation failures.
12. Record preliminary results.

**Deliverables**
- Complete baseline strategy.
- Complete stability-aware strategy.
- Integrated stability evaluation and placement selection.
- Working construction simulation for both strategies.
- Preliminary comparative results.

End-of-week requirement: Both strategies must work before beginning the final experiment campaign.



---

# WEEK 4 (11.1.-14.1.)

Goal: Complete the simulation evaluation and produce quantitative results for both research questions.

**Tasks**
1. Define the final experimental configurations.
2. Define construction success and failure criteria.
3. Fix the initial block arrangement.
4. Fix robot and simulation parameters.
5. Run multiple baseline trials.
6. Run multiple stability-aware trials.
7. Record every placement attempt.
8. Record tower collapses.
9. Record failed placements.
10. Record total construction time.
11. Calculate construction success rates.
12. Compare both strategies.
13. Generate plots and tables.
14. Inspect unsuccessful experiments.
15. Document failure cases.
16. Save the final simulation configuration and results.
17. Record a demonstration video.
