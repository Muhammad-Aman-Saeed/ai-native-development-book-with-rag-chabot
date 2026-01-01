---
sidebar_position: 3
title: Unity Integration
---

import Link from '@docusaurus/Link';

# Unity Integration for Robotics Simulation

<div class="hero hero--primary" style={{background: 'linear-gradient(135deg, #16213e 0%, #0f0f1a 100%)', padding: '3rem 0', margin: '1rem 0', borderRadius: '12px', boxShadow: '0 4px 6px rgba(0,0,0,0.1)'}}>

<div class="container" style={{textAlign: 'center', maxWidth: '1200px', margin: '0 auto', padding: '0 2rem'}}>

<h1 class="hero__title" style={{fontSize: '2.2rem', color: '#00d4ff', marginBottom: '1rem', fontWeight: '600', textShadow: '0 2px 4px rgba(0,0,0,0.3)'}}>
  Unity Integration
</h1>

<p class="hero__subtitle" style={{fontSize: '1.4rem', color: '#e6e6e6', maxWidth: '800px', margin: '0 auto 1.5rem', lineHeight: '1.6'}}>
  Game engine approach to robotics simulation
</p>

</div>

</div>

## Introduction to Unity for Robotics

Unity is a powerful cross-platform game engine that has found significant applications in robotics simulation. With its high-fidelity graphics, physics engine, and extensive asset library, Unity provides an alternative to traditional robotics simulators like Gazebo. The Unity Robotics Hub provides tools and packages specifically designed for robotics simulation and development.

## Unity Robotics Hub

The Unity Robotics Hub is a collection of tools and packages that facilitate robotics development in Unity:

### ROS# (ROS Sharp)
A .NET/Mono library that enables communication between Unity and ROS/ROS 2 systems.

### Unity ML-Agents
A toolkit for training intelligent agents using deep reinforcement learning.

### Unity Perception
Tools for generating synthetic training data for computer vision models.

### Unity Simulation
Scalable simulation for testing and training AI agents.

## Setting Up Unity for Robotics

### Installation Requirements
- Unity Hub (latest version)
- Unity Editor (2021.3 LTS or newer recommended)
- Visual Studio or Visual Studio Code
- ROS/ROS 2 installation

### Installing Robotics Packages
1. Open Unity Hub and create a new 3D project
2. In the Package Manager, install:
   - ROS# (ROS Sharp)
   - ML-Agents (if needed)
   - Perception package (if needed)

## Creating a Robot Model in Unity

Unity uses GameObjects to represent objects in the scene. To create a robot model:

```csharp
using UnityEngine;

public class RobotController : MonoBehaviour
{
    public float speed = 5.0f;
    public float rotationSpeed = 100.0f;
    
    // Start is called before the first frame update
    void Start()
    {
        
    }

    // Update is called once per frame
    void Update()
    {
        // Basic movement controls
        float moveHorizontal = Input.GetAxis("Horizontal");
        float moveVertical = Input.GetAxis("Vertical");

        Vector3 movement = new Vector3(moveHorizontal, 0.0f, moveVertical);
        transform.Translate(movement * speed * Time.deltaTime);
        
        // Rotation
        if (Input.GetKey(KeyCode.Q))
        {
            transform.Rotate(Vector3.up, -rotationSpeed * Time.deltaTime);
        }
        if (Input.GetKey(KeyCode.E))
        {
            transform.Rotate(Vector3.up, rotationSpeed * Time.deltaTime);
        }
    }
}
```

## Integrating with ROS/ROS 2

### Setting up ROS# Connection

First, install the ROS# package from the Unity Package Manager. Then create a ROS connection:

```csharp
using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using RosSharp;

public class RosConnector : MonoBehaviour
{
    public string rosBridgeServerUrl = "ws://192.168.1.1:9090";
    private RosSocket rosSocket;

    void Start()
    {
        RosBridgeClient.RosConnector rosConnector = GetComponent<RosBridgeClient.RosConnector>();
        rosConnector.Uri = new System.Uri(rosBridgeServerUrl);
        rosConnector.Connect();
    }
}
```

### Publishing Messages

To publish messages to ROS topics:

```csharp
using RosSharp;
using RosSharp.RosBridgeClient;
using Unity.Robotics.ROSTCPConnector;
using RosMessageTypes.Geometry;

public class CmdVelPublisher : MonoBehaviour
{
    private RosConnection ros;
    private string cmdVelTopic = "/cmd_vel";
    
    void Start()
    {
        ros = RosConnection.GetOrCreateInstance();
    }
    
    void Update()
    {
        // Example: Publish a velocity command
        float linearX = Input.GetAxis("Vertical");
        float angularZ = Input.GetAxis("Horizontal");
        
        Twist msg = new Twist(
            new Vector3(linearX, 0, 0),  // Linear velocity
            new Vector3(0, 0, angularZ)   // Angular velocity
        );
        
        ros.Publish(cmdVelTopic, msg);
    }
}
```

### Subscribing to Messages

To subscribe to ROS topics:

```csharp
using RosSharp;
using RosSharp.RosBridgeClient;
using Unity.Robotics.ROSTCPConnector;
using RosMessageTypes.Sensor;

public class LaserScanSubscriber : MonoBehaviour
{
    private RosConnection ros;
    private string laserScanTopic = "/scan";
    
    void Start()
    {
        ros = RosConnection.GetOrCreateInstance();
        ros.Subscribe<LaserScanMsg>(laserScanTopic, ScanCallback);
    }
    
    void ScanCallback(LaserScanMsg scan)
    {
        // Process laser scan data
        Debug.Log("Received scan with " + scan.ranges.Length + " points");
    }
}
```

## Physics Simulation in Unity

Unity's physics engine is based on NVIDIA's PhysX. For robotics applications:

### Configuring Physics Properties
- Set appropriate mass, drag, and angular drag values
- Configure collision detection modes
- Adjust physics timestep for accuracy vs. performance

### Joint Components
Unity provides various joint components for creating articulated robots:
- Fixed Joint: Rigid connection
- Hinge Joint: Rotational movement around one axis
- Slider Joint: Linear movement along one axis
- Character Joint: Specialized for ragdoll physics
- Configurable Joint: Fully customizable joint behavior

## Creating a Simulation Environment

### Basic Environment Setup

```csharp
using UnityEngine;

public class EnvironmentSetup : MonoBehaviour
{
    public GameObject robotPrefab;
    public Transform spawnPoint;
    public GameObject[] obstacles;
    
    void Start()
    {
        // Spawn robot at designated location
        Instantiate(robotPrefab, spawnPoint.position, spawnPoint.rotation);
        
        // Add random obstacles
        foreach(GameObject obstacle in obstacles)
        {
            Vector3 randomPos = new Vector3(
                Random.Range(-10f, 10f),
                0.5f,
                Random.Range(-10f, 10f)
            );
            Instantiate(obstacle, randomPos, Quaternion.identity);
        }
    }
}
```

### Lighting and Rendering
Unity's rendering pipeline can be configured for realistic sensor simulation:
- Use High Definition Render Pipeline (HDRP) for photorealistic rendering
- Configure lighting to match real-world conditions
- Set up cameras with appropriate parameters for computer vision tasks

## Perception Simulation

### Camera Simulation
Configure cameras to simulate various sensors:

```csharp
using UnityEngine;

public class CameraSimulator : MonoBehaviour
{
    public Camera cameraComponent;
    public float fov = 60f;
    public int width = 640;
    public int height = 480;
    
    void Start()
    {
        // Configure camera properties
        cameraComponent.fieldOfView = fov;
        
        // Set up render texture if needed
        RenderTexture renderTexture = new RenderTexture(width, height, 24);
        cameraComponent.targetTexture = renderTexture;
    }
    
    // Method to capture and process image
    public Texture2D CaptureImage()
    {
        RenderTexture currentRT = RenderTexture.active;
        RenderTexture.active = cameraComponent.targetTexture;
        
        cameraComponent.Render();
        
        Texture2D image = new Texture2D(cameraComponent.targetTexture.width, 
                                       cameraComponent.targetTexture.height);
        image.ReadPixels(new Rect(0, 0, cameraComponent.targetTexture.width, 
                                 cameraComponent.targetTexture.height), 0, 0);
        image.Apply();
        
        RenderTexture.active = currentRT;
        return image;
    }
}
```

### Point Cloud Generation
Unity can be used to generate synthetic point cloud data for LiDAR simulation.

## ML-Agents for Robot Learning

Unity ML-Agents allows for training AI agents using reinforcement learning:

### Setting up an Agent

```csharp
using Unity.MLAgents;
using Unity.MLAgents.Sensors;
using Unity.MLAgents.Actuators;

public class RobotAgent : Agent
{
    public override void OnEpisodeBegin()
    {
        // Reset environment at the start of each episode
    }

    public override void CollectObservations(VectorSensor sensor)
    {
        // Add observations about the environment
        sensor.AddObservation(transform.position);
        sensor.AddObservation(transform.rotation);
    }

    public override void OnActionReceived(ActionBuffers actions)
    {
        // Process actions from the neural network
        float forward = actions.ContinuousActions[0];
        float turn = actions.ContinuousActions[1];
        
        // Apply actions to the robot
        transform.position += transform.forward * forward * Time.deltaTime;
        transform.Rotate(Vector3.up, turn * Time.deltaTime);
        
        // Set rewards based on behavior
        SetReward(0.1f); // Small positive reward for staying alive
    }

    public override void Heuristic(in ActionBuffers actionsOut)
    {
        // Manual control for testing
        var continuousActionsOut = actionsOut.ContinuousActions;
        continuousActionsOut[0] = Input.GetAxis("Vertical");
        continuousActionsOut[1] = Input.GetAxis("Horizontal");
    }
}
```

## Performance Optimization

### Rendering Optimization
- Use occlusion culling for large environments
- Implement Level of Detail (LOD) for complex models
- Optimize textures and materials
- Use appropriate batching settings

### Physics Optimization
- Simplify collision meshes where possible
- Use appropriate fixed timestep settings
- Limit the number of active physics objects

### Memory Management
- Use object pooling for frequently instantiated objects
- Monitor and optimize memory usage
- Unload unused assets when possible

## Best Practices

1. **Modular Design**: Create reusable components for different robot types
2. **Realistic Parameters**: Use real-world values for physics properties
3. **Validation**: Compare simulation results with real-world data
4. **Documentation**: Comment code and document simulation parameters
5. **Version Control**: Use Git to track changes to simulation assets

## Troubleshooting Common Issues

### Connection Problems
- Verify ROS bridge server is running
- Check network connectivity between Unity and ROS
- Ensure correct topic names and message types

### Performance Issues
- Reduce scene complexity
- Optimize physics settings
- Use appropriate rendering settings

### Physics Issues
- Check mass and inertia values
- Verify joint configurations
- Adjust physics timestep if needed

## Summary

Unity provides a powerful platform for robotics simulation with high-quality graphics, physics simulation, and integration capabilities. By leveraging the Unity Robotics Hub, you can create sophisticated simulations that bridge the gap between virtual and real-world robotics development.

<div class="content-section" style={{padding: '1.5rem', textAlign: 'center', margin: '2rem 0'}}>

### Continue Learning

Explore more about digital twin exercises.

<div class="row" style={{marginTop: '1rem', gap: '1rem', justifyContent: 'center'}}>
  <Link to="/module2/gazebo-simulation" className="button button--secondary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: 'transparent', border: '2px solid #00d4ff', color: '#00d4ff', fontWeight: '600', transition: 'all 0.3s ease', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
    ← Previous: Gazebo Simulation
  </Link>
  <Link to="/module2/digital-twin-exercises" className="button button--primary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: '#007bff', border: 'none', color: 'white', fontWeight: '600', transition: 'all 0.3s ease', boxShadow: '0 4px 6px rgba(0,119,255,0.3)', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
    Next: Digital Twin Exercises →
  </Link>
</div>

</div>