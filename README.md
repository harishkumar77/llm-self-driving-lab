# LLM Mobile Lab Robot

A small self-driving lab in simulation. An LLM agent plans experiments, and a
Clearpath Dingo mobile robot runs them by carrying samples between lab stations.

Built with ROS 2 Jazzy, Gazebo Harmonic, slam_toolbox and Nav2.

**Status: work in progress**

## Done so far
- Lab world in Gazebo: a 10 m x 8 m room with 4 stations and 2 shelves
- Clearpath Dingo with a 2D lidar, spawned with a custom launch file
- Script that drives the robot around the lab on its own for mapping
- Map of the lab built with slam_toolbox

## Next
- Nav2 navigation between stations
- Behavior tree that runs one full experiment, with retries
- Station nodes (storage, dosing, furnace, analysis)
- LLM agent that picks the next experiment and explains why
- Safety check on every command and a log of every run
- Comparison of the agent against random search

## Lab stations

| Station  | Color  | Position (x, y) |
|----------|--------|-----------------|
| Storage  | Blue   | (-3.9,  2.9)    |
| Dosing   | Green  | ( 3.9,  2.9)    |
| Furnace  | Orange | ( 3.9, -2.9)    |
| Analysis | Purple | (-3.9, -2.9)    |

## Run it

Needs ROS 2 Jazzy, Gazebo Harmonic and the Clearpath simulator:

    sudo apt install ros-jazzy-clearpath-simulator ros-jazzy-clearpath-nav2-demos

Robot config goes in `~/clearpath/robot.yaml` (Dingo DD100 with one 2D lidar).

Start the sim:

    ros2 launch ~/llm_lab_robot/launch/lab_sim.launch.py

Map the lab (in separate terminals):

    ros2 launch clearpath_nav2_demos slam.launch.py setup_path:=$HOME/clearpath/ use_sim_time:=true
    python3 ~/llm_lab_robot/scripts/mapping_drive.py

## Folders
- `worlds/`: Gazebo lab world
- `launch/`: launch files
- `scripts/`: mapping drive script
- `maps/`: saved map
