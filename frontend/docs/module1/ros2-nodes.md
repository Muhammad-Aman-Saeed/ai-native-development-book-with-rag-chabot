---
sidebar_position: 4
title: ROS 2 Nodes
---

import Link from '@docusaurus/Link';

# ROS 2 Nodes

<div class="hero hero--primary" style={{background: 'linear-gradient(135deg, #16213e 0%, #0f0f1a 100%)', padding: '3rem 0', margin: '1rem 0', borderRadius: '12px', boxShadow: '0 4px 6px rgba(0,0,0,0.1)'}}>

<div class="container" style={{textAlign: 'center', maxWidth: '1200px', margin: '0 auto', padding: '0 2rem'}}>

<h1 class="hero__title" style={{fontSize: '2.2rem', color: '#00d4ff', marginBottom: '1rem', fontWeight: '600', textShadow: '0 2px 4px rgba(0,0,0,0.3)'}}>
  ROS 2 Nodes
</h1>

<p class="hero__subtitle" style={{fontSize: '1.4rem', color: '#e6e6e6', maxWidth: '800px', margin: '0 auto 1.5rem', lineHeight: '1.6'}}>
  Understanding nodes in Robot Operating System 2
</p>

</div>

</div>

## Introduction to ROS 2 Nodes

A node in ROS 2 is a fundamental component that performs computation. Nodes are organized into packages to form the functionality of a ROS 2 system. Each node is a process that performs a specific task and communicates with other nodes through topics, services, actions, and parameters. Understanding how to create, structure, and manage nodes is essential for developing effective robotic applications.

## Node Fundamentals

### What is a Node?
A node is a process that performs computation in a ROS 2 system. Key characteristics of nodes include:

- **Process-based**: Each node runs as a separate process
- **Communication**: Nodes communicate through ROS 2 communication primitives
- **Specialized**: Each node typically performs a specific function
- **Configurable**: Nodes can be configured through parameters
- **Managed**: Nodes can be started, stopped, and monitored

### Node Lifecycle
ROS 2 introduces an explicit node lifecycle with several states:

1. **Unconfigured**: Node created but not configured
2. **Inactive**: Node configured but not active
3. **Active**: Node running and processing callbacks
4. **Finalized**: Node destroyed

This lifecycle enables better resource management and system control.

## Creating Nodes

### C++ Node Implementation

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
        
        // Create subscription
        subscription_ = this->create_subscription<std_msgs::msg::String>(
            "topic", 10,
            std::bind(&MinimalNode::topic_callback, this, std::placeholders::_1));
        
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
    
    void topic_callback(const std_msgs::msg::String & msg) const
    {
        RCLCPP_INFO(this->get_logger(), "I heard: '%s'", msg.data.c_str());
    }
    
    rclcpp::TimerBase::SharedPtr timer_;
    rclcpp::Publisher<std_msgs::msg::String>::SharedPtr publisher_;
    rclcpp::Subscription<std_msgs::msg::String>::SharedPtr subscription_;
};

int main(int argc, char * argv[])
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<MinimalNode>());
    rclcpp::shutdown();
    return 0;
}
```

### Python Node Implementation

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalNode(Node):
    def __init__(self):
        super().__init__('minimal_node')
        
        # Create publisher
        self.publisher_ = self.create_publisher(String, 'topic', 10)
        
        # Create subscription
        self.subscription = self.create_subscription(
            String,
            'topic',
            self.topic_callback,
            10)
        
        # Create timer
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = 'Hello World: %d' % self.i
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)
        self.i += 1

    def topic_callback(self, msg):
        self.get_logger().info('I heard: "%s"' % msg.data)

def main(args=None):
    rclpy.init(args=args)
    minimal_node = MinimalNode()
    rclpy.spin(minimal_node)
    minimal_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Node Components

### Publishers
Publishers send messages to topics:

```cpp
// C++ publisher creation
auto publisher = this->create_publisher<std_msgs::msg::String>("topic_name", 10);

// Publishing a message
auto message = std_msgs::msg::String();
message.data = "Hello";
publisher->publish(message);
```

```python
# Python publisher creation
self.publisher = self.create_publisher(String, 'topic_name', 10)

# Publishing a message
msg = String()
msg.data = "Hello"
self.publisher.publish(msg)
```

### Subscriptions
Subscriptions receive messages from topics:

```cpp
// C++ subscription creation
auto subscription = this->create_subscription<std_msgs::msg::String>(
    "topic_name", 10,
    [this](const std_msgs::msg::String::SharedPtr msg) {
        RCLCPP_INFO(this->get_logger(), "Received: %s", msg->data.c_str());
    });
```

```python
# Python subscription creation
self.subscription = self.create_subscription(
    String,
    'topic_name',
    self.listener_callback,
    10)

def listener_callback(self, msg):
    self.get_logger().info('Received: %s' % msg.data)
```

### Services
Services provide request-response communication:

```cpp
// C++ service server
auto service = this->create_service<example_interfaces::srv::AddTwoInts>(
    "add_two_ints",
    [this](
        const example_interfaces::srv::AddTwoInts::Request::SharedPtr request,
        example_interfaces::srv::AddTwoInts::Response::SharedPtr response) {
        response->sum = request->a + request->b;
        RCLCPP_INFO(this->get_logger(), "Incoming request\na: %ld b: %ld", request->a, request->b);
    });
```

```python
# Python service server
self.srv = self.create_service(AddTwoInts, 'add_two_ints', self.add_two_ints_callback)

def add_two_ints_callback(self, request, response):
    response.sum = request.a + request.b
    self.get_logger().info('Incoming request\na: %d b: %d' % (request.a, request.b))
    return response
```

### Actions
Actions provide goal-feedback-result communication:

```cpp
// C++ action server
#include "rclcpp_action/rclcpp_action.hpp"
#include "example_interfaces/action/fibonacci.hpp"

class FibonacciActionServer : public rclcpp::Node
{
public:
    using Fibonacci = example_interfaces::action::Fibonacci;
    using GoalHandleFibonacci = rclcpp_action::ServerGoalHandle<Fibonacci>;

    FibonacciActionServer() : Node("fibonacci_action_server")
    {
        using namespace std::placeholders;

        this->action_server_ = rclcpp_action::create_server<Fibonacci>(
            this->get_node_base_interface(),
            this->get_node_clock_interface(),
            this->get_node_logging_interface(),
            this->get_node_waitables_interface(),
            "fibonacci",
            std::bind(&FibonacciActionServer::handle_goal, this, _1, _2),
            std::bind(&FibonacciActionServer::handle_cancel, this, _1),
            std::bind(&FibonacciActionServer::handle_accepted, this, _1));
    }

private:
    rclcpp_action::Server<Fibonacci>::SharedPtr action_server_;

    rclcpp_action::GoalResponse handle_goal(
        const rclcpp_action::GoalUUID & uuid,
        std::shared_ptr<const Fibonacci::Goal> goal)
    {
        RCLCPP_INFO(this->get_logger(), "Received goal request with order %d", goal->order);
        return rclcpp_action::GoalResponse::ACCEPT_AND_EXECUTE;
    }

    rclcpp_action::CancelResponse handle_cancel(
        const std::shared_ptr<GoalHandleFibonacci> goal_handle)
    {
        RCLCPP_INFO(this->get_logger(), "Received request to cancel goal");
        return rclcpp_action::CancelResponse::ACCEPT;
    }

    void handle_accepted(const std::shared_ptr<GoalHandleFibonacci> goal_handle)
    {
        using namespace std::placeholders;
        // This needs to return quickly to avoid blocking the executor, so spin up a new thread
        std::thread{std::bind(&FibonacciActionServer::execute, this, _1), goal_handle}.detach();
    }

    void execute(const std::shared_ptr<GoalHandleFibonacci> goal_handle)
    {
        RCLCPP_INFO(this->get_logger(), "Executing goal");
        // ... (implementation details)
    }
};
```

## Node Parameters

### Parameter Declaration and Usage

```cpp
// C++ parameter declaration
class ParameterNode : public rclcpp::Node
{
public:
    ParameterNode() : Node("parameter_node")
    {
        // Declare parameters with default values
        this->declare_parameter("param1", "default_value");
        this->declare_parameter("param2", 42);
        
        // Get parameter values
        std::string param1_value = this->get_parameter("param1").as_string();
        int param2_value = this->get_parameter("param2").as_int();
    }
};
```

```python
# Python parameter declaration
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

```cpp
// C++ parameter callback
class ParameterNode : public rclcpp::Node
{
public:
    ParameterNode() : Node("parameter_node")
    {
        this->declare_parameter("my_param", "default_value");
        
        // Register parameter callback
        this->set_on_parameters_set_callback(
            [this](const std::vector<rclcpp::Parameter> & parameters) {
                auto result = rcl_interfaces::msg::SetParametersResult();
                for (const auto & parameter : parameters) {
                    if (parameter.get_name() == "my_param") {
                        if (parameter.get_type() == rclcpp::ParameterType::PARAMETER_STRING) {
                            RCLCPP_INFO(this->get_logger(), "Parameter 'my_param' changed to: %s",
                                      parameter.as_string().c_str());
                            result.successful = true;
                        } else {
                            result.successful = false;
                            result.reason = "Parameter 'my_param' must be a string";
                        }
                        break;
                    }
                }
                return result;
            });
    }
};
```

## Timers and Callbacks

### Timer Implementation

```cpp
// C++ timer
class TimerNode : public rclcpp::Node
{
public:
    TimerNode() : Node("timer_node")
    {
        // Create timer with callback
        timer_ = this->create_wall_timer(
            500ms,  // 500 milliseconds
            std::bind(&TimerNode::timer_callback, this));
    }

private:
    void timer_callback()
    {
        RCLCPP_INFO(this->get_logger(), "Timer callback executed");
    }
    
    rclcpp::TimerBase::SharedPtr timer_;
};
```

```python
# Python timer
class TimerNode(Node):
    def __init__(self):
        super().__init__('timer_node')
        
        # Create timer with callback
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)

    def timer_callback(self):
        self.get_logger().info('Timer callback executed')
```

## Node Composition

### Composable Nodes
Composable nodes allow multiple nodes to run in the same process:

```cpp
// Composable node example
#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"

class ComposableNode : public rclcpp::Node
{
public:
    explicit ComposableNode(const rclcpp::NodeOptions & options)
    : Node("composable_node", options)
    {
        publisher_ = this->create_publisher<std_msgs::msg::String>("topic", 10);
        subscription_ = this->create_subscription<std_msgs::msg::String>(
            "topic", 10,
            [this](const std_msgs::msg::String::SharedPtr msg) {
                RCLCPP_INFO(this->get_logger(), "Received: %s", msg->data.c_str());
            });
    }

private:
    rclcpp::Publisher<std_msgs::msg::String>::SharedPtr publisher_;
    rclcpp::Subscription<std_msgs::msg::String>::SharedPtr subscription_;
};

#include "rclcpp_components/register_node_macro.hpp"
RCLCPP_COMPONENTS_REGISTER_NODE(ComposableNode)
```

## Node Management

### Node Names and Namespaces
Nodes can be organized using namespaces:

```cpp
// Node with namespace
auto node = std::make_shared<rclcpp::Node>("node_name", 
                                          rclcpp::NodeOptions().arguments({"--ros-args", "-r", "__ns:=/my_namespace"}));
```

```python
# Python node with namespace
node = Node('node_name', namespace='my_namespace')
```

### Node Logging
ROS 2 provides comprehensive logging capabilities:

```cpp
// C++ logging
RCLCPP_INFO(this->get_logger(), "Information message");
RCLCPP_WARN(this->get_logger(), "Warning message");
RCLCPP_ERROR(this->get_logger(), "Error message");
RCLCPP_DEBUG(this->get_logger(), "Debug message");
```

```python
# Python logging
self.get_logger().info('Information message')
self.get_logger().warn('Warning message')
self.get_logger().error('Error message')
self.get_logger().debug('Debug message')
```

## Advanced Node Features

### Lifecycle Nodes
Lifecycle nodes provide explicit state management:

```cpp
#include "rclcpp_lifecycle/lifecycle_node.hpp"
#include "rclcpp_lifecycle/lifecycle_publisher.hpp"

class LifecycleNode : public rclcpp_lifecycle::LifecycleNode
{
public:
    LifecycleNode() : rclcpp_lifecycle::LifecycleNode("lifecycle_node") {}

private:
    // Callbacks for lifecycle transitions
    rclcpp_lifecycle::node_interfaces::LifecycleNodeInterface::CallbackReturn
    on_configure(const rclcpp_lifecycle::State &)
    {
        RCLCPP_INFO(get_logger(), "Configuring");
        return rclcpp_lifecycle::node_interfaces::LifecycleNodeInterface::CallbackReturn::SUCCESS;
    }

    rclcpp_lifecycle::node_interfaces::LifecycleNodeInterface::CallbackReturn
    on_activate(const rclcpp_lifecycle::State &)
    {
        RCLCPP_INFO(get_logger(), "Activating");
        return rclcpp_lifecycle::node_interfaces::LifecycleNodeInterface::CallbackReturn::SUCCESS;
    }

    rclcpp_lifecycle::node_interfaces::LifecycleNodeInterface::CallbackReturn
    on_deactivate(const rclcpp_lifecycle::State &)
    {
        RCLCPP_INFO(get_logger(), "Deactivating");
        return rclcpp_lifecycle::node_interfaces::LifecycleNodeInterface::CallbackReturn::SUCCESS;
    }

    rclcpp_lifecycle::node_interfaces::LifecycleNodeInterface::CallbackReturn
    on_cleanup(const rclcpp_lifecycle::State &)
    {
        RCLCPP_INFO(get_logger(), "Cleaning up");
        return rclcpp_lifecycle::node_interfaces::LifecycleNodeInterface::CallbackReturn::SUCCESS;
    }
};
```

### Node Synchronization
Synchronizing multiple subscriptions:

```cpp
#include "message_filters/subscriber.h"
#include "message_filters/time_synchronizer.h"

class SyncNode : public rclcpp::Node
{
public:
    SyncNode() : Node("sync_node")
    {
        sub1_.subscribe(this, "topic1");
        sub2_.subscribe(this, "topic2");
        
        sync_ = std::make_shared<message_filters::TimeSynchronizer<sensor_msgs::msg::Image, sensor_msgs::msg::CameraInfo>>(
            sub1_, sub2_, 10);
        sync_->registerCallback(&SyncNode::callback, this);
    }

private:
    void callback(const sensor_msgs::msg::Image::SharedPtr image,
                  const sensor_msgs::msg::CameraInfo::SharedPtr info)
    {
        RCLCPP_INFO(this->get_logger(), "Synchronized messages received");
    }
    
    message_filters::Subscriber<sensor_msgs::msg::Image> sub1_;
    message_filters::Subscriber<sensor_msgs::msg::CameraInfo> sub2_;
    std::shared_ptr<message_filters::TimeSynchronizer<sensor_msgs::msg::Image, sensor_msgs::msg::CameraInfo>> sync_;
};
```

## Node Best Practices

### Design Principles
1. **Single Responsibility**: Each node should have a single, well-defined purpose
2. **Modularity**: Design nodes to be reusable and independent
3. **Error Handling**: Implement proper error handling and recovery mechanisms
4. **Resource Management**: Properly manage memory and other resources
5. **Testing**: Write unit tests for node functionality

### Performance Considerations
1. **Threading**: Use appropriate executors for your workload
2. **Memory**: Consider memory allocation strategies
3. **QoS**: Configure Quality of Service settings appropriately
4. **Serialization**: Optimize message serialization when possible

### Security Considerations
1. **Authentication**: Verify node identity
2. **Authorization**: Control access to node resources
3. **Encryption**: Protect sensitive data
4. **Validation**: Validate all inputs and parameters

## Node Testing

### Unit Testing
Testing individual node components:

```cpp
// Example test for a simple node
#include "gtest/gtest.h"
#include "rclcpp/rclcpp.hpp"
#include "my_package/my_node.hpp"

class TestMyNode : public ::testing::Test
{
protected:
    void SetUp() override
    {
        rclcpp::init(0, nullptr);
    }

    void TearDown() override
    {
        rclcpp::shutdown();
    }
};

TEST_F(TestMyNode, TestNodeInitialization)
{
    auto node = std::make_shared<MyNode>();
    ASSERT_NE(nullptr, node);
    // Additional tests...
}
```

## Node Launch and Management

### Launch Files
Nodes are typically launched using launch files:

```python
# launch/my_launch_file.py
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='my_package',
            executable='my_node',
            name='my_node',
            parameters=[
                {'param1': 'value1'},
                {'param2': 42}
            ],
            remappings=[
                ('original_topic', 'new_topic')
            ]
        )
    ])
```

## Summary

ROS 2 nodes are the fundamental building blocks of robotic applications, providing computation and communication capabilities. Understanding node creation, management, and best practices is essential for developing robust and maintainable robotic systems. The architecture of nodes in ROS 2 provides enhanced capabilities for real-time operation, security, and scalability compared to ROS 1.

<div class="content-section" style={{padding: '1.5rem', textAlign: 'center', margin: '2rem 0'}}>

### Continue Learning

Explore more about ROS 2 topics and messaging.

<div class="row" style={{marginTop: '1rem', gap: '1rem', justifyContent: 'center'}}>
  <Link to="/module1/ros2-architecture" className="button button--secondary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: 'transparent', border: '2px solid #00d4ff', color: '#00d4ff', fontWeight: '600', transition: 'all 0.3s ease', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
    ← Previous: ROS 2 Architecture
  </Link>
  <Link to="/module1/ros2-topics" className="button button--primary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: '#007bff', border: 'none', color: 'white', fontWeight: '600', transition: 'all 0.3s ease', boxShadow: '0 4px 6px rgba(0,119,255,0.3)', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
    Next: ROS 2 Topics →
  </Link>
</div>

</div>