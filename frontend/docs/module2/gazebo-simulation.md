---
sidebar_position: 2
title: Gazebo Simulation
---

import Link from '@docusaurus/Link';

# Gazebo Simulation for Robotics

<div class="hero hero--primary" style={{background: 'linear-gradient(135deg, #16213e 0%, #0f0f1a 100%)', padding: '3rem 0', margin: '1rem 0', borderRadius: '12px', boxShadow: '0 4px 6px rgba(0,0,0,0.1)'}}>

<div class="container" style={{textAlign: 'center', maxWidth: '1200px', margin: '0 auto', padding: '0 2rem'}}>

<h1 class="hero__title" style={{fontSize: '2.2rem', color: '#00d4ff', marginBottom: '1rem', fontWeight: '600', textShadow: '0 2px 4px rgba(0,0,0,0.3)'}}>
  Gazebo Simulation
</h1>

<p class="hero__subtitle" style={{fontSize: '1.4rem', color: '#e6e6e6', maxWidth: '800px', margin: '0 auto 1.5rem', lineHeight: '1.6'}}>
  3D simulation environment for robotics development
</p>

</div>

</div>

## Introduction to Gazebo

Gazebo is a 3D simulation environment that enables accurate and efficient testing of robotics algorithms, designs, and concepts. It provides high-fidelity physics simulation, realistic rendering, and convenient programmatic interfaces. Gazebo is widely used in robotics research and development, particularly in conjunction with ROS and ROS 2.

## Key Features of Gazebo

### Physics Simulation
Gazebo uses the Open Dynamics Engine (ODE), Bullet Physics, Simbody, and DART as physics engines to provide realistic simulation of rigid body dynamics, collisions, and contacts.

### Rendering
Gazebo provides high-quality rendering through its OGRE-based visualization engine, allowing for realistic lighting, shadows, and textures.

### Sensors
Gazebo includes simulation of various sensors:
- Camera sensors (monocular, stereo, depth)
- LiDAR and 3D laser scanners
- IMU sensors
- GPS sensors
- Force/torque sensors
- Contact sensors

### Plugins
Gazebo's plugin architecture allows for custom simulation components:
- Model plugins for custom robot behaviors
- World plugins for custom world behaviors
- Sensor plugins for custom sensor models
- GUI plugins for custom interfaces

## Installing Gazebo

For ROS 2 Humble Hawksbill users, Gazebo can be installed as part of the ROS 2 desktop package:

```bash
sudo apt install ros-humble-gazebo-ros-pkgs
```

Alternatively, install Gazebo Garden directly:

```bash
curl -sSL http://get.gazebosim.org | sh
sudo apt-get install gz-harmonic
```

## Creating a Gazebo World

A Gazebo world file defines the environment in which robots operate. Here's a basic example:

```xml
<?xml version="1.0" ?>
<sdf version="1.7">
  <world name="simple_world">
    <!-- Include a model from the model database -->
    <include>
      <uri>model://ground_plane</uri>
    </include>
    
    <!-- Include the sun -->
    <include>
      <uri>model://sun</uri>
    </include>
    
    <!-- Define a simple box obstacle -->
    <model name="box">
      <pose>2 2 0.5 0 0 0</pose>
      <link name="link">
        <collision name="collision">
          <geometry>
            <box>
              <size>1 1 1</size>
            </box>
          </geometry>
        </collision>
        <visual name="visual">
          <geometry>
            <box>
              <size>1 1 1</size>
            </box>
          </geometry>
          <material>
            <ambient>1 0 0 1</ambient>
            <diffuse>1 0 0 1</diffuse>
          </material>
        </visual>
      </link>
    </model>
  </world>
</sdf>
```

## Integrating Robots with Gazebo

To integrate a robot model with Gazebo, you need to add Gazebo-specific tags to your URDF model:

```xml
<!-- Transmission for ROS Control -->
<transmission name="tran1">
  <type>transmission_interface/SimpleTransmission</type>
  <joint name="wheel_left_joint">
    <hardwareInterface>hardware_interface/VelocityJointInterface</hardwareInterface>
  </joint>
  <actuator name="motor1">
    <hardwareInterface>hardware_interface/VelocityJointInterface</hardwareInterface>
    <mechanicalReduction>1</mechanicalReduction>
  </actuator>
</transmission>

<!-- Gazebo plugin for ROS Control -->
<gazebo>
  <plugin name="gazebo_ros_control" filename="libgazebo_ros_control.so">
    <robotNamespace>/diff_drive_robot</robotNamespace>
  </plugin>
</gazebo>

<!-- Gazebo plugin for a camera sensor -->
<gazebo reference="camera_link">
  <sensor type="camera" name="camera1">
    <update_rate>30.0</update_rate>
    <camera name="head">
      <horizontal_fov>1.3962634</horizontal_fov>
      <image>
        <width>800</width>
        <height>600</height>
        <format>R8G8B8</format>
      </image>
      <clip>
        <near>0.1</near>
        <far>100</far>
      </clip>
    </camera>
    <plugin name="camera_controller" filename="libgazebo_ros_camera.so">
      <alwaysOn>true</alwaysOn>
      <updateRate>0.0</updateRate>
      <cameraName>diff_drive_robot/camera1</cameraName>
      <imageTopicName>image_raw</imageTopicName>
      <cameraInfoTopicName>camera_info</cameraInfoTopicName>
      <frameName>camera_link</frameName>
    </plugin>
  </sensor>
</gazebo>
```

## Launching Gazebo with ROS 2

To launch Gazebo with your robot model, create a launch file:

```python
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    # Launch Gazebo World
    pkg_gazebo_ros = get_package_share_directory('gazebo_ros')
    
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_gazebo_ros, 'launch', 'gazebo.launch.py'),
        )
    )

    return LaunchDescription([
        gazebo,
    ])
```

## Controlling Robots in Gazebo

To control your robot in Gazebo, you can use ROS 2 topics and services. For a differential drive robot, you would typically publish to the `/cmd_vel` topic:

```python
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class RobotController(Node):
    def __init__(self):
        super().__init__('robot_controller')
        self.publisher = self.create_publisher(Twist, '/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = Twist()
        msg.linear.x = 1.0  # Move forward at 1 m/s
        msg.angular.z = 0.5  # Rotate at 0.5 rad/s
        self.publisher.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    robot_controller = RobotController()
    rclpy.spin(robot_controller)
    robot_controller.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Advanced Gazebo Features

### Custom Sensors
You can create custom sensors by writing Gazebo plugins that implement the SensorPlugin interface.

### Physics Properties
Fine-tune physics properties like gravity, damping, and friction coefficients:

```xml
<world name="custom_physics_world">
  <gravity>0 0 -9.8</gravity>
  <physics type="ode">
    <max_step_size>0.001</max_step_size>
    <real_time_factor>1</real_time_factor>
    <real_time_update_rate>1000</real_time_update_rate>
  </physics>
</world>
```

### Dynamic Obstacles
Create moving obstacles or dynamic elements in your simulation using model plugins.

## Best Practices

1. **Start Simple**: Begin with basic models and gradually add complexity
2. **Validate Physics**: Ensure your model's physical properties match the real robot
3. **Optimize Performance**: Use appropriate mesh simplification and physics parameters
4. **Test Incrementally**: Test each component separately before integration
5. **Document Models**: Include proper metadata and documentation with your models

## Troubleshooting Common Issues

### Robot Falls Through Ground
- Check that collision geometries are properly defined
- Verify that the robot has appropriate mass and inertial properties

### Control Issues
- Ensure proper transmission definitions
- Check that controller parameters are correctly configured

### Performance Problems
- Simplify collision and visual meshes
- Adjust physics update rates
- Reduce the number of active sensors

## Summary

Gazebo provides a powerful simulation environment for robotics development. By understanding its features and capabilities, you can create realistic simulations that bridge the gap between algorithm development and real-world deployment.

<div class="content-section" style={{padding: '1.5rem', textAlign: 'center', margin: '2rem 0'}}>

### Continue Learning

Explore more about Unity integration.

<div class="row" style={{marginTop: '1rem', gap: '1rem', justifyContent: 'center'}}>
  <Link to="/module2/digital-twin-intro" className="button button--secondary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: 'transparent', border: '2px solid #00d4ff', color: '#00d4ff', fontWeight: '600', transition: 'all 0.3s ease', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
    ← Previous: Digital Twin Introduction
  </Link>
  <Link to="/module2/unity-integration" className="button button--primary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: '#007bff', border: 'none', color: 'white', fontWeight: '600', transition: 'all 0.3s ease', boxShadow: '0 4px 6px rgba(0,119,255,0.3)', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
    Next: Unity Integration →
  </Link>
</div>

</div>