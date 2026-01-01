---
sidebar_position: 1
title: Introduction to ROS 2
tableOfContents: true
---

import Link from '@docusaurus/Link';

# Introduction to ROS 2

<div class="hero hero--primary" style={{background: 'linear-gradient(135deg, #16213e 0%, #0f0f1a 100%)', padding: '3rem 0', margin: '1rem 0', borderRadius: '12px', boxShadow: '0 4px 6px rgba(0,0,0,0.1)'}}>

<div class="container" style={{textAlign: 'center', maxWidth: '1200px', margin: '0 auto', padding: '0 2rem'}}>

<h1 class="hero__title" style={{fontSize: '2.2rem', color: '#00d4ff', marginBottom: '1rem', fontWeight: '600', textShadow: '0 2px 4px rgba(0,0,0,0.3)'}}>
  Introduction to ROS 2
</h1>

<p class="hero__subtitle" style={{fontSize: '1.4rem', color: '#e6e6e6', maxWidth: '800px', margin: '0 auto 1.5rem', lineHeight: '1.6'}}>
  The next generation of the Robot Operating System, designed for modern robotics applications
</p>

</div>

</div>

## 🤖 What is ROS 2?

ROS 2 (Robot Operating System 2) is not an operating system but rather a flexible framework for writing robot software. It is a collection of tools, libraries, and conventions that aim to simplify the task of creating complex and robust robot behavior across a wide variety of robot platforms. ROS 2 is the next generation of the Robot Operating System, designed to address the limitations of ROS 1 and provide enhanced features for modern robotics applications.

<div class="content-section" style={{padding: '1.5rem', margin: '1.5rem 0'}}>

### Key Advantages of ROS 2

<div class="row">

<div class="col col--4" style={{padding: '1rem'}}>

<div class="card" style={{height: '100%', padding: '1rem'}}>

#### 🔐 Security
Built-in security features based on DDS Security specification

</div>

</div>

<div class="col col--4" style={{padding: '1rem'}}>

<div class="card" style={{height: '100%', padding: '1rem'}}>

#### ⚡ Real-time Capabilities
Support for time-sensitive applications with deterministic behavior

</div>

</div>

<div class="col col--4" style={{padding: '1rem'}}>

<div class="card" style={{height: '100%', padding: '1rem'}}>

#### 🌐 Distributed Systems
Enhanced support for complex distributed robotic systems

</div>

</div>

</div>

</div>

## 🧩 Key Concepts in ROS 2

### 🖥️ Nodes

In ROS 2, processes that are performing computation are called *nodes*. A single robot control system usually involves multiple nodes. For example, one node might control a laser range finder, another might subscribe to the laser data and provide processed information about obstacles, and a third might accept joystick commands from a user and transform them into motor commands for a robot.

Nodes in ROS 2 are implemented as programs written in any of the supported languages (C++, Python, etc.) and communicate with other nodes to perform tasks. Each node can perform a specific task and can be combined with other nodes to create complex robotic behaviors.

### 📦 Packages

ROS 2 introduces the concept of packages as the primary means of organizing software. A package can contain libraries, executables, configuration files, and other resources that are all relevant to a specific functionality. Packages are the fundamental unit of software organization in ROS 2 and provide a way to share and reuse code.

A package typically contains:
- Source code files
- Configuration files
- Launch files
- Test files
- Documentation
- Dependencies specification

### 📡 Topics and Messages

Nodes communicate with each other by exchanging messages. Messages are data structures, defined in special files called `.msg` files. Topics are named buses over which nodes exchange messages.

Topics in ROS 2 use a publish-subscribe communication pattern where:
- Publishers send messages to a topic
- Subscribers receive messages from a topic
- Multiple publishers and subscribers can exist for the same topic
- Communication is asynchronous

### 🔄 Services

In addition to the publish-subscribe pattern, ROS 2 supports request-response communication through services. Services allow nodes to send a request and receive a response, which is useful for operations that require a specific response or acknowledgment.

## 🏗️ Architecture of ROS 2

<div class="content-section" style={{padding: '1.5rem', margin: '1.5rem 0'}}>

### 🔵 DDS Implementation

ROS 2 uses a DDS (Data Distribution Service) implementation for communication between nodes. This provides:

<div class="row">

<div class="col col--3" style={{padding: '0.75rem'}}>

<div class="card feature-card">

<div class="feature-card-icon">⏱️</div>

<div class="feature-card-title">Real-time</div>

<div class="feature-card-description">

#### Real-time capabilities
For time-sensitive applications

</div>

</div>

</div>

<div class="col col--3" style={{padding: '0.75rem'}}>

<div class="card feature-card">

<div class="feature-card-icon">✅</div>

<div class="feature-card-title">Reliability</div>

<div class="feature-card-description">

#### Reliability
Ensures message delivery

</div>

</div>

</div>

<div class="col col--3" style={{padding: '0.75rem'}}>

<div class="card feature-card">

<div class="feature-card-icon">📈</div>

<div class="feature-card-title">Scalability</div>

<div class="feature-card-description">

#### Scalability
Supports complex distributed systems

</div>

</div>

</div>

<div class="col col--3" style={{padding: '0.75rem'}}>

<div class="card feature-card">

<div class="feature-card-icon">🔒</div>

<div class="feature-card-title">Security</div>

<div class="feature-card-description">

#### Security
Built-in security features

</div>

</div>

</div>

</div>

</div>

DDS implementations available in ROS 2 include:
- Fast DDS (default in ROS 2 Humble)
- Cyclone DDS
- RTI Connext DDS
- Eclipse Zenoh

### 📚 Client Libraries

ROS 2 provides client libraries for different programming languages:
- **rclcpp**: C++ client library
- **rclpy**: Python client library
- **rclrs**: Rust client library (community maintained)
- **rclc**: C client library (for microcontrollers)

### ⚙️ Quality of Service (QoS)

ROS 2 introduces Quality of Service (QoS) settings that allow fine-tuning of communication behavior. QoS settings include:
- Reliability (reliable vs. best-effort)
- Durability (transient-local vs. volatile)
- History (keep-all vs. keep-last)
- Rate limits and deadlines

## 🛠️ ROS 2 Tools

### 🖥️ Command Line Tools

ROS 2 provides various command-line tools for development and debugging:
- `ros2 run`: Run a node
- `ros2 launch`: Launch a system
- `ros2 topic`: Inspect and interact with topics
- `ros2 service`: Inspect and interact with services
- `ros2 action`: Inspect and interact with actions
- `ros2 node`: Inspect nodes
- `ros2 param`: Work with parameters

### 📊 Development Tools
- **RViz**: 3D visualization tool for robot data
- **rqt**: Graphical user interface toolkit
- **rosbag**: Recording and playback of ROS messages
- **ros2 doctor**: System diagnostics tool

## 🔄 Communication Patterns in ROS 2

### 📡 Topics (Publish/Subscribe)

The publish/subscribe pattern is used for one-way communication where publishers send messages to topics and subscribers receive messages from topics. This pattern is suitable for streaming data like sensor readings.

```python
# Publisher example
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalPublisher(Node):
    def __init__(self):
        super().__init__('minimal_publisher')
        self.publisher_ = self.create_publisher(String, 'topic', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = 'Hello World: %d' % self.i
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)
        self.i += 1
```

### 🔄 Services (Request/Response)

The service pattern is used for request/response communication. A client sends a request to a service and waits for a response. This pattern is suitable for operations that require a specific response.

```python
# Service example
from example_interfaces.srv import AddTwoInts
import rclpy
from rclpy.node import Node

class MinimalService(Node):
    def __init__(self):
        super().__init__('minimal_service')
        self.srv = self.create_service(AddTwoInts, 'add_two_ints', self.add_two_ints_callback)

    def add_two_ints_callback(self, request, response):
        response.sum = request.a + request.b
        self.get_logger().info('Incoming request\na: %d b: %d' % (request.a, request.b))
        return response
```

### 🎯 Actions

Actions are used for long-running tasks that may provide feedback and can be canceled. They combine the features of services and topics.

## ⚙️ Parameters in ROS 2

Parameters in ROS 2 allow nodes to be configured at runtime. Parameters can be:
- Declared within a node
- Set at launch time
- Changed during runtime
- Saved to configuration files

```python
# Parameter example
import rclpy
from rclpy.node import Node

class ParameterNode(Node):
    def __init__(self):
        super().__init__('parameter_node')

        # Declare parameters
        self.declare_parameter('my_parameter', 'default_value')

        # Get parameter value
        my_param = self.get_parameter('my_parameter').value
        self.get_logger().info(f'My parameter is: {my_param}')
```

## 🚀 Launch Files

Launch files in ROS 2 allow you to start multiple nodes with a single command and configure their parameters. They are written in Python and provide a powerful way to manage complex systems.

```python
# launch_example.py
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='demo_nodes_cpp',
            executable='talker',
            name='talker',
            parameters=[
                {'param_name': 'param_value'}
            ]
        ),
        Node(
            package='demo_nodes_cpp',
            executable='listener',
            name='listener'
        )
    ])
```

## 📋 Best Practices in ROS 2

### 🏗️ Node Design
- Keep nodes focused on a single responsibility
- Use appropriate QoS settings for your use case
- Implement proper error handling
- Use parameters for configuration
- Follow naming conventions

### 📦 Package Organization
- Use descriptive package names
- Organize files logically within packages
- Include proper documentation
- Specify dependencies clearly
- Follow the ROS 2 package structure

### 🧪 Testing
- Write unit tests for your nodes
- Use integration tests for multi-node systems
- Test with realistic scenarios
- Use tools like `launch_testing` for automated testing

## 🔐 Security in ROS 2

ROS 2 includes security features based on DDS Security specification:
- Authentication: Verify node identity
- Access control: Control who can access what
- Encryption: Protect data in transit

Security is enabled through configuration files that specify security policies.

## 🔄 Migration from ROS 1

Key differences between ROS 1 and ROS 2:
- Middleware: ROS 1 used custom transport, ROS 2 uses DDS
- Build system: ROS 1 used rosbuild/catkin, ROS 2 uses colcon
- Communication: ROS 2 has enhanced QoS settings
- Lifecycle: ROS 2 has explicit node lifecycle management
- Security: ROS 2 has built-in security features

## 📚 Summary

ROS 2 provides a robust framework for developing complex robotic applications with enhanced features compared to ROS 1. Understanding these core concepts is essential for effective robotics development. The combination of nodes, packages, topics, services, and actions provides a flexible architecture for building sophisticated robotic systems.

<div class="content-section" style={{padding: '1.5rem', textAlign: 'center', margin: '2rem 0'}}>

### Ready to Dive Deeper?

Continue to the next section to explore ROS 2 concepts in more detail.

<div style={{marginTop: '1rem'}}>
  <Link to="/module1/ros2-concepts" className="button button--primary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: '#007bff', border: 'none', color: 'white', fontWeight: '600', transition: 'all 0.3s ease', boxShadow: '0 4px 6px rgba(0,119,255,0.3)', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
    Next: ROS 2 Concepts →
  </Link>
</div>

</div>