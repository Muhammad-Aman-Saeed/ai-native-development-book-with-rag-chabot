---
sidebar_position: 4
title: Digital Twin Exercises
---

import Link from '@docusaurus/Link';

# Digital Twin Exercises

<div class="hero hero--primary" style={{background: 'linear-gradient(135deg, #16213e 0%, #0f0f1a 100%)', padding: '3rem 0', margin: '1rem 0', borderRadius: '12px', boxShadow: '0 4px 6px rgba(0,0,0,0.1)'}}>

<div class="container" style={{textAlign: 'center', maxWidth: '1200px', margin: '0 auto', padding: '0 2rem'}}>

<h1 class="hero__title" style={{fontSize: '2.2rem', color: '#00d4ff', marginBottom: '1rem', fontWeight: '600', textShadow: '0 2px 4px rgba(0,0,0,0.3)'}}>
  Digital Twin Exercises
</h1>

<p class="hero__subtitle" style={{fontSize: '1.4rem', color: '#e6e6e6', maxWidth: '800px', margin: '0 auto 1.5rem', lineHeight: '1.6'}}>
  Practical exercises for simulation and digital twin development
</p>

</div>

</div>

## Exercise 1: Basic Robot Simulation in Gazebo

### Objective
Create a simple differential drive robot model and simulate it in Gazebo with basic movement controls.

### Requirements
1. Create a URDF model of a simple differential drive robot
2. Include two wheels and a caster
3. Add a camera sensor to the robot
4. Launch the robot in a Gazebo world
5. Control the robot using ROS 2 topics

### Steps
1. Create a new ROS 2 package called `diff_drive_sim`
2. Create the URDF file with appropriate links, joints, and Gazebo plugins
3. Create a launch file to spawn the robot in Gazebo
4. Test the robot's movement using `teleop_twist_keyboard`

### Solution Structure
```
diff_drive_sim/
├── urdf/
│   └── robot.urdf
├── launch/
│   └── robot.launch.py
├── worlds/
│   └── simple_room.world
└── CMakeLists.txt
```

### URDF Template
```xml
<?xml version="1.0" ?>
<robot name="diff_drive_robot" xmlns:xacro="http://www.ros.org/wiki/xacro">
  <!-- Base link -->
  <link name="base_link">
    <visual>
      <geometry>
        <cylinder radius="0.2" length="0.1"/>
      </geometry>
      <material name="blue">
        <color rgba="0 0 1 0.8"/>
      </material>
    </visual>
    <collision>
      <geometry>
        <cylinder radius="0.2" length="0.1"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="1"/>
      <inertia ixx="0.1" ixy="0" ixz="0" iyy="0.1" iyz="0" izz="0.1"/>
    </inertial>
  </link>

  <!-- Left wheel -->
  <link name="wheel_left">
    <visual>
      <geometry>
        <cylinder radius="0.05" length="0.02"/>
      </geometry>
      <material name="black">
        <color rgba="0 0 0 1"/>
      </material>
    </visual>
    <collision>
      <geometry>
        <cylinder radius="0.05" length="0.02"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="0.1"/>
      <inertia ixx="0.001" ixy="0" ixz="0" iyy="0.001" iyz="0" izz="0.001"/>
    </inertial>
  </link>

  <!-- Right wheel -->
  <link name="wheel_right">
    <visual>
      <geometry>
        <cylinder radius="0.05" length="0.02"/>
      </geometry>
      <material name="black">
        <color rgba="0 0 0 1"/>
      </material>
    </visual>
    <collision>
      <geometry>
        <cylinder radius="0.05" length="0.02"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="0.1"/>
      <inertia ixx="0.001" ixy="0" ixz="0" iyy="0.001" iyz="0" izz="0.001"/>
    </inertial>
  </link>

  <!-- Joints -->
  <joint name="wheel_left_joint" type="continuous">
    <parent link="base_link"/>
    <child link="wheel_left"/>
    <origin xyz="0 0.15 0" rpy="-1.57 0 0"/>
    <axis xyz="0 0 1"/>
  </joint>

  <joint name="wheel_right_joint" type="continuous">
    <parent link="base_link"/>
    <child link="wheel_right"/>
    <origin xyz="0 -0.15 0" rpy="-1.57 0 0"/>
    <axis xyz="0 0 1"/>
  </joint>

  <!-- Gazebo plugins -->
  <gazebo>
    <plugin name="diff_drive" filename="libgazebo_ros_diff_drive.so">
      <left_joint>wheel_left_joint</left_joint>
      <right_joint>wheel_right_joint</right_joint>
      <wheel_separation>0.3</wheel_separation>
      <wheel_diameter>0.1</wheel_diameter>
      <command_topic>cmd_vel</command_topic>
      <odometry_topic>odom</odometry_topic>
      <odometry_frame>odom</odometry_frame>
      <robot_base_frame>base_link</robot_base_frame>
    </plugin>
  </gazebo>
</robot>
```

### Launch File Template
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
    # Robot description parameter
    robot_desc = DeclareLaunchArgument(
        'robot_description',
        default_value='',
        description='Robot description'
    )

    # Get URDF file path
    pkg_path = get_package_share_directory('diff_drive_sim')
    urdf_file = os.path.join(pkg_path, 'urdf', 'robot.urdf')
    
    with open(urdf_file, 'r') as infp:
        robot_desc = infp.read()

    # Robot state publisher node
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        parameters=[{'robot_description': robot_desc}]
    )

    # Gazebo launch
    pkg_gazebo_ros = get_package_share_directory('gazebo_ros')
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_gazebo_ros, 'launch', 'gazebo.launch.py'),
        )
    )

    # Spawn entity node
    spawn_entity = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=['-topic', 'robot_description', '-entity', 'diff_drive_robot'],
        output='screen'
    )

    return LaunchDescription([
        robot_desc,
        robot_state_publisher,
        gazebo,
        spawn_entity
    ])
```

## Exercise 2: Unity Robot Simulation

### Objective
Create a simple robot in Unity and implement basic movement controls.

### Requirements
1. Create a robot model with appropriate colliders and rigidbodies
2. Implement differential drive kinematics
3. Add camera sensor simulation
4. Create a simple environment with obstacles
5. Implement basic navigation to avoid obstacles

### Steps
1. Create a new Unity 3D project
2. Build the robot model using primitive shapes
3. Add physics properties and colliders
4. Implement movement script
5. Add camera sensor simulation
6. Create a simple environment
7. Implement obstacle avoidance behavior

### Unity Script Template
```csharp
using UnityEngine;

public class DifferentialDrive : MonoBehaviour
{
    public WheelCollider leftWheel;
    public WheelCollider rightWheel;
    public Transform leftWheelTransform;
    public Transform rightWheelTransform;
    
    public float maxMotorTorque = 100f;
    public float maxSteeringAngle = 45f;
    
    private float motorInput;
    private float steeringInput;

    void Start()
    {
        
    }

    void Update()
    {
        // Get input
        motorInput = Input.GetAxis("Vertical");
        steeringInput = Input.GetAxis("Horizontal");
        
        // Update wheel transforms for visual
        UpdateWheel(leftWheel, leftWheelTransform);
        UpdateWheel(rightWheel, rightWheelTransform);
    }

    void FixedUpdate()
    {
        // Apply motor torque
        leftWheel.motorTorque = motorInput * maxMotorTorque;
        rightWheel.motorTorque = motorInput * maxMotorTorque;
        
        // Apply steering (for front wheels if applicable)
        // leftWheel.steerAngle = steeringInput * maxSteeringAngle;
        // rightWheel.steerAngle = steeringInput * maxSteeringAngle;
    }

    void UpdateWheel(WheelCollider collider, Transform wheelTransform)
    {
        Vector3 position;
        Quaternion rotation;
        collider.GetWorldPose(out position, out rotation);
        
        wheelTransform.position = position;
        wheelTransform.rotation = rotation;
    }
}
```

## Exercise 3: Sensor Simulation and Data Processing

### Objective
Implement sensor simulation and process the sensor data to detect obstacles.

### Requirements
1. Add a simulated LiDAR sensor to your robot
2. Process the sensor data to detect obstacles
3. Implement a simple obstacle avoidance algorithm
4. Visualize the sensor data in the simulation

### Steps
1. Add LiDAR sensor to your robot model
2. Create a script to simulate LiDAR data
3. Implement obstacle detection algorithm
4. Implement avoidance behavior
5. Visualize sensor readings

### LiDAR Simulation Template
```csharp
using UnityEngine;
using System.Collections.Generic;

public class LidarSimulation : MonoBehaviour
{
    public int numberOfRays = 360;
    public float maxDistance = 10f;
    public float fieldOfView = 360f;
    public LayerMask detectionMask;
    
    private float[] ranges;
    private List<Vector3> pointCloud;

    void Start()
    {
        ranges = new float[numberOfRays];
        pointCloud = new List<Vector3>();
    }

    void Update()
    {
        ScanEnvironment();
    }

    void ScanEnvironment()
    {
        float angleStep = fieldOfView / numberOfRays;
        float currentAngle = 0f;
        
        for (int i = 0; i < numberOfRays; i++)
        {
            float angleInRadians = currentAngle * Mathf.Deg2Rad;
            Vector3 direction = new Vector3(
                Mathf.Cos(angleInRadians),
                0,
                Mathf.Sin(angleInRadians)
            );
            
            // Rotate direction based on robot's current rotation
            direction = transform.rotation * direction;
            
            RaycastHit hit;
            if (Physics.Raycast(transform.position, direction, out hit, maxDistance, detectionMask))
            {
                ranges[i] = hit.distance;
                
                // Add point to point cloud for visualization
                pointCloud.Add(hit.point);
            }
            else
            {
                ranges[i] = maxDistance;
                
                // Add point at max distance for visualization
                Vector3 point = transform.position + direction * maxDistance;
                pointCloud.Add(point);
            }
            
            currentAngle += angleStep;
        }
    }

    public float[] GetRanges()
    {
        return ranges;
    }

    void OnDrawGizmos()
    {
        if (pointCloud != null)
        {
            foreach (Vector3 point in pointCloud)
            {
                Gizmos.color = Color.red;
                Gizmos.DrawSphere(point, 0.1f);
            }
        }
    }
}
```

## Exercise 4: ROS-Unity Integration

### Objective
Connect your Unity simulation to ROS/ROS 2 for bidirectional communication.

### Requirements
1. Set up ROS# connection in Unity
2. Publish sensor data from Unity to ROS
3. Subscribe to control commands from ROS
4. Implement a simple control loop

### Steps
1. Install ROS# package in Unity
2. Create ROS connection script
3. Implement publisher for sensor data
4. Implement subscriber for control commands
5. Test the integration

### ROS Connection Template
```csharp
using UnityEngine;
using RosSharp;
using RosSharp.RosBridgeClient;
using RosMessageTypes.Geometry;

public class UnityRosBridge : MonoBehaviour
{
    public string rosBridgeServerUrl = "ws://localhost:9090";
    private RosSocket rosSocket;
    
    private string cmdVelTopic = "/cmd_vel";
    private string laserScanTopic = "/scan";

    void Start()
    {
        RosBridgeClient.RosConnector rosConnector = GetComponent<RosBridgeClient.RosConnector>();
        rosConnector.Uri = new System.Uri(rosBridgeServerUrl);
        rosConnector.Connect();
        
        // Subscribe to command velocity topic
        rosSocket.Subscribe<TwistMsg>(cmdVelTopic, ReceiveCmdVel);
    }
    
    void ReceiveCmdVel(TwistMsg cmdVel)
    {
        // Process received velocity command
        float linearX = (float)cmdVel.linear.x;
        float angularZ = (float)cmdVel.angular.z;
        
        // Apply to robot movement
        ApplyVelocityCommand(linearX, angularZ);
    }
    
    void ApplyVelocityCommand(float linear, float angular)
    {
        // Implement the logic to apply velocity to your robot
        // This will depend on your robot's specific implementation
    }
    
    void PublishLaserScan(float[] ranges)
    {
        // Publish laser scan data to ROS
        // Implementation depends on your specific needs
    }
}
```

## Exercise 5: Advanced Simulation Scenario

### Objective
Create a complex simulation scenario with multiple robots and tasks.

### Requirements
1. Create multiple robot models in the simulation
2. Implement communication between robots
3. Design a task that requires coordination
4. Implement path planning and navigation
5. Add dynamic obstacles to the environment

### Steps
1. Extend your single robot simulation to multiple robots
2. Implement robot-to-robot communication
3. Design a coordination task (e.g., formation control, area coverage)
4. Implement path planning algorithms
5. Add dynamic elements to the environment
6. Test and validate the multi-robot system

## Assessment Criteria

### For Each Exercise:
- **Functionality (40%)**: Does the simulation work as expected?
- **Code Quality (25%)**: Is the code well-structured and documented?
- **Physics Accuracy (20%)**: Are the physics properties realistic?
- **Innovation (15%)**: Are there creative solutions or improvements?

## Additional Resources

1. [Gazebo Tutorials](http://gazebosim.org/tutorials)
2. [Unity Robotics Hub Documentation](https://github.com/Unity-Technologies/Unity-Robotics-Hub)
3. [ROS with Unity Integration Guide](https://github.com/siemens/ros-sharp)
4. [Robotics Simulation Best Practices](https://arxiv.org/abs/2008.12520)

## Troubleshooting Tips

1. **Physics Issues**: Check mass, inertia, and collision properties
2. **Performance Problems**: Optimize meshes and reduce scene complexity
3. **Connection Issues**: Verify ROS bridge setup and network connectivity
4. **Control Problems**: Check coordinate frame conventions and units

<div class="content-section" style={{padding: '1.5rem', textAlign: 'center', margin: '2rem 0'}}>

### Continue Learning

Explore the next module.

<div class="row" style={{marginTop: '1rem', gap: '1rem', justifyContent: 'center'}}>
  <Link to="/module2/unity-integration" className="button button--secondary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: 'transparent', border: '2px solid #00d4ff', color: '#00d4ff', fontWeight: '600', transition: 'all 0.3s ease', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
    ← Previous: Unity Integration
  </Link>
  <Link to="/module3/ai-robot-brain-intro" className="button button--primary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: '#007bff', border: 'none', color: 'white', fontWeight: '600', transition: 'all 0.3s ease', boxShadow: '0 4px 6px rgba(0,119,255,0.3)', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
    Next: Module 3 - AI Robot Brain →
  </Link>
</div>

</div>