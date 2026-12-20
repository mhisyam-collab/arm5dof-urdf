# 5-axis robot arm with gripper (URDF)

**▶ Try it in your browser:** https://mhisyam-collab.github.io/arm5dof-urdf/

A simple teaching model of a **5-DOF articulated arm with a parallel-jaw gripper**, written in plain URDF using only boxes and cylinders (no mesh files). You can move it with sliders in two ways:

1. **In the browser**: open the web viewer (no install needed).
2. **In ROS 2 / RViz**: use `joint_state_publisher_gui`.

![joint chain](https://img.shields.io/badge/joints-5%20revolute%20%2B%20gripper-orange) ![ROS 2](https://img.shields.io/badge/ROS%202-Jazzy%20%7C%20Humble-blue)

## The robot

| # | Joint | Type | Axis | Range | Moves |
|---|-------|------|------|-------|-------|
| J1 | `base_yaw` | revolute | z | ±180° | turret on the base |
| J2 | `shoulder` | revolute | y | ±90° | upper arm (0.25 m) |
| J3 | `elbow` | revolute | y | ±135° | forearm (0.20 m) |
| J4 | `wrist_pitch` | revolute | y | ±100° | wrist (0.06 m) |
| J5 | `wrist_roll` | revolute | z | ±180° | gripper |
| G | `left_finger_joint` | prismatic | y | 0 to 30 mm | left finger |
| | `right_finger_joint` | prismatic (mimic) | −y | follows left | right finger |

- Zero pose: arm straight up, gripper closed. The tool point `tool0` is then at **z = 0.70 m**.
- `tool0` is a fixed frame between the fingertips: use it for forward and inverse kinematics exercises.
- Link tree: `base_link → turret_link → upper_arm_link → forearm_link → wrist_link → gripper_base_link → {left_finger_link, right_finger_link, tool0}`.
- Every link has inertial values (computed from its shape), so the model can be taken on to Gazebo.

## Repository layout

```
arm5dof_description/        ROS 2 package (ament_cmake)
├── urdf/arm5dof.urdf       the robot model
├── launch/display.launch.py
├── rviz/display.rviz
├── package.xml
└── CMakeLists.txt
docs/index.html             browser viewer with sliders (GitHub Pages)
tools/embed_urdf.py         copies the URDF into the viewer after you edit it
```

## 1. Web viewer (no ROS needed)

Open `docs/index.html` in a browser, or publish it with GitHub Pages:

1. Push this repository to GitHub.
2. Go to **Settings → Pages**, choose **Deploy from a branch**, branch `main`, folder `/docs`.
3. After a minute the viewer is at `https://<your-username>.github.io/<repo-name>/`.

The viewer has a slider for every joint, Home and Random pose buttons, a toggle for the link frames, and a live readout of the `tool0` position in the base frame. Students can also load their own URDF file (boxes, cylinders and spheres are drawn; meshes are skipped).

## 2. ROS 2 (RViz with sliders)

Tested layout for ROS 2 Jazzy (also works on Humble).

```bash
sudo apt install ros-$ROS_DISTRO-joint-state-publisher-gui ros-$ROS_DISTRO-robot-state-publisher ros-$ROS_DISTRO-rviz2

mkdir -p ~/ros2_ws/src && cd ~/ros2_ws/src
git clone https://github.com/<your-username>/<repo-name>.git
cd ~/ros2_ws
colcon build --packages-select arm5dof_description
source install/setup.bash

ros2 launch arm5dof_description display.launch.py
```

A slider window opens next to RViz; moving a slider publishes `/joint_states`, `robot_state_publisher` turns those into TF, and RViz draws the arm.

Useful commands while it runs:

```bash
ros2 topic echo /joint_states          # see the slider values
ros2 run tf2_ros tf2_echo base_link tool0   # end-effector pose (forward kinematics)
ros2 run tf2_tools view_frames         # PDF of the TF tree
check_urdf arm5dof_description/urdf/arm5dof.urdf   # from liburdfdom-tools
```

## Exercises for students

1. Change the upper arm length from 0.25 m to 0.30 m. Which two places in the URDF must change? (the link's visual/inertial **and** the `elbow` joint origin)
2. Derive the forward kinematics of `tool0` by hand and check it against the viewer readout or `tf2_echo`.
3. Add a sixth joint (wrist yaw) between `wrist_link` and `gripper_base_link`.
4. Convert the file to xacro and turn the link lengths into parameters.

## Editing the model

After you change `arm5dof.urdf`, run this so the web viewer shows the new version:

```bash
python3 tools/embed_urdf.py
```

## License
MJIIT, Universiti Teknologi Malaysia
