# LLM Self-Driving Lab

An AI agent plans experiments, and a mobile robot runs them. Built in simulation with ROS 2, Nav2 and Gazebo.

A small self-driving lab: an LLM agent looks at past results and picks the next
experiment. A Clearpath Dingo robot carries the sample between lab stations to
run it. Every result goes back to the agent, so it can choose a better next run.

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

Copy the robot config:

    mkdir -p ~/clearpath && cp config/robot.yaml ~/clearpath/

Start the sim:

    ros2 launch launch/lab_sim.launch.py

Map the lab (in separate terminals):

    ros2 launch clearpath_nav2_demos slam.launch.py setup_path:=$HOME/clearpath/ use_sim_time:=true
    python3 scripts/mapping_drive.py

## Folders
- `worlds/`: Gazebo lab world
- `launch/`: launch files
- `scripts/`: mapping drive script
- `maps/`: saved map
- `config/`: robot config (Dingo DD100 with one 2D lidar)
