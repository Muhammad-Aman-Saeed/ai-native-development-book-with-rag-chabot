---
sidebar_position: 5
title: ROS 2 Topics
---

import Link from '@docusaurus/Link';

# ROS 2 Topics

<div class="hero hero--primary" style={{background: 'linear-gradient(135deg, #16213e 0%, #0f0f1a 100%)', padding: '3rem 0', margin: '1rem 0', borderRadius: '12px', boxShadow: '0 4px 6px rgba(0,0,0,0.1)'}}>

<div class="container" style={{textAlign: 'center', maxWidth: '1200px', margin: '0 auto', padding: '0 2rem'}}>

<h1 class="hero__title" style={{fontSize: '2.2rem', color: '#00d4ff', marginBottom: '1rem', fontWeight: '600', textShadow: '0 2px 4px rgba(0,0,0,0.3)'}}>
  ROS 2 Topics
</h1>

<p class="hero__subtitle" style={{fontSize: '1.4rem', color: '#e6e6e6', maxWidth: '800px', margin: '0 auto 1.5rem', lineHeight: '1.6'}}>
  Understanding topics in Robot Operating System 2
</p>

</div>

</div>

## Introduction to ROS 2 Topics

Topics in ROS 2 are named buses over which nodes exchange messages. They implement a publish-subscribe communication pattern where publishers send messages to a topic and subscribers receive messages from a topic. This asynchronous communication model is fundamental to ROS 2 and enables loose coupling between nodes.

## Topic Fundamentals

### Publish-Subscribe Pattern
The publish-subscribe pattern is the primary communication mechanism in ROS 2:

- **Publishers**: Send messages to topics
- **Subscribers**: Receive messages from topics
- **Asynchronous**: Communication is non-blocking
- **Decoupled**: Publishers and subscribers don't need to know about each other
- **Scalable**: Multiple publishers and subscribers can exist for the same topic

### Topic Characteristics
- **Named**: Each topic has a unique name within the system
- **Typed**: Each topic has a specific message type
- **Anonymous**: Publishers and subscribers are anonymous to each other
- **Broadcast**: Messages are broadcast to all subscribers

## Topic Architecture

### Message Types
All messages on a topic must be of the same type. Common message types include:

- **std_msgs**: Basic data types (String, Int32, Float64, etc.)
- **geometry_msgs**: Geometric primitives (Point, Pose, Twist, etc.)
- **sensor_msgs**: Sensor data (Image, LaserScan, JointState, etc.)
- **nav_msgs**: Navigation messages (Odometry, Path, OccupancyGrid, etc.)

### Topic Discovery
ROS 2 uses DDS for automatic topic discovery:
- Nodes automatically discover topics at runtime
- No central registry required
- Dynamic connection establishment

## Creating Publishers

### C++ Publisher Implementation

```cpp
#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"

class MinimalPublisher : public rclcpp::Node
{
public:
    MinimalPublisher() : Node("minimal_publisher")
    {
        // Create publisher with topic name and queue size
        publisher_ = this->create_publisher<std_msgs::msg::String>("topic", 10);
        
        // Create timer to publish messages periodically
        timer_ = this->create_wall_timer(
            500ms, std::bind(&MinimalPublisher::timer_callback, this));
    }

private:
    void timer_callback()
    {
        auto message = std_msgs::msg::String();
        message.data = "Hello World: " + std::to_string(count_++);
        RCLCPP_INFO(this->get_logger(), "Publishing: '%s'", message.data.c_str());
        publisher_->publish(message);
    }
    
    rclcpp::TimerBase::SharedPtr timer_;
    rclcpp::Publisher<std_msgs::msg::String>::SharedPtr publisher_;
    size_t count_ = 0;
};
```

### Python Publisher Implementation

```python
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

## Creating Subscribers

### C++ Subscriber Implementation

```cpp
#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"

class MinimalSubscriber : public rclcpp::Node
{
public:
    MinimalSubscriber() : Node("minimal_subscriber")
    {
        // Create subscription with topic name and queue size
        subscription_ = this->create_subscription<std_msgs::msg::String>(
            "topic", 10,
            std::bind(&MinimalSubscriber::topic_callback, this, std::placeholders::_1));
    }

private:
    void topic_callback(const std_msgs::msg::String::SharedPtr msg) const
    {
        RCLCPP_INFO(this->get_logger(), "I heard: '%s'", msg->data.c_str());
    }
    
    rclcpp::Subscription<std_msgs::msg::String>::SharedPtr subscription_;
};
```

### Python Subscriber Implementation

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalSubscriber(Node):
    def __init__(self):
        super().__init__('minimal_subscriber')
        self.subscription = self.create_subscription(
            String,
            'topic',
            self.topic_callback,
            10)
        self.subscription  # prevent unused variable warning

    def topic_callback(self, msg):
        self.get_logger().info('I heard: "%s"' % msg.data)
```

## Quality of Service (QoS) Settings

### QoS Profiles
QoS settings allow fine-tuning of communication behavior:

```cpp
#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"

class QoSPublisher : public rclcpp::Node
{
public:
    QoSPublisher() : Node("qos_publisher")
    {
        // Create QoS profile with specific settings
        rclcpp::QoS qos_profile(10);  // history depth of 10
        qos_profile.reliability(RMW_QOS_POLICY_RELIABILITY_RELIABLE);
        qos_profile.durability(RMW_QOS_POLICY_DURABILITY_VOLATILE);
        qos_profile.deadline(rclcpp::Duration(1, 0));  // 1 second deadline
        
        publisher_ = this->create_publisher<std_msgs::msg::String>("qos_topic", qos_profile);
    }

private:
    rclcpp::Publisher<std_msgs::msg::String>::SharedPtr publisher_;
};
```

### Common QoS Policies

#### Reliability Policy
- **Reliable**: All messages are delivered (with retries)
- **Best Effort**: Messages may be lost, no retries

```cpp
// Reliable communication
rclcpp::QoS reliable_qos(10);
reliable_qos.reliability(RMW_QOS_POLICY_RELIABILITY_RELIABLE);

// Best effort communication
rclcpp::QoS best_effort_qos(10);
best_effort_qos.reliability(RMW_QOS_POLICY_RELIABILITY_BEST_EFFORT);
```

#### Durability Policy
- **Volatile**: Only new messages are received
- **Transient Local**: All messages including past ones are received

```cpp
// Volatile durability
rclcpp::QoS volatile_qos(10);
volatile_qos.durability(RMW_QOS_POLICY_DURABILITY_VOLATILE);

// Transient local durability
rclcpp::QoS transient_qos(10);
transient_qos.durability(RMW_QOS_POLICY_DURABILITY_TRANSIENT_LOCAL);
```

#### History Policy
- **Keep Last**: Keep the last N messages
- **Keep All**: Keep all messages (limited by resource limits)

```cpp
// Keep last 10 messages
rclcpp::QoS keep_last_qos(10);

// Keep all messages (up to resource limits)
rclcpp::QoS keep_all_qos = rclcpp::QoS(rclcpp::KeepAll());
```

### Built-in QoS Profiles

```cpp
// Sensor data profile (best effort, volatile, keep last 5)
auto sensor_qos = rclcpp::SensorDataQoS();

// Services default profile (reliable, volatile, keep last 10)
auto services_default_qos = rclcpp::ServicesQoS();

// Parameters profile (reliable, transient local, keep last 1000)
auto parameters_qos = rclcpp::ParametersQoS();

// System default profile
auto system_default_qos = rclcpp::SystemDefaultsQoS();
```

## Advanced Topic Features

### Latching
Latching ensures that the last published message is sent to new subscribers:

```cpp
// In C++, latching is achieved with transient local durability
rclcpp::QoS latched_qos(10);
latched_qos.durability(RMW_QOS_POLICY_DURABILITY_TRANSIENT_LOCAL);
auto latched_publisher = node->create_publisher<std_msgs::msg::String>("latched_topic", latched_qos);
```

### Topic Remapping
Topics can be remapped at launch time:

```python
# In launch file
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='demo_nodes_cpp',
            executable='talker',
            name='talker',
            remappings=[
                ('chatter', 'custom_chatter')
            ]
        )
    ])
```

### Topic Statistics
ROS 2 provides topic statistics for monitoring:

```cpp
// Enable topic statistics
auto publisher = node->create_publisher<std_msgs::msg::String>(
    "topic", 
    rclcpp::QoS(10).enable_topic_statistics(),
    rclcpp::PublisherOptions().topic_stats_options(
        rclcpp::TopicStatisticsOptions()
            .publish_topic("topic_statistics")
            .stats_publisher_period(std::chrono::milliseconds(1000))
    )
);
```

## Custom Message Types

### Creating Custom Messages
Custom messages are defined in `.msg` files:

```
# In msg/CustomMessage.msg
string name
int32 id
float64[] values
geometry_msgs/Point position
```

### Using Custom Messages

```cpp
// C++ usage
#include "my_package/msg/custom_message.hpp"

auto publisher = node->create_publisher<my_package::msg::CustomMessage>("custom_topic", 10);

auto msg = my_package::msg::CustomMessage();
msg.name = "example";
msg.id = 42;
msg.values = {1.0, 2.0, 3.0};
msg.position.x = 1.0;
msg.position.y = 2.0;
msg.position.z = 3.0;

publisher->publish(msg);
```

```python
# Python usage
from my_package.msg import CustomMessage

publisher = self.create_publisher(CustomMessage, 'custom_topic', 10)

msg = CustomMessage()
msg.name = "example"
msg.id = 42
msg.values = [1.0, 2.0, 3.0]
msg.position.x = 1.0
msg.position.y = 2.0
msg.position.z = 3.0

publisher.publish(msg)
```

## Topic Tools and Commands

### Command Line Tools
ROS 2 provides command-line tools for topic inspection:

```bash
# List all topics
ros2 topic list

# Show topic information
ros2 topic info /topic_name

# Echo topic messages
ros2 topic echo /topic_name

# Publish to a topic
ros2 topic pub /topic_name std_msgs/String "data: 'Hello'"

# Show topic type
ros2 topic type /topic_name

# Find topics by type
ros2 topic find std_msgs/msg/String
```

### Programmatic Topic Inspection

```cpp
// Get list of topics
auto topic_names_and_types = node->get_topic_names_and_types();
for (const auto & topic : topic_names_and_types) {
    RCLCPP_INFO(node->get_logger(), "Topic: %s, Type: %s", 
                topic.first.c_str(), 
                topic.second[0].c_str());
}
```

## Topic Performance Considerations

### Message Size Optimization
Large messages can impact performance:

```cpp
// Instead of sending large arrays in each message
struct LargeMessage {
    std::array<double, 10000> data;  // Inefficient
};

// Consider sending smaller messages or using compression
struct OptimizedMessage {
    std::array<double, 100> data;    // More efficient
    int32_t chunk_index;
    int32_t total_chunks;
};
```

### Publisher Queue Size
Choose appropriate queue sizes:

```cpp
// Small queue for real-time systems
auto real_time_pub = node->create_publisher<std_msgs::msg::String>("topic", 1);

// Large queue for bursty data
auto bursty_pub = node->create_publisher<std_msgs::msg::String>("topic", 1000);
```

### Throttling Messages
Control message rate to avoid overwhelming subscribers:

```cpp
class ThrottledPublisher : public rclcpp::Node
{
public:
    ThrottledPublisher() : Node("throttled_publisher")
    {
        publisher_ = this->create_publisher<std_msgs::msg::String>("topic", 10);
        
        // Timer for throttled publishing
        timer_ = this->create_wall_timer(
            100ms, std::bind(&ThrottledPublisher::timer_callback, this)); // 10 Hz
    }

private:
    void timer_callback()
    {
        // Only publish at throttled rate
        auto message = std_msgs::msg::String();
        message.data = "Throttled message";
        publisher_->publish(message);
    }
    
    rclcpp::TimerBase::SharedPtr timer_;
    rclcpp::Publisher<std_msgs::msg::String>::SharedPtr publisher_;
};
```

## Topic Security

### Secure Communication
Topics can be secured using DDS security features:

```cpp
// In security configuration
// Topics can be configured with access control and encryption
// This requires security configuration files and proper setup
```

## Topic Best Practices

### Naming Conventions
- Use descriptive names
- Use forward slashes for namespaces: `/robot1/sensors/laser_scan`
- Use lowercase with underscores: `joint_states`
- Be consistent across your system

### Error Handling
```cpp
// Check if publisher has subscribers before publishing
if (publisher_->get_subscription_count() > 0) {
    publisher_->publish(message);
} else {
    RCLCPP_WARN(this->get_logger(), "No subscribers for topic");
}
```

### Resource Management
- Properly clean up publishers and subscribers
- Monitor topic statistics for performance
- Use appropriate QoS settings for your use case

## Topic Synchronization

### Time Synchronization
For synchronized processing of multiple topics:

```cpp
#include "message_filters/subscriber.h"
#include "message_filters/time_synchronizer.h"
#include "sensor_msgs/msg/image.hpp"
#include "sensor_msgs/msg/camera_info.hpp"

class SyncNode : public rclcpp::Node
{
public:
    SyncNode() : Node("sync_node")
    {
        // Subscribe to multiple topics with synchronization
        image_sub_.subscribe(this, "image");
        info_sub_.subscribe(this, "camera_info");
        
        sync_ = std::make_shared<message_filters::TimeSynchronizer<sensor_msgs::msg::Image, sensor_msgs::msg::CameraInfo>>(
            image_sub_, info_sub_, 10);
        sync_->registerCallback(&SyncNode::callback, this);
    }

private:
    void callback(const sensor_msgs::msg::Image::SharedPtr image,
                  const sensor_msgs::msg::CameraInfo::SharedPtr info)
    {
        RCLCPP_INFO(this->get_logger(), "Synchronized images received");
        // Process synchronized data
    }
    
    message_filters::Subscriber<sensor_msgs::msg::Image> image_sub_;
    message_filters::Subscriber<sensor_msgs::msg::CameraInfo> info_sub_;
    std::shared_ptr<message_filters::TimeSynchronizer<sensor_msgs::msg::Image, sensor_msgs::msg::CameraInfo>> sync_;
};
```

## Summary

Topics in ROS 2 provide the fundamental publish-subscribe communication mechanism that enables loose coupling between nodes. Understanding QoS settings, message types, and performance considerations is essential for creating efficient and reliable robotic systems. The flexibility of the topic system, combined with powerful command-line tools, makes it a cornerstone of ROS 2 development.

<div class="content-section" style={{padding: '1.5rem', textAlign: 'center', margin: '2rem 0'}}>

### Continue Learning

Explore more about ROS 2 services and actions.

<div class="row" style={{marginTop: '1rem', gap: '1rem', justifyContent: 'center'}}>
  <Link to="/module1/ros2-nodes" className="button button--secondary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: 'transparent', border: '2px solid #00d4ff', color: '#00d4ff', fontWeight: '600', transition: 'all 0.3s ease', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
    ← Previous: ROS 2 Nodes
  </Link>
  <Link to="/module1/ros2-services" className="button button--primary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: '#007bff', border: 'none', color: 'white', fontWeight: '600', transition: 'all 0.3s ease', boxShadow: '0 4px 6px rgba(0,119,255,0.3)', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
    Next: ROS 2 Services →
  </Link>
</div>

</div>