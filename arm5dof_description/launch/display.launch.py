"""Show the 5-DOF arm in RViz with a slider window for every joint.

    ros2 launch arm5dof_description display.launch.py
    ros2 launch arm5dof_description display.launch.py gui:=false   # no sliders
"""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition, UnlessCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    pkg = get_package_share_directory('arm5dof_description')
    urdf_path = os.path.join(pkg, 'urdf', 'arm5dof.urdf')
    rviz_path = os.path.join(pkg, 'rviz', 'display.rviz')

    with open(urdf_path, 'r') as f:
        robot_description = f.read()

    gui = LaunchConfiguration('gui')

    return LaunchDescription([
        DeclareLaunchArgument('gui', default_value='true',
                              description='Open the joint slider window'),

        # Publishes the TF tree (link poses) from the URDF + /joint_states
        Node(package='robot_state_publisher', executable='robot_state_publisher',
             parameters=[{'robot_description': robot_description}]),

        # Slider window -> publishes /joint_states (handles the mimic finger)
        Node(package='joint_state_publisher_gui', executable='joint_state_publisher_gui',
             condition=IfCondition(gui)),
        Node(package='joint_state_publisher', executable='joint_state_publisher',
             condition=UnlessCondition(gui)),

        Node(package='rviz2', executable='rviz2', arguments=['-d', rviz_path]),
    ])
