---
sidebar_position: 8
title: ROS 2 Exercises
---

import Link from '@docusaurus/Link';

# ROS 2 Exercises

<div class="hero hero--primary" style={{background: 'linear-gradient(135deg, #16213e 0%, #0f0f1a 100%)', padding: '3rem 0', margin: '1rem 0', borderRadius: '12px', boxShadow: '0 4px 6px rgba(0,0,0,0.1)'}}>

<div class="container" style={{textAlign: 'center', maxWidth: '1200px', margin: '0 auto', padding: '0 2rem'}}>

<h1 class="hero__title" style={{fontSize: '2.2rem', color: '#00d4ff', marginBottom: '1rem', fontWeight: '600', textShadow: '0 2px 4px rgba(0,0,0,0.3)'}}>
  ROS 2 Exercises
</h1>

<p class="hero__subtitle" style={{fontSize: '1.4rem', color: '#e6e6e6', maxWidth: '800px', margin: '0 auto 1.5rem', lineHeight: '1.6'}}>
  Practical exercises to master ROS 2 concepts
</p>

</div>

</div>

## Exercise 1: Basic Publisher and Subscriber

### Objective
Create a simple publisher-subscriber pair that demonstrates the basic publish-subscribe communication pattern in ROS 2.

### Requirements
1. Create a publisher node that publishes "Hello World" messages
2. Create a subscriber node that receives and logs the messages
3. Use proper node structure and lifecycle management
4. Implement error handling and logging

### Steps
1. Create a new ROS 2 package called `basic_comms`
2. Implement the publisher node
3. Implement the subscriber node
4. Create a launch file to run both nodes
5. Test the communication

### Solution Structure
```
basic_comms/
├── CMakeLists.txt
├── package.xml
├── src/
│   ├── publisher_node.cpp
│   └── subscriber_node.cpp
├── launch/
│   └── basic_comms_launch.py
└── README.md
```

### Publisher Node Template
```cpp
#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"

class PublisherNode : public rclcpp::Node
{
public:
    PublisherNode() : Node("publisher_node")
    {
        // Create publisher with topic name and queue size
        publisher_ = this->create_publisher<std_msgs::msg::String>("chatter", 10);
        
        // Create timer to publish messages periodically
        timer_ = this->create_wall_timer(
            500ms, std::bind(&PublisherNode::timer_callback, this));
        
        RCLCPP_INFO(this->get_logger(), "Publisher node initialized");
    }

private:
    void timer_callback()
    {
        auto message = std_msgs::msg::String();
        message.data = "Hello World " + std::to_string(count_++);
        
        RCLCPP_INFO(this->get_logger(), "Publishing: '%s'", message.data.c_str());
        publisher_->publish(message);
    }
    
    rclcpp::TimerBase::SharedPtr timer_;
    rclcpp::Publisher<std_msgs::msg::String>::SharedPtr publisher_;
    size_t count_ = 0;
};

int main(int argc, char * argv[])
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<PublisherNode>());
    rclcpp::shutdown();
    return 0;
}
```

### Subscriber Node Template
```cpp
#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"

class SubscriberNode : public rclcpp::Node
{
public:
    SubscriberNode() : Node("subscriber_node")
    {
        // Create subscription with topic name and queue size
        subscription_ = this->create_subscription<std_msgs::msg::String>(
            "chatter", 10,
            std::bind(&SubscriberNode::topic_callback, this, std::placeholders::_1));
        
        RCLCPP_INFO(this->get_logger(), "Subscriber node initialized");
    }

private:
    void topic_callback(const std_msgs::msg::String::SharedPtr msg) const
    {
        RCLCPP_INFO(this->get_logger(), "I heard: '%s'", msg->data.c_str());
    }
    
    rclcpp::Subscription<std_msgs::msg::String>::SharedPtr subscription_;
};

int main(int argc, char * argv[])
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<SubscriberNode>());
    rclcpp::shutdown();
    return 0;
}
```

### Launch File Template
```python
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='basic_comms',
            executable='publisher_node',
            name='publisher_node',
            output='screen'
        ),
        Node(
            package='basic_comms',
            executable='subscriber_node',
            name='subscriber_node',
            output='screen'
        )
    ])
```

## Exercise 2: Service Server and Client

### Objective
Create a service server and client that perform a mathematical operation (e.g., addition).

### Requirements
1. Create a service server that adds two integers
2. Create a service client that sends requests to the server
3. Implement proper error handling and timeouts
4. Use custom service message types

### Steps
1. Define a custom service message for addition
2. Implement the service server
3. Implement the service client
4. Test the service communication

### Custom Service Definition
Create a file `srv/AddTwoInts.srv`:
```
int64 a
int64 b
---
int64 sum
```

### Service Server Template
```cpp
#include "rclcpp/rclcpp.hpp"
#include "my_service/srv/add_two_ints.hpp"  // Custom service type

class ServiceServer : public rclcpp::Node
{
public:
    ServiceServer() : Node("service_server")
    {
        // Create service server
        service_ = this->create_service<my_service::srv::AddTwoInts>(
            "add_two_ints",
            [this](
                const my_service::srv::AddTwoInts::Request::SharedPtr request,
                my_service::srv::AddTwoInts::Response::SharedPtr response) {
                    response->sum = request->a + request->b;
                    RCLCPP_INFO(this->get_logger(), 
                               "Request: %ld + %ld = %ld", 
                               request->a, request->b, response->sum);
                });
        
        RCLCPP_INFO(this->get_logger(), "Service server initialized");
    }

private:
    rclcpp::Service<my_service::srv::AddTwoInts>::SharedPtr service_;
};

int main(int argc, char * argv[])
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<ServiceServer>());
    rclcpp::shutdown();
    return 0;
}
```

### Service Client Template
```cpp
#include "rclcpp/rclcpp.hpp"
#include "my_service/srv/add_two_ints.hpp"

class ServiceClient : public rclcpp::Node
{
public:
    ServiceClient() : Node("service_client")
    {
        // Create client
        client_ = this->create_client<my_service::srv::AddTwoInts>("add_two_ints");
        
        // Wait for service to be available
        while (!client_->wait_for_service(std::chrono::seconds(1))) {
            if (!rclcpp::ok()) {
                RCLCPP_ERROR(this->get_logger(), "Interrupted while waiting for the service. Exiting.");
                return;
            }
            RCLCPP_INFO(this->get_logger(), "Service not available, waiting again...");
        }
        
        // Send request after a delay
        timer_ = this->create_wall_timer(
            std::chrono::milliseconds(500),
            std::bind(&ServiceClient::send_request, this));
    }

private:
    void send_request()
    {
        auto request = std::make_shared<my_service::srv::AddTwoInts::Request>();
        request->a = 2;
        request->b = 3;
        
        // Asynchronously call service
        auto future = client_->async_send_request(request);
        
        // Handle response when available
        using ServiceResponseFuture = rclcpp::Client<my_service::srv::AddTwoInts>::SharedFuture;
        auto callback = [this](ServiceResponseFuture future) {
            RCLCPP_INFO(this->get_logger(), "Result: %ld", future.get()->sum);
        };
        
        future.then(callback);
        
        // Cancel the timer after sending one request
        timer_->cancel();
    }
    
    rclcpp::Client<my_service::srv::AddTwoInts>::SharedPtr client_;
    rclcpp::TimerBase::SharedPtr timer_;
};

int main(int argc, char * argv[])
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<ServiceClient>());
    rclcpp::shutdown();
    return 0;
}
```

## Exercise 3: Action Server and Client

### Objective
Create an action server and client that simulates a navigation task with feedback.

### Requirements
1. Create an action server that simulates navigation to a goal
2. Provide feedback on progress during navigation
3. Implement cancellation capability
4. Create a client that sends navigation goals and handles feedback

### Steps
1. Define a custom action message for navigation
2. Implement the action server with feedback and cancellation
3. Implement the action client with goal sending and feedback handling
4. Test the action communication

### Custom Action Definition
Create a file `action/Navigate.action`:
```
# Goal: target position
geometry_msgs/Point target_position
float64 max_time
---
# Result: success status and time taken
bool success
float64 time_taken
string message
---
# Feedback: current position and progress
geometry_msgs/Point current_position
float64 distance_remaining
float64 progress_percentage
```

### Action Server Template
```cpp
#include "rclcpp/rclcpp.hpp"
#include "rclcpp_action/rclcpp_action.hpp"
#include "my_action/action/navigate.hpp"
#include "geometry_msgs/msg/point.hpp"

class NavigateActionServer : public rclcpp::Node
{
public:
    using Navigate = my_action::action::Navigate;
    using GoalHandleNavigate = rclcpp_action::ServerGoalHandle<Navigate>;

    NavigateActionServer() : Node("navigate_action_server")
    {
        using namespace std::placeholders;

        // Create action server
        this->action_server_ = rclcpp_action::create_server<Navigate>(
            this->get_node_base_interface(),
            this->get_node_clock_interface(),
            this->get_node_logging_interface(),
            this->get_node_waitables_interface(),
            "navigate",
            std::bind(&NavigateActionServer::handle_goal, this, _1, _2),
            std::bind(&NavigateActionServer::handle_cancel, this, _1),
            std::bind(&NavigateActionServer::handle_accepted, this, _1));
            
        RCLCPP_INFO(this->get_logger(), "Navigate action server initialized");
    }

private:
    rclcpp_action::GoalResponse handle_goal(
        const rclcpp_action::GoalUUID & uuid,
        std::shared_ptr<const Navigate::Goal> goal)
    {
        RCLCPP_INFO(this->get_logger(), "Received navigation goal request");
        // Accept all goals for this example
        return rclcpp_action::GoalResponse::ACCEPT_AND_EXECUTE;
    }

    rclcpp_action::CancelResponse handle_cancel(
        const std::shared_ptr<GoalHandleNavigate> goal_handle)
    {
        RCLCPP_INFO(this->get_logger(), "Received request to cancel navigation goal");
        return rclcpp_action::CancelResponse::ACCEPT;
    }

    void handle_accepted(const std::shared_ptr<GoalHandleNavigate> goal_handle)
    {
        using namespace std::placeholders;
        // Execute in a separate thread to avoid blocking the executor
        std::thread{std::bind(&NavigateActionServer::execute, this, _1), goal_handle}.detach();
    }

    void execute(const std::shared_ptr<GoalHandleNavigate> goal_handle)
    {
        RCLCPP_INFO(this->get_logger(), "Executing navigation goal");

        // Get goal parameters
        auto target = goal_handle->get_goal()->target_position;
        auto max_time = goal_handle->get_goal()->max_time;
        
        // Initialize current position (starting at origin)
        geometry_msgs::msg::Point current_pos;
        current_pos.x = 0.0;
        current_pos.y = 0.0;
        current_pos.z = 0.0;
        
        // Calculate distance to target
        double total_distance = sqrt(
            pow(target.x, 2) + 
            pow(target.y, 2) + 
            pow(target.z, 2)
        );
        
        // Create feedback and result messages
        auto feedback = std::make_shared<Navigate::Feedback>();
        auto result = std::make_shared<Navigate::Result>();
        
        // Simulate navigation progress
        double progress = 0.0;
        double time_elapsed = 0.0;
        double time_step = 0.1;  // seconds per step
        double max_steps = max_time / time_step;
        int step_count = 0;
        
        while (progress < 1.0 && step_count < static_cast<int>(max_steps)) {
            // Check if goal was canceled
            if (goal_handle->is_canceling()) {
                RCLCPP_INFO(this->get_logger(), "Navigation goal is canceling");
                result->success = false;
                result->time_taken = time_elapsed;
                result->message = "Goal canceled";
                goal_handle->canceled(result);
                RCLCPP_INFO(this->get_logger(), "Navigation goal was canceled");
                return;
            }
            
            // Update progress
            progress = std::min(1.0, progress + 0.01);  // 1% per step
            time_elapsed += time_step;
            step_count++;
            
            // Update current position based on progress
            current_pos.x = target.x * progress;
            current_pos.y = target.y * progress;
            current_pos.z = target.z * progress;
            
            // Calculate distance remaining
            double distance_remaining = sqrt(
                pow(target.x - current_pos.x, 2) + 
                pow(target.y - current_pos.y, 2) + 
                pow(target.z - current_pos.z, 2)
            );
            
            // Update feedback
            feedback->current_position = current_pos;
            feedback->distance_remaining = distance_remaining;
            feedback->progress_percentage = progress * 100.0;
            
            // Publish feedback
            goal_handle->publish_feedback(feedback);
            
            RCLCPP_INFO(
                this->get_logger(), 
                "Progress: %.1f%%, Distance remaining: %.2f", 
                feedback->progress_percentage, 
                feedback->distance_remaining
            );
            
            // Sleep to simulate navigation time
            std::this_thread::sleep_for(std::chrono::milliseconds(static_cast<int>(time_step * 1000)));
        }
        
        // Check if goal was canceled during execution
        if (goal_handle->is_canceling()) {
            RCLCPP_INFO(this->get_logger(), "Navigation goal is canceling");
            result->success = false;
            result->time_taken = time_elapsed;
            result->message = "Goal canceled";
            goal_handle->canceled(result);
            RCLCPP_INFO(this->get_logger(), "Navigation goal was canceled");
            return;
        }
        
        // Set result and succeed
        result->success = (progress >= 1.0);
        result->time_taken = time_elapsed;
        result->message = result->success ? "Navigation completed successfully" : "Navigation timed out";
        
        if (result->success) {
            goal_handle->succeed(result);
            RCLCPP_INFO(this->get_logger(), "Navigation goal succeeded");
        } else {
            goal_handle->abort(result);
            RCLCPP_INFO(this->get_logger(), "Navigation goal aborted due to timeout");
        }
    }

    rclcpp_action::Server<Navigate>::SharedPtr action_server_;
};

int main(int argc, char * argv[])
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<NavigateActionServer>());
    rclcpp::shutdown();
    return 0;
}
```

### Action Client Template
```cpp
#include "rclcpp/rclcpp.hpp"
#include "rclcpp_action/rclcpp_action.hpp"
#include "my_action/action/navigate.hpp"

class NavigateActionClient : public rclcpp::Node
{
public:
    using Navigate = my_action::action::Navigate;

    NavigateActionClient() : Node("navigate_action_client")
    {
        this->client_ptr_ = rclcpp_action::create_client<Navigate>(
            this->get_node_base_interface(),
            this->get_node_graph_interface(),
            this->get_node_logging_interface(),
            this->get_node_waitables_interface(),
            "navigate");

        // Send goal after initialization
        this->timer_ = this->create_wall_timer(
            std::chrono::milliseconds(500),
            std::bind(&NavigateActionClient::send_goal, this));
    }

    void send_goal()
    {
        using namespace std::placeholders;

        this->timer_->cancel();

        if (!this->client_ptr_->wait_for_action_server(std::chrono::seconds(10))) {
            RCLCPP_ERROR(this->get_logger(), "Action server not available after waiting");
            return;
        }

        // Create goal
        auto goal_msg = Navigate::Goal();
        goal_msg.target_position.x = 5.0;
        goal_msg.target_position.y = 3.0;
        goal_msg.target_position.z = 0.0;
        goal_msg.max_time = 30.0;  // 30 seconds maximum

        RCLCPP_INFO(this->get_logger(), "Sending navigation goal");

        // Set options for the goal
        auto send_goal_options = rclcpp_action::Client<Navigate>::SendGoalOptions();
        send_goal_options.goal_response_callback =
            std::bind(&NavigateActionClient::goal_response_callback, this, _1);
        send_goal_options.feedback_callback =
            std::bind(&NavigateActionClient::feedback_callback, this, _1, _2);
        send_goal_options.result_callback =
            std::bind(&NavigateActionClient::result_callback, this, _1);

        // Send goal
        auto future_goal_handle =
            this->client_ptr_->async_send_goal(goal_msg, send_goal_options);
    }

private:
    void goal_response_callback(std::shared_future<GoalHandleNavigate::SharedPtr> future)
    {
        auto goal_handle = future.get();
        if (!goal_handle) {
            RCLCPP_ERROR(this->get_logger(), "Goal was rejected by server");
            return;
        }
        RCLCPP_INFO(this->get_logger(), "Goal accepted by server, navigating to target");
    }

    void feedback_callback(
        GoalHandleNavigate::SharedPtr,
        const std::shared_ptr<const Navigate::Feedback> feedback)
    {
        RCLCPP_INFO(
            this->get_logger(),
            "Current position: (%.2f, %.2f, %.2f), Progress: %.1f%%, Distance: %.2f",
            feedback->current_position.x,
            feedback->current_position.y,
            feedback->current_position.z,
            feedback->progress_percentage,
            feedback->distance_remaining);
    }

    void result_callback(const GoalHandleNavigate::WrappedResult & result)
    {
        switch (result.code) {
            case rclcpp_action::ResultCode::SUCCEEDED:
                RCLCPP_INFO(this->get_logger(), "Navigation succeeded!");
                break;
            case rclcpp_action::ResultCode::CANCELED:
                RCLCPP_INFO(this->get_logger(), "Navigation was canceled");
                break;
            case rclcpp_action::ResultCode::ABORTED:
                RCLCPP_ERROR(this->get_logger(), "Navigation failed: %s", result.result->message.c_str());
                break;
        }

        RCLCPP_INFO(this->get_logger(), "Result - Success: %s", result.result->success ? "Yes" : "No");
        RCLCPP_INFO(this->get_logger(), "Time taken: %.2f seconds", result.result->time_taken);
        RCLCPP_INFO(this->get_logger(), "Message: %s", result.result->message.c_str());

        rclcpp::shutdown();
    }

    rclcpp_action::Client<Navigate>::SharedPtr client_ptr_;
    rclcpp::TimerBase::SharedPtr timer_;
    using GoalHandleNavigate = rclcpp_action::ClientGoalHandle<Navigate>;
};

int main(int argc, char * argv[])
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<NavigateActionClient>());
    rclcpp::shutdown();
    return 0;
}
```

## Exercise 4: Parameter Server Implementation

### Objective
Create a node that demonstrates the use of ROS 2 parameters for configuration.

### Requirements
1. Create a node that declares and uses parameters
2. Implement parameter callbacks for dynamic reconfiguration
3. Use a configuration file to set parameters
4. Demonstrate parameter validation

### Steps
1. Create a node with parameter declarations
2. Implement parameter callback functions
3. Create a configuration file
4. Test parameter changes at runtime

### Parameter Node Template
```cpp
#include "rclcpp/rclcpp.hpp"

class ParameterNode : public rclcpp::Node
{
public:
    ParameterNode() : Node("parameter_node")
    {
        // Declare parameters with default values
        this->declare_parameter("robot_name", "default_robot");
        this->declare_parameter("max_velocity", 1.0);
        this->declare_parameter("safety_distance", 0.5);
        this->declare_parameter("operation_mode", "autonomous");
        
        // Get initial parameter values
        this->get_parameter("robot_name", robot_name_);
        this->get_parameter("max_velocity", max_velocity_);
        this->get_parameter("safety_distance", safety_distance_);
        this->get_parameter("operation_mode", operation_mode_);
        
        // Set parameter callback
        this->set_on_parameters_set_callback(
            [this](const std::vector<rclcpp::Parameter> & parameters) {
                auto result = rcl_interfaces::msg::SetParametersResult();
                result.successful = true;
                
                for (const auto & parameter : parameters) {
                    if (parameter.get_name() == "max_velocity") {
                        if (parameter.get_type() != rclcpp::ParameterType::PARAMETER_DOUBLE) {
                            result.successful = false;
                            result.reason = "max_velocity must be a double";
                            break;
                        }
                        
                        double value = parameter.as_double();
                        if (value < 0.0 || value > 5.0) {
                            result.successful = false;
                            result.reason = "max_velocity must be between 0.0 and 5.0";
                            break;
                        }
                        
                        max_velocity_ = value;
                        RCLCPP_INFO(this->get_logger(), "Updated max_velocity to: %.2f", max_velocity_);
                    }
                    else if (parameter.get_name() == "operation_mode") {
                        if (parameter.get_type() != rclcpp::ParameterType::PARAMETER_STRING) {
                            result.successful = false;
                            result.reason = "operation_mode must be a string";
                            break;
                        }
                        
                        std::string value = parameter.as_string();
                        if (value != "autonomous" && value != "manual" && value != "emergency") {
                            result.successful = false;
                            result.reason = "operation_mode must be 'autonomous', 'manual', or 'emergency'";
                            break;
                        }
                        
                        operation_mode_ = value;
                        RCLCPP_INFO(this->get_logger(), "Updated operation_mode to: %s", operation_mode_.c_str());
                    }
                }
                
                return result;
            });
        
        // Create a timer to periodically display parameters
        timer_ = this->create_wall_timer(
            std::chrono::seconds(2),
            [this]() {
                RCLCPP_INFO(this->get_logger(), 
                           "Current parameters - Robot: %s, Max Vel: %.2f, Safety Dist: %.2f, Mode: %s",
                           robot_name_.c_str(), max_velocity_, safety_distance_, operation_mode_.c_str());
            });
        
        RCLCPP_INFO(this->get_logger(), "Parameter node initialized");
    }

private:
    std::string robot_name_;
    double max_velocity_;
    double safety_distance_;
    std::string operation_mode_;
    
    rclcpp::TimerBase::SharedPtr timer_;
};

int main(int argc, char * argv[])
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<ParameterNode>());
    rclcpp::shutdown();
    return 0;
}
```

### Configuration File Template (`config/params.yaml`)
```yaml
parameter_node:
  ros__parameters:
    robot_name: "turtlebot4"
    max_velocity: 0.8
    safety_distance: 0.3
    operation_mode: "autonomous"
```

## Exercise 5: Complex System Integration

### Objective
Create a multi-node system that demonstrates the integration of topics, services, actions, and parameters.

### Requirements
1. Create a navigation system with multiple nodes
2. Use topics for sensor data and status updates
3. Use services for configuration and control
4. Use actions for long-running navigation tasks
5. Use parameters for system configuration

### System Architecture
```
Navigation System
├── Sensor Node: Publishes sensor data
├── Planner Node: Plans navigation paths
├── Controller Node: Controls robot motion
├── UI Node: Provides user interface
└── Parameter Server: Manages system parameters
```

### Complete System Implementation
```cpp
// sensor_node.cpp
#include "rclcpp/rclcpp.hpp"
#include "sensor_msgs/msg/laser_scan.hpp"
#include "geometry_msgs/msg/twist.hpp"

class SensorNode : public rclcpp::Node
{
public:
    SensorNode() : Node("sensor_node")
    {
        // Publisher for sensor data
        sensor_pub_ = this->create_publisher<sensor_msgs::msg::LaserScan>("scan", 10);
        
        // Timer to simulate sensor data
        timer_ = this->create_wall_timer(
            std::chrono::milliseconds(100),
            [this]() {
                auto msg = sensor_msgs::msg::LaserScan();
                msg.header.stamp = this->now();
                msg.header.frame_id = "laser_frame";
                
                // Simulate laser scan data
                msg.angle_min = -1.57;  // -90 degrees
                msg.angle_max = 1.57;   // 90 degrees
                msg.angle_increment = 0.01;
                msg.time_increment = 0.0;
                msg.scan_time = 0.1;
                msg.range_min = 0.1;
                msg.range_max = 10.0;
                
                // Fill with simulated data
                int num_readings = (msg.angle_max - msg.angle_min) / msg.angle_increment;
                msg.ranges.resize(num_readings);
                
                for (int i = 0; i < num_readings; ++i) {
                    msg.ranges[i] = 2.0 + (rand() % 100) / 100.0;  // Random distances between 2-3m
                }
                
                sensor_pub_->publish(msg);
            });
    }

private:
    rclcpp::Publisher<sensor_msgs::msg::LaserScan>::SharedPtr sensor_pub_;
    rclcpp::TimerBase::SharedPtr timer_;
};

// controller_node.cpp
#include "rclcpp/rclcpp.hpp"
#include "geometry_msgs/msg/twist.hpp"
#include "nav_msgs/msg/odometry.hpp"

class ControllerNode : public rclcpp::Node
{
public:
    ControllerNode() : Node("controller_node")
    {
        // Publisher for velocity commands
        cmd_vel_pub_ = this->create_publisher<geometry_msgs::msg::Twist>("cmd_vel", 10);
        
        // Subscription to odometry
        odom_sub_ = this->create_subscription<nav_msgs::msg::Odometry>(
            "odom", 10,
            [this](const nav_msgs::msg::Odometry::SharedPtr msg) {
                current_x_ = msg->pose.pose.position.x;
                current_y_ = msg->pose.pose.position.y;
                
                // Extract orientation (simplified)
                current_theta_ = 2 * atan2(msg->pose.pose.orientation.z, msg->pose.pose.orientation.w);
            });
        
        // Timer for control loop
        control_timer_ = this->create_wall_timer(
            std::chrono::milliseconds(50),  // 20 Hz control loop
            [this]() {
                // Simple control logic - move forward
                auto cmd_msg = geometry_msgs::msg::Twist();
                cmd_msg.linear.x = 0.5;  // Move forward at 0.5 m/s
                cmd_msg.angular.z = 0.0; // No rotation
                
                cmd_vel_pub_->publish(cmd_msg);
            });
    }

private:
    rclcpp::Publisher<geometry_msgs::msg::Twist>::SharedPtr cmd_vel_pub_;
    rclcpp::Subscription<nav_msgs::msg::Odometry>::SharedPtr odom_sub_;
    rclcpp::TimerBase::SharedPtr control_timer_;
    
    double current_x_ = 0.0;
    double current_y_ = 0.0;
    double current_theta_ = 0.0;
};

int main(int argc, char * argv[])
{
    rclcpp::init(argc, argv);
    
    auto sensor_node = std::make_shared<SensorNode>();
    auto controller_node = std::make_shared<ControllerNode>();
    
    // Create executor and add nodes
    rclcpp::executors::MultiThreadedExecutor executor;
    executor.add_node(sensor_node);
    executor.add_node(controller_node);
    
    executor.spin();
    
    rclcpp::shutdown();
    return 0;
}
```

## Assessment Criteria

### For Each Exercise:
- **Functionality (40%)**: Does the system work as expected?
- **Code Quality (25%)**: Is the code well-structured and documented?
- **ROS 2 Concepts (20%)**: Are ROS 2 concepts properly implemented?
- **Error Handling (15%)**: Are errors handled appropriately?

## Additional Resources

1. [ROS 2 Tutorials](https://docs.ros.org/en/humble/Tutorials.html)
2. [ROS 2 Design](https://design.ros2.org/)
3. [rclcpp API Documentation](https://docs.ros.org/en/humble/p/rclcpp/)
4. [ROS 2 Actions Documentation](https://docs.ros.org/en/humble/p/rclpy/)

## Troubleshooting Tips

1. **Node Communication**: Check that nodes are on the same ROS domain
2. **Topic Names**: Verify topic names match between publishers and subscribers
3. **Message Types**: Ensure message types are consistent
4. **Parameter Names**: Check parameter names and namespaces
5. **Action Names**: Verify action names match between clients and servers

<div class="content-section" style={{padding: '1.5rem', textAlign: 'center', margin: '2rem 0'}}>

### Continue Learning

Explore the next module.

<div class="row" style={{marginTop: '1rem', gap: '1rem', justifyContent: 'center'}}>
  <Link to="/module1/ros2-actions" className="button button--secondary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: 'transparent', border: '2px solid #00d4ff', color: '#00d4ff', fontWeight: '600', transition: 'all 0.3s ease', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
    ← Previous: ROS 2 Actions
  </Link>
  <Link to="/module2/digital-twin-intro" className="button button--primary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: '#007bff', border: 'none', color: 'white', fontWeight: '600', transition: 'all 0.3s ease', boxShadow: '0 4px 6px rgba(0,119,255,0.3)', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
    Next: Module 2 - Digital Twin →
  </Link>
</div>

</div>