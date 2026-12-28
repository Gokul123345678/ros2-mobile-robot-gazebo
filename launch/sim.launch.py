from launch import LaunchDescription
from launch.actions import (DeclareLaunchArgument, IncludeLaunchDescription,
                            SetEnvironmentVariable)
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    share = FindPackageShare('p03_robot_model')
    arg = LaunchConfiguration
    return LaunchDescription([
        DeclareLaunchArgument('world', default_value='house.world'),
        DeclareLaunchArgument('x', default_value='0.0'),
        DeclareLaunchArgument('y', default_value='0.0'),
        DeclareLaunchArgument('yaw', default_value='0.0'),
        DeclareLaunchArgument('gui', default_value='true'),
        DeclareLaunchArgument('rviz', default_value='false'),
        DeclareLaunchArgument('camera_pitch', default_value='0.0'),
        SetEnvironmentVariable('GAZEBO_MODEL_DATABASE_URI', ''),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                [FindPackageShare('gazebo_ros'), '/launch/gazebo.launch.py']),
            launch_arguments={'world': [share, '/worlds/', arg('world')],
                              'gui': arg('gui')}.items()),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([share, '/launch/description.launch.py']),
            launch_arguments={'use_sim_time': 'true',
                              'camera_pitch': arg('camera_pitch')}.items()),
        Node(package='gazebo_ros', executable='spawn_entity.py', output='screen',
             arguments=['-topic', 'robot_description', '-entity', 'gokul_bot',
                        '-x', arg('x'), '-y', arg('y'), '-z', '0.02', '-Y', arg('yaw'),
                        '-timeout', '120']),
        Node(package='rviz2', executable='rviz2', condition=IfCondition(arg('rviz')),
             arguments=['-d', [share, '/rviz/robot.rviz']],
             parameters=[{'use_sim_time': True}]),
    ])
