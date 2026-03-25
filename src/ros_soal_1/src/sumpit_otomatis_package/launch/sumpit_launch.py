from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():

    return LaunchDescription([

        Node(
            package="sumpit_otomatis_package",
            executable="logic_node.py",
            name="logic_node"
        ),
        Node(
            package="sumpit_otomatis_package",
            executable="gui_node.py",
            name="gui_node"
        )

    ])