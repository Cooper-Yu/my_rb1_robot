import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    package_name = 'my_rb1_description'
    package_directory = get_package_share_directory(package_name)

    urdf_file = 'my_rb1_robot.urdf'
    urdf_path = os.path.join(package_directory, 'urdf', urdf_file)

    with open(urdf_path, 'r') as infp:
        robot_desc = infp.read()

    rviz_config_file = 'display.rviz'
    rviz_config_path = os.path.join(package_directory, 'rviz', rviz_config_file)

    joint_state_publisher_gui_node = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
        name='joint_state_publisher_gui',
        output='screen',
        parameters=[{'robot_description': robot_desc}]
    )

    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': robot_desc}]
    )

    rviz_config_path = os.path.join(
    package_directory,
    'rviz',
    'display.rviz'
    )

    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        arguments=['-d', rviz_config_path]
    )

    return LaunchDescription([
        joint_state_publisher_gui_node,
        robot_state_publisher_node,
        rviz_node
    ])