# LLM Mobile Lab Robot

An LLM agent plans experiments and a Clearpath Dingo runs them in a simulated lab
(ROS 2 Jazzy, Gazebo Harmonic, Nav2).

Work in progress.

## Run the simulation

    ros2 launch ~/llm_lab_robot/launch/lab_sim.launch.py

Needs `~/clearpath/robot.yaml` (Dingo DD100 with one 2D lidar).

## Lab stations

| Station  | Color  | Position (x, y) |
|----------|--------|-----------------|
| Storage  | Blue   | (-3.9,  2.9)    |
| Dosing   | Green  | ( 3.9,  2.9)    |
| Furnace  | Orange | ( 3.9, -2.9)    |
| Analysis | Purple | (-3.9, -2.9)    |
