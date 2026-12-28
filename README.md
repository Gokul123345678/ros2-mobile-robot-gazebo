# ROS 2 Two-Wheeled Robot in Gazebo

My name is Gokul Parthasarathy. I am an MSc Artificial Intelligence and Robotics student at the University of Hertfordshire.

This project is a small two-wheeled robot with a LiDAR, a camera and an IMU. I can see it in RViz, put it in a house in Gazebo and drive it with the keyboard. I made it to learn how a robot is described in ROS 2, and I use the same robot in my other projects.

## What you need

- Ubuntu 22.04
- ROS 2 Humble
- Gazebo Classic

Install the packages with:

```bash
sudo apt update
sudo apt install ros-humble-xacro ros-humble-robot-state-publisher ros-humble-joint-state-publisher-gui ros-humble-gazebo-ros-pkgs ros-humble-teleop-twist-keyboard ros-humble-tf2-geometry-msgs ros-humble-tf2-tools python3-colcon-common-extensions
```

## Download and build

```bash
mkdir -p ~/robot_ws/src
cd ~/robot_ws/src
git clone https://github.com/Gokul123345678/ros2-mobile-robot-gazebo.git
cd ~/robot_ws
source /opt/ros/humble/setup.bash
colcon build --symlink-install
source install/setup.bash
```

You need to run the two `source` commands again in every new terminal.

## Option 1: Look at the robot in RViz

```bash
ros2 launch p03_robot_model view.launch.py
```

A small window with sliders opens too. Move the sliders to turn the wheels. The robot cannot drive here, because there is no simulator. Press `Ctrl+C` to stop it before you try option 2.

## Option 2: Drive the robot in Gazebo

**Terminal 1:** start the simulation.

```bash
ros2 launch p03_robot_model sim.launch.py rviz:=true
```

**Terminal 2:** drive with the keyboard.

```bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard --ros-args -p speed:=0.2 -p turn:=0.6
```

Click on terminal 2 and press `i` to go forward, `j` and `l` to turn, `,` to go back and `k` to stop. The red dots in RViz are the walls that the LiDAR sees.

**Terminal 3:** find the nearest obstacle.

```bash
ros2 run p03_robot_model tf_inspector
```

It prints the position of the nearest obstacle twice: first as the LiDAR sees it, and then measured from the place where the robot started.

## The robot

| Part | Details |
|---|---|
| Body | 30 cm x 20 cm x 8 cm |
| Wheels | 5 cm radius, 24 cm apart, with a small ball at the back for balance |
| LiDAR | 360 points, 0.12 m to 8 m, 10 times a second |
| Camera | 640 x 480, 15 times a second |
| IMU | 50 times a second |

| Topic | What it carries |
|---|---|
| `/cmd_vel` | The speed I send to the robot |
| `/odom` | Where the robot thinks it is |
| `/scan` | LiDAR distances |
| `/camera/image_raw` | Camera picture |
| `/imu` | Turning and acceleration |

## How it works

**URDF** is like a LEGO instruction sheet. It says which parts the robot has and how they join. The body is a link, the wheel is a link, and a joint connects them.

**TF2** knows where every part is compared to the others. You can touch your nose with your eyes closed because you know where your hand is. TF2 does this for the robot.

This is the TF tree of my robot:

![TF tree of the robot](docs/tf_tree.png)

To make this picture yourself, keep the simulation running and use this command in another terminal:

```bash
ros2 run tf2_tools view_frames
```

It listens for 5 seconds and saves a PDF in the folder you are in.

| File | What it does |
|---|---|
| `urdf/robot.urdf.xacro` | The body, wheels and sensors |
| `urdf/gazebo_plugins.xacro` | Makes the motors and sensors work in Gazebo |
| `launch/view.launch.py` | Opens the robot in RViz |
| `launch/sim.launch.py` | Opens the robot in Gazebo |
| `p03_robot_model/tf_inspector.py` | Finds the nearest obstacle with TF2 |
| `worlds/` | The house, and three other worlds for my next projects |

## Problems I had

**1. `tf_inspector` did not show me the nearest obstacle.** I ran this command:

```bash
ros2 run p03_robot_model tf_inspector
```

I expected to see the obstacles near the robot, but the terminal was full of this warning:

```text
Warning: TF_OLD_DATA ignoring data from the past for frame left_wheel
```

The reason was my own mistake. I had started both launch files at the same time:

- `view.launch.py`, which opens RViz with the sliders
- `sim.launch.py`, which opens Gazebo

Both were sending wheel positions for the same robot, so ROS 2 got two different answers and ignored one of them.

To fix it, I pressed `Ctrl+C` to stop `view.launch.py`. Then I ran only these two commands, each in its own terminal:

```bash
ros2 launch p03_robot_model sim.launch.py rviz:=true
```

```bash
ros2 run p03_robot_model tf_inspector
```

What I learned: use `view.launch.py` or `sim.launch.py`, but never both together.
To get to know about the complete structure of the robot part use this command : ros2 run tf2_tools view_frames


**2. The robot was hard to control.** I pressed `q` many times on the keyboard program and the speed went up to almost 5 m/s, which is far too fast for a small robot. Now I start it at 0.2 m/s.

## What I want to add next

- A better looking body
- A real version of this robot with an Arduino
- A map of the house with SLAM

## Contact

**Gokul Parthasarathy**  
MSc Artificial Intelligence and Robotics, University of Hertfordshire  
[GitHub](https://github.com/Gokul123345678)

## License

MIT
