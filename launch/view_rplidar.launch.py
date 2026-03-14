from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    scan_topic = LaunchConfiguration("scan_topic")
    rviz_config = PathJoinSubstitution(
        [FindPackageShare("lidar_rviz_viewer"), "rviz", "rplidar_view.rviz"]
    )

    return LaunchDescription(
        [
            DeclareLaunchArgument(
                "scan_topic",
                default_value="/scan",
                description="LaserScan topic published by the lidar driver.",
            ),
            Node(
                package="rviz2",
                executable="rviz2",
                name="rplidar_rviz",
                output="screen",
                arguments=["-d", rviz_config],
                parameters=[{"use_sim_time": False}],
                remappings=[("/scan", scan_topic)],
            ),
        ]
    )
