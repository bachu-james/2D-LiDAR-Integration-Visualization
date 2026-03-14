   # lidar_rviz_viewer

Minimal ROS 2 package for visualizing 360-degree `LaserScan` data from an RPLIDAR A1M8 in RViz.

This repository is intentionally simple:
- it does not start the lidar driver
- it only opens `rviz2` with a ready-made scan display
- it works for ROS 2 Humble and ROS 2 Jazzy

## Project Video 
Video Link : https://www.youtube.com/watch?v=qseX4q27nQI


## Features

- RViz launch file for lidar-only visualization
- Preconfigured `LaserScan` display for `/scan`
- Lightweight package with no custom nodes
- Suitable for WSL and native Ubuntu installs

## Repository Structure

```text
2d_lidar_rviz/
|-- launch/
|   `-- view_rplidar.launch.py
|-- rviz/
|   `-- rplidar_view.rviz
|-- CMakeLists.txt
|-- package.xml
`-- README.md
```

## Requirements

- ROS 2 Humble or ROS 2 Jazzy
- `rviz2`
- An RPLIDAR driver already publishing `sensor_msgs/msg/LaserScan`
- A valid scan topic, usually `/scan`

## Install

Clone this repository into the `src` folder of your ROS 2 workspace:

```bash
cd ~/ros2_ws/src
git clone https://github.com/<your-username>/2d_lidar_rviz.git
cd ~/ros2_ws
colcon build --packages-select lidar_rviz_viewer
source install/setup.bash
```

If you are using ROS 2 Jazzy:

```bash
source /opt/ros/jazzy/setup.bash
cd ~/ros2_ws
colcon build --packages-select lidar_rviz_viewer
source install/setup.bash
```

If you are using ROS 2 Humble:

```bash
source /opt/ros/humble/setup.bash
cd ~/ros2_ws
colcon build --packages-select lidar_rviz_viewer
source install/setup.bash
```

## Usage

Start your RPLIDAR driver first. Once it is publishing scan data, launch RViz with:

```bash
ros2 launch lidar_rviz_viewer view_rplidar.launch.py
```

If your lidar publishes on a different topic:

```bash
ros2 launch lidar_rviz_viewer view_rplidar.launch.py scan_topic:=/your_scan_topic
```

## Verify the Lidar Topic

Before launching RViz, you can confirm the active scan topic:

```bash
ros2 topic list
ros2 topic echo /scan --once
```

If your driver uses another topic name, pass that topic in the launch command.

## RViz Notes

- The RViz config uses `laser` as the default fixed frame.
- If you see a fixed-frame error, set `Global Options -> Fixed Frame` in RViz to match your scan message frame, such as `laser`, `laser_frame`, or `rplidar_link`.
- The scan display is configured for a standard `sensor_msgs/msg/LaserScan` topic.

## WSL and Dual-Boot Notes

- On Windows 11 with WSLg, RViz should usually open directly.
- On older WSL setups, make sure X11 forwarding is working.
- On a dual-boot Ubuntu Jazzy setup, use the same repository in your native Linux ROS 2 workspace.

## Tested Use Case

This package is meant for:
- RPLIDAR A1M8
- 2D 360-degree scan visualization
- RViz-only viewing workflow

## License

MIT
