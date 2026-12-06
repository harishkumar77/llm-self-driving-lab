import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
HOME = os.path.expanduser('~')

ARGUMENTS = [
    DeclareLaunchArgument('setup_path', default_value=HOME + '/clearpath/'),
    DeclareLaunchArgument('world', default_value='lab'),
    DeclareLaunchArgument('use_sim_time', default_value='true'),
    DeclareLaunchArgument('rviz', default_value='false'),
    DeclareLaunchArgument('generate', default_value='true'),
    DeclareLaunchArgument('headless', default_value='false'),
    DeclareLaunchArgument('x', default_value='0.0'),
    DeclareLaunchArgument('y', default_value='0.0'),
    DeclareLaunchArgument('z', default_value='0.3'),
    DeclareLaunchArgument('yaw', default_value='0.0'),
]

def generate_launch_description():
    cp = os.path.join(get_package_share_directory('clearpath_gz'), 'launch')
    world_path = os.path.join(PROJECT_DIR, 'worlds', 'lab')

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(cp, 'gz_sim.launch.py')),
        launch_arguments=[
            ('world', world_path),
            ('headless', LaunchConfiguration('headless')),
            ('setup_path', LaunchConfiguration('setup_path')),
        ],
    )
    robot = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(cp, 'robot_spawn.launch.py')),
        launch_arguments=[(k, LaunchConfiguration(k)) for k in
            ['use_sim_time', 'setup_path', 'world', 'rviz', 'generate', 'x', 'y', 'z', 'yaw']],
    )
    ld = LaunchDescription(ARGUMENTS)
    ld.add_action(gazebo)
    ld.add_action(robot)
    return ld
