from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    share = FindPackageShare('p03_robot_model')
    return LaunchDescription([
        IncludeLaunchDescription(PythonLaunchDescriptionSource(
            [share, '/launch/description.launch.py'])),
        Node(package='joint_state_publisher_gui', executable='joint_state_publisher_gui'),
        Node(package='rviz2', executable='rviz2', arguments=['-d', [share, '/rviz/model.rviz']]),
    ])
