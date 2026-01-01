---
sidebar_position: 3
title: ROS 2 Architecture
---

import Link from '@docusaurus/Link';

# ROS 2 Architecture

<div class="hero hero--primary" style={{background: 'linear-gradient(135deg, #16213e 0%, #0f0f1a 100%)', padding: '3rem 0', margin: '1rem 0', borderRadius: '12px', boxShadow: '0 4px 6px rgba(0,0,0,0.1)'}}>

<div class="container" style={{textAlign: 'center', maxWidth: '1200px', margin: '0 auto', padding: '0 2rem'}}>

<h1 class="hero__title" style={{fontSize: '2.2rem', color: '#00d4ff', marginBottom: '1rem', fontWeight: '600', textShadow: '0 2px 4px rgba(0,0,0,0.3)'}}>
  ROS 2 Architecture
</h1>

<p class="hero__subtitle" style={{fontSize: '1.4rem', color: '#e6e6e6', maxWidth: '800px', margin: '0 auto 1.5rem', lineHeight: '1.6'}}>
  Understanding the architecture of Robot Operating System 2
</p>

</div>

</div>

## Overview of ROS 2 Architecture

The architecture of ROS 2 represents a significant evolution from ROS 1, addressing many of the limitations of the previous version while maintaining the core principles that made ROS successful. The new architecture is built around a distributed computing model using DDS (Data Distribution Service) as the underlying communication middleware, providing enhanced capabilities for real-time systems, security, and scalability.

## Core Architecture Components

### Client Libraries (rcl)
The client libraries form the core of ROS 2's architecture, providing language-specific APIs that abstract the underlying DDS implementation. The main client libraries are:

- **rclcpp**: C++ client library
- **rclpy**: Python client library
- **rclrs**: Rust client library (community maintained)

These libraries handle the communication between user code and the DDS implementation, providing a consistent API across different programming languages.

### ROS Middleware (RMW)
The ROS Middleware (RMW) layer provides an abstraction between the client libraries and the DDS implementations. This allows ROS 2 to work with different DDS vendors without requiring changes to the client libraries. The RMW layer handles:

- DDS vendor abstraction
- Message type support
- Quality of Service mapping
- Service and action implementation

### DDS Implementation Layer
ROS 2 uses DDS implementations as the underlying communication middleware. Available DDS implementations include:

- **Fast DDS**: Default implementation in ROS 2 Humble
- **Cyclone DDS**: Lightweight implementation
- **RTI Connext DDS**: Commercial implementation
- **Eclipse Zenoh**: Newer implementation with additional capabilities

## Communication Architecture

### Publish-Subscribe Pattern
The publish-subscribe pattern remains the primary communication mechanism in ROS 2:

```
Publisher Node → DDS → Subscriber Node
```

Key features:
- Asynchronous communication
- Multiple publishers and subscribers per topic
- Data distribution via DDS
- Quality of Service (QoS) configuration

### Service-Client Pattern
Request-response communication for synchronous operations:

```
Client Node → DDS → Service Node
```

Features:
- Synchronous request-response pattern
- Request and response message types
- Built-in timeout mechanisms

### Action Architecture
For long-running tasks with feedback and goal management:

```
Action Client → DDS → Action Server
     ↕              ↕
Feedback/Result ← DDS → Feedback/Result
```

Components:
- Goal: Request for action execution
- Feedback: Periodic updates during execution
- Result: Final outcome of action

## Node Architecture

### Node Structure
A ROS 2 node consists of several components:

```cpp
#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"

class MinimalNode : public rclcpp::Node
{
public:
    MinimalNode() : Node("minimal_node")
    {
        // Create publisher
        publisher_ = this->create_publisher<std_msgs::msg::String>("topic", 10);
        
        // Create timer
        timer_ = this->create_wall_timer(
            500ms, std::bind(&MinimalNode::timer_callback, this));
    }

private:
    void timer_callback()
    {
        auto message = std_msgs::msg::String();
        message.data = "Hello World";
        RCLCPP_INFO(this->get_logger(), "Publishing: '%s'", message.data.c_str());
        publisher_->publish(message);
    }
    
    rclcpp::TimerBase::SharedPtr timer_;
    rclcpp::Publisher<std_msgs::msg::String>::SharedPtr publisher_;
};
```

### Node Lifecycle
ROS 2 introduces an explicit node lifecycle:

1. **Unconfigured**: Node created but not configured
2. **Inactive**: Node configured but not active
3. **Active**: Node running and processing callbacks
4. **Finalized**: Node destroyed

This lifecycle enables better resource management and system control.

## Parameter System Architecture

### Parameter Server
ROS 2 includes a parameter server architecture that allows nodes to:

- Declare parameters with default values
- Set parameters at runtime
- Get parameter values
- Monitor parameter changes

```python
# Parameter declaration and usage
class ParameterNode(Node):
    def __init__(self):
        super().__init__('parameter_node')
        
        # Declare parameters with default values
        self.declare_parameter('param1', 'default_value')
        self.declare_parameter('param2', 42)
        
        # Get parameter values
        param1_value = self.get_parameter('param1').value
        param2_value = self.get_parameter('param2').value
```

### Parameter Callbacks
Nodes can register callbacks to be notified of parameter changes:

```python
def parameter_callback(self, parameters):
    for param in parameters:
        if param.name == 'my_param':
            self.my_param_value = param.value
    return SetParametersResult(successful=True)
```

## Launch System Architecture

### Launch Files
The launch system in ROS 2 is more powerful and flexible than in ROS 1:

```python
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration

def generate_launch_description():
    # Declare launch arguments
    use_sim_time = LaunchConfiguration('use_sim_time')
    
    return LaunchDescription([
        DeclareLaunchArgument(
            'use_sim_time',
            default_value='false',
            description='Use simulation time'
        ),
        
        Node(
            package='demo_nodes_cpp',
            executable='talker',
            name='talker',
            parameters=[
                {'use_sim_time': use_sim_time}
            ]
        )
    ])
```

## Quality of Service (QoS) Architecture

### QoS Profiles
QoS profiles allow fine-tuning of communication behavior:

```cpp
// Example QoS configuration
rclcpp::QoS qos_profile(10);
qos_profile.reliability(RMW_QOS_POLICY_RELIABILITY_RELIABLE);
qos_profile.durability(RMW_QOS_POLICY_DURABILITY_TRANSIENT_LOCAL);
qos_profile.history(RMW_QOS_POLICY_HISTORY_KEEP_LAST);

auto publisher = node->create_publisher<String>("topic", qos_profile);
```

### QoS Policies
Key QoS policies include:

- **Reliability**: Best effort vs. reliable delivery
- **Durability**: Volatile vs. transient-local vs. persistent
- **History**: Keep-all vs. keep-last-n
- **Deadline**: Time constraints for message delivery
- **Liveliness**: Node availability monitoring

## Security Architecture

### DDS Security
ROS 2 security is built on the DDS Security specification:

- **Authentication**: Verify node identity
- **Access Control**: Control access to topics/services
- **Encryption**: Protect data in transit

### Security Configuration
Security is enabled through configuration files:

```yaml
# security_config.yaml
name: "node_name"
permissions: "path/to/permissions.xml"
identity: "path/to/identity.p12"
```

## Build System Architecture

### Colcon Build System
ROS 2 uses colcon as the build system:

- **colcon build**: Build packages
- **colcon test**: Run tests
- **colcon install**: Install packages
- **ament_cmake**: CMake-based build system
- **ament_python**: Python package build system

### Package Structure
ROS 2 packages follow a standardized structure:

```
package_name/
├── CMakeLists.txt
├── package.xml
├── src/
├── include/
├── test/
├── launch/
├── config/
└── scripts/
```

## Memory Management Architecture

### Memory Strategies
ROS 2 provides memory management strategies:

- **Default**: Standard memory allocation
- **Static**: Pre-allocated memory pools
- **Custom**: User-defined memory allocators

### Message Allocation
Efficient message allocation strategies:

```cpp
// Using memory strategies
auto publisher = node->create_publisher<String>(
    "topic", 
    10, 
    rclcpp::QoS(10).reliable(),
    rclcpp::PublisherOptions().allocator(custom_allocator)
);
```

## Threading Model

### Executor Architecture
ROS 2 uses executors to manage node callbacks:

- **SingleThreadedExecutor**: All callbacks in one thread
- **MultiThreadedExecutor**: Multiple threads for callbacks
- **StaticSingleThreadedExecutor**: Optimized single-threaded executor

```cpp
// Example executor usage
rclcpp::executors::MultiThreadedExecutor executor;
executor.add_node(node);
executor.spin();
```

## Time Architecture

### Clock and Time Sources
ROS 2 provides flexible time handling:

- **System Time**: Real-world time
- **Steady Time**: Monotonic time
- **ROS Time**: Simulation time support

```cpp
// Time usage example
auto now = node->get_clock()->now();
auto duration = rclcpp::Duration(1, 0); // 1 second
auto future_time = now + duration;
```

## Plugin Architecture

### Plugin System
ROS 2 supports plugin architecture for extensibility:

- **Class Loaders**: Dynamic loading of plugins
- **Plugin Infrastructure**: Registration and discovery
- **Package Plugins**: Cross-package plugin usage

```cpp
// Plugin example
#include "class_loader/class_loader.hpp"
#include "my_package/base_class.hpp"

// Load plugin
ClassLoader<BaseClass> loader("my_package", "BaseClass");
std::shared_ptr<BaseClass> instance = loader.createSharedInstance("my_package::DerivedClass");
```

## Network Architecture

### Discovery and Communication
ROS 2 handles network communication through DDS:

- **Automatic Discovery**: Nodes find each other automatically
- **Peer-to-Peer**: Direct communication between nodes
- **Multi-Host**: Support for distributed systems
- **Network Configuration**: Custom network settings

## Performance Considerations

### Optimization Strategies
Key performance considerations in ROS 2:

- **Message Size**: Minimize message overhead
- **QoS Settings**: Optimize for specific use cases
- **Threading**: Use appropriate executor for workload
- **Memory Management**: Efficient allocation strategies
- **Serialization**: Optimize message serialization

### Profiling Tools
ROS 2 provides tools for performance analysis:

- **ros2 doctor**: System diagnostics
- **tracetools**: Performance tracing
- **rosbag**: Performance data recording
- **RViz**: Visualization of system performance

## Migration Considerations

### From ROS 1 to ROS 2
Key architectural differences:

- **Middleware**: DDS vs. custom transport
- **Build System**: colcon vs. catkin
- **Node Lifecycle**: Explicit lifecycle management
- **Parameters**: Enhanced parameter system
- **Security**: Built-in security features

## Best Practices for Architecture

### Design Principles
- **Modularity**: Keep nodes focused on single responsibilities
- **Scalability**: Design for distributed systems
- **Security**: Plan security from the beginning
- **Performance**: Consider QoS and threading models
- **Maintainability**: Follow ROS 2 conventions and best practices

### Architecture Patterns
- **Component Architecture**: Use composable nodes for efficiency
- **Layered Architecture**: Separate concerns appropriately
- **Event-Driven**: Use publish-subscribe for loose coupling
- **Service-Oriented**: Use services for synchronous operations

## Summary

The ROS 2 architecture provides a robust foundation for developing complex robotic systems with enhanced capabilities for real-time operation, security, and scalability. Understanding these architectural concepts is essential for effective ROS 2 development, enabling developers to create efficient, maintainable, and scalable robotic applications.

<div class="content-section" style={{padding: '1.5rem', textAlign: 'center', margin: '2rem 0'}}>

### Continue Learning

Explore more about ROS 2 nodes and topics.

<div class="row" style={{marginTop: '1rem', gap: '1rem', justifyContent: 'center'}}>
  <Link to="/module1/ros2-concepts" className="button button--secondary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: 'transparent', border: '2px solid #00d4ff', color: '#00d4ff', fontWeight: '600', transition: 'all 0.3s ease', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
    ← Previous: ROS 2 Concepts
  </Link>
  <Link to="/module1/ros2-nodes" className="button button--primary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: '#007bff', border: 'none', color: 'white', fontWeight: '600', transition: 'all 0.3s ease', boxShadow: '0 4px 6px rgba(0,119,255,0.3)', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
    Next: ROS 2 Nodes →
  </Link>
</div>

</div>