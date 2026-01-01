---
sidebar_position: 7
title: ROS 2 Actions
---

import Link from '@docusaurus/Link';

# ROS 2 Actions

<div class="hero hero--primary" style={{background: 'linear-gradient(135deg, #16213e 0%, #0f0f1a 100%)', padding: '3rem 0', margin: '1rem 0', borderRadius: '12px', boxShadow: '0 4px 6px rgba(0,0,0,0.1)'}}>

<div class="container" style={{textAlign: 'center', maxWidth: '1200px', margin: '0 auto', padding: '0 2rem'}}>

<h1 class="hero__title" style={{fontSize: '2.2rem', color: '#00d4ff', marginBottom: '1rem', fontWeight: '600', textShadow: '0 2px 4px rgba(0,0,0,0.3)'}}>
  ROS 2 Actions
</h1>

<p class="hero__subtitle" style={{fontSize: '1.4rem', color: '#e6e6e6', maxWidth: '800px', margin: '0 auto 1.5rem', lineHeight: '1.6'}}>
  Understanding actions in Robot Operating System 2
</p>

</div>

</div>

## Introduction to ROS 2 Actions

Actions in ROS 2 provide a communication pattern for long-running tasks that may provide feedback during execution and can be canceled. Actions combine the features of services (request-response) and topics (feedback) to handle operations that take a significant amount of time to complete, such as navigation goals, manipulation tasks, or data processing operations.

## Action Fundamentals

### Action Pattern
The action pattern in ROS 2 includes three components:

- **Goal**: Request sent to start an action
- **Feedback**: Periodic updates during action execution
- **Result**: Final outcome of the action

### Action Characteristics
- **Long-running**: Designed for operations that take time
- **Feedback**: Provides updates during execution
- **Cancelable**: Can be canceled during execution
- **Stateful**: Maintains state during execution
- **Typed**: Uses specific message types for goal, feedback, and result

## Action Architecture

### Action Message Types
Actions use three message types defined in `.action` files:
- **Goal**: Message sent to start the action
- **Result**: Message sent when action completes
- **Feedback**: Message sent periodically during execution

Example action definition:
```
# Goal part
int32 order
---
# Result part
int32[] sequence
---
# Feedback part
int32[] sequence
int32 current_number
```

### Action Server and Client
- **Action Server**: Executes actions and sends feedback/results
- **Action Client**: Sends goals and receives feedback/results

## Creating Action Servers

### C++ Action Server Implementation

```cpp
#include "rclcpp/rclcpp.hpp"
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

        // Create action server
        this->action_server_ = rclcpp_action::create_server<Fibonacci>(
            this->get_node_base_interface(),
            this->get_node_clock_interface(),
            this->get_node_logging_interface(),
            this->get_node_waitables_interface(),
            "fibonacci",  // Action name
            std::bind(&FibonacciActionServer::handle_goal, this, _1, _2),
            std::bind(&FibonacciActionServer::handle_cancel, this, _1),
            std::bind(&FibonacciActionServer::handle_accepted, this, _1));
    }

private:
    // Handle new goal request
    rclcpp_action::GoalResponse handle_goal(
        const rclcpp_action::GoalUUID & uuid,
        std::shared_ptr<const Fibonacci::Goal> goal)
    {
        RCLCPP_INFO(this->get_logger(), "Received goal request with order %d", goal->order);
        // Accept all goals for this example
        return rclcpp_action::GoalResponse::ACCEPT_AND_EXECUTE;
    }

    // Handle cancel request
    rclcpp_action::CancelResponse handle_cancel(
        const std::shared_ptr<GoalHandleFibonacci> goal_handle)
    {
        RCLCPP_INFO(this->get_logger(), "Received request to cancel goal");
        // Accept all cancel requests for this example
        return rclcpp_action::CancelResponse::ACCEPT;
    }

    // Handle accepted goal
    void handle_accepted(const std::shared_ptr<GoalHandleFibonacci> goal_handle)
    {
        using namespace std::placeholders;
        // This needs to return quickly to avoid blocking the executor
        // So spin up a new thread to execute the action
        std::thread{std::bind(&FibonacciActionServer::execute, this, _1), goal_handle}.detach();
    }

    // Execute the action
    void execute(const std::shared_ptr<GoalHandleFibonacci> goal_handle)
    {
        RCLCPP_INFO(this->get_logger(), "Executing goal");

        // Create feedback and result messages
        auto feedback = std::make_shared<Fibonacci::Feedback>();
        auto result = std::make_shared<Fibonacci::Result>();

        // Start with initial sequence
        auto sequence = std::vector<int32_t>{0, 1};
        feedback->sequence = sequence;

        // Send initial feedback
        goal_handle->publish_feedback(feedback);

        // Calculate Fibonacci sequence up to the goal order
        for (int i = 1; (size_t)i < goal_handle->get_goal()->order; ++i) {
            // Check if there was a cancel request
            if (goal_handle->is_canceling()) {
                RCLCPP_INFO(this->get_logger(), "Goal is canceling");
                result->sequence = sequence;
                goal_handle->canceled(result);
                RCLCPP_INFO(this->get_logger(), "Goal was canceled");
                return;
            }

            // Calculate next Fibonacci number
            sequence.push_back(sequence[i] + sequence[i - 1]);
            
            // Update feedback
            feedback->sequence = sequence;
            feedback->current_number = sequence.back();
            
            // Publish feedback
            goal_handle->publish_feedback(feedback);
            
            RCLCPP_INFO(this->get_logger(), "Publishing feedback: %d", sequence.back());

            // Sleep to simulate work
            std::this_thread::sleep_for(std::chrono::milliseconds(500));
        }

        // Check if goal was canceled during execution
        if (goal_handle->is_canceling()) {
            RCLCPP_INFO(this->get_logger(), "Goal is canceling");
            result->sequence = sequence;
            goal_handle->canceled(result);
            RCLCPP_INFO(this->get_logger(), "Goal was canceled");
            return;
        }

        // Set result and succeed
        result->sequence = sequence;
        goal_handle->succeed(result);
        RCLCPP_INFO(this->get_logger(), "Goal succeeded");
    }

    rclcpp_action::Server<Fibonacci>::SharedPtr action_server_;
};
```

### Python Action Server Implementation

```python
import time
import threading

import rclpy
from rclpy.action import ActionServer
from rclpy.node import Node

from example_interfaces.action import Fibonacci


class FibonacciActionServer(Node):

    def __init__(self):
        super().__init__('fibonacci_action_server')
        self._action_server = ActionServer(
            self,
            Fibonacci,
            'fibonacci',
            execute_callback=self.execute_callback,
            goal_callback=self.goal_callback,
            cancel_callback=self.cancel_callback)

    def goal_callback(self, goal_request):
        """Accept or reject a client request to begin an action."""
        self.get_logger().info('Received goal request')
        return rclpy.action.server.GoalResponse.ACCEPT

    def cancel_callback(self, goal_handle):
        """Accept or reject a client request to cancel an action."""
        self.get_logger().info('Received cancel request')
        return rclpy.action.server.CancelResponse.ACCEPT

    def execute_callback(self, goal_handle):
        """Execute the goal."""
        self.get_logger().info('Executing goal...')

        # Feedback
        feedback_msg = Fibonacci.Feedback()
        feedback_msg.sequence = [0, 1]

        # Result
        result = Fibonacci.Result()

        for i in range(1, goal_handle.request.order):
            # Check if there was a cancel request
            if goal_handle.is_cancel_requested:
                self.get_logger().info('Goal was canceled')
                result.sequence = feedback_msg.sequence
                goal_handle.canceled(result)
                return result

            # Update Fibonacci sequence
            feedback_msg.sequence.append(
                feedback_msg.sequence[i] + feedback_msg.sequence[i-1])
            
            # Publish feedback
            goal_handle.publish_feedback(feedback_msg)
            
            self.get_logger().info(f'Publishing feedback: {feedback_msg.sequence[-1]}')

            # Sleep to simulate work
            time.sleep(0.5)

        # Check if goal was canceled during execution
        if goal_handle.is_cancel_requested:
            self.get_logger().info('Goal was canceled')
            result.sequence = feedback_msg.sequence
            goal_handle.canceled(result)
            return result

        # Set result and return
        result.sequence = feedback_msg.sequence
        goal_handle.succeed()
        
        self.get_logger().info('Goal succeeded')
        return result


def main(args=None):
    rclpy.init(args=args)

    fibonacci_action_server = FibonacciActionServer()

    rclpy.spin(fibonacci_action_server)

    fibonacci_action_server.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
```

## Creating Action Clients

### C++ Action Client Implementation

```cpp
#include "rclcpp/rclcpp.hpp"
#include "rclcpp_action/rclcpp_action.hpp"
#include "example_interfaces/action/fibonacci.hpp"

class FibonacciActionClient : public rclcpp::Node
{
public:
    using Fibonacci = example_interfaces::action::Fibonacci;

    explicit FibonacciActionClient(const rclcpp::NodeOptions & options = rclcpp::NodeOptions())
    : Node("fibonacci_action_client", options)
    {
        this->client_ptr_ = rclcpp_action::create_client<Fibonacci>(
            this->get_node_base_interface(),
            this->get_node_graph_interface(),
            this->get_node_logging_interface(),
            this->get_node_waitables_interface(),
            "fibonacci");

        this->timer_ = this->create_wall_timer(
            std::chrono::milliseconds(500),
            std::bind(&FibonacciActionClient::send_goal, this));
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
        auto goal_msg = Fibonacci::Goal();
        goal_msg.order = 10;

        // Set options for the goal
        RCLCPP_INFO(this->get_logger(), "Sending goal");

        auto send_goal_options = rclcpp_action::Client<Fibonacci>::SendGoalOptions();
        send_goal_options.goal_response_callback =
            std::bind(&FibonacciActionClient::goal_response_callback, this, _1);
        send_goal_options.feedback_callback =
            std::bind(&FibonacciActionClient::feedback_callback, this, _1, _2);
        send_goal_options.result_callback =
            std::bind(&FibonacciActionClient::result_callback, this, _1);

        // Send goal
        auto future_goal_handle =
            this->client_ptr_->async_send_goal(goal_msg, send_goal_options);
    }

private:
    void goal_response_callback(std::shared_future<GoalHandleFibonacci::SharedPtr> future)
    {
        auto goal_handle = future.get();
        if (!goal_handle) {
            RCLCPP_ERROR(this->get_logger(), "Goal was rejected by server");
            return;
        }
        RCLCPP_INFO(this->get_logger(), "Goal accepted by server, waiting for result");
    }

    void feedback_callback(
        GoalHandleFibonacci::SharedPtr,
        const std::shared_ptr<const Fibonacci::Feedback> feedback)
    {
        RCLCPP_INFO(
            this->get_logger(),
            "Feedback received: %zu",
            feedback->sequence.size());
    }

    void result_callback(const GoalHandleFibonacci::WrappedResult & result)
    {
        switch (result.code) {
            case rclcpp_action::ResultCode::SUCCEEDED:
                RCLCPP_INFO(this->get_logger(), "Goal succeeded");
                break;
            case rclcpp_action::ResultCode::CANCELED:
                RCLCPP_INFO(this->get_logger(), "Goal was canceled");
                break;
            case rclcpp_action::ResultCode::ABORTED:
                RCLCPP_ERROR(this->get_logger(), "Goal was aborted");
                break;
        }

        // Print result
        RCLCPP_INFO(this->get_logger(), "Result received:");
        for (auto number : result.result->sequence) {
            RCLCPP_INFO(this->get_logger(), "  %d", number);
        }

        rclcpp::shutdown();
    }

    rclcpp_action::Client<Fibonacci>::SharedPtr client_ptr_;
    rclcpp::TimerBase::SharedPtr timer_;
    using GoalHandleFibonacci = rclcpp_action::ClientGoalHandle<Fibonacci>;
};
```

### Python Action Client Implementation

```python
import time

import rclpy
from rclpy.action import ActionClient
from rclpy.node import Node

from example_interfaces.action import Fibonacci


class FibonacciActionClient(Node):

    def __init__(self):
        super().__init__('fibonacci_action_client')
        self._action_client = ActionClient(self, Fibonacci, 'fibonacci')

    def send_goal(self, order):
        goal_msg = Fibonacci.Goal()
        goal_msg.order = order

        self._action_client.wait_for_server()

        self._send_goal_future = self._action_client.send_goal_async(
            goal_msg,
            feedback_callback=self.feedback_callback)

        self._send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info('Goal rejected :(')
            return

        self.get_logger().info('Goal accepted :)')

        self._get_result_future = goal_handle.get_result_async()
        self._get_result_future.add_done_callback(self.get_result_callback)

    def feedback_callback(self, feedback_msg):
        feedback = feedback_msg.feedback
        self.get_logger().info(f'Received feedback: {feedback.sequence}')

    def get_result_callback(self, future):
        result = future.result().result
        self.get_logger().info(f'Result: {result.sequence}')
        rclpy.shutdown()


def main(args=None):
    rclpy.init(args=args)

    action_client = FibonacciActionClient()

    # Send goal
    action_client.send_goal(10)

    rclpy.spin(action_client)


if __name__ == '__main__':
    main()
```

## Custom Action Types

### Creating Custom Actions
Custom actions are defined in `.action` files:

```
# In action/CustomAction.action
# Goal part
string target_frame
float64 timeout
---
# Result part
bool success
string message
float64 execution_time
---
# Feedback part
string current_state
float64 progress
geometry_msgs/Pose current_pose
```

### Using Custom Actions

```cpp
// C++ usage
#include "my_package/action/custom_action.hpp"

// Action server
using CustomAction = my_package::action::CustomAction;
using GoalHandleCustomAction = rclcpp_action::ServerGoalHandle<CustomAction>;

auto action_server = rclcpp_action::create_server<CustomAction>(
    node->get_node_base_interface(),
    node->get_node_clock_interface(),
    node->get_node_logging_interface(),
    node->get_node_waitables_interface(),
    "custom_action",
    [](const rclcpp_action::GoalUUID & uuid,
       std::shared_ptr<const CustomAction::Goal> goal) {
        return rclcpp_action::GoalResponse::ACCEPT_AND_EXECUTE;
    },
    [](const std::shared_ptr<GoalHandleCustomAction> goal_handle) {
        return rclcpp_action::CancelResponse::ACCEPT;
    },
    [](const std::shared_ptr<GoalHandleCustomAction> goal_handle) {
        // Execute callback
    });

// Action client
auto client = rclcpp_action::create_client<CustomAction>(
    node->get_node_base_interface(),
    node->get_node_graph_interface(),
    node->get_node_logging_interface(),
    node->get_node_waitables_interface(),
    "custom_action");
```

```python
# Python usage
from my_package.action import CustomAction

# Action server
action_server = ActionServer(
    node,
    CustomAction,
    'custom_action',
    execute_callback=execute_callback,
    goal_callback=goal_callback,
    cancel_callback=cancel_callback)

# Action client
action_client = ActionClient(node, CustomAction, 'custom_action')
```

## Action Quality of Service

### Action QoS Settings
Actions have specific QoS settings for different components:

```cpp
#include "rclcpp/rclcpp.hpp"
#include "rclcpp_action/rclcpp_action.hpp"
#include "example_interfaces/action/fibonacci.hpp"

class QoSActionServer : public rclcpp::Node
{
public:
    using Fibonacci = example_interfaces::action::Fibonacci;

    QoSActionServer() : Node("qos_action_server")
    {
        // Create custom QoS profiles
        rclcpp::QoS goal_qos(10);
        goal_qos.reliability(RMW_QOS_POLICY_RELIABILITY_RELIABLE);
        
        rclcpp::QoS result_qos(10);
        result_qos.reliability(RMW_QOS_POLICY_RELIABILITY_RELIABLE);
        
        rclcpp::QoS feedback_qos(10);
        feedback_qos.reliability(RMW_QOS_POLICY_RELIABILITY_BEST_EFFORT);

        // Create action server with custom QoS
        this->action_server_ = rclcpp_action::create_server<Fibonacci>(
            this->get_node_base_interface(),
            this->get_node_clock_interface(),
            this->get_node_logging_interface(),
            this->get_node_waitables_interface(),
            "qos_fibonacci",
            std::bind(&QoSActionServer::handle_goal, this, _1, _2),
            std::bind(&QoSActionServer::handle_cancel, this, _1),
            std::bind(&QoSActionServer::handle_accepted, this, _1),
            goal_qos,      // Goal QoS
            result_qos,    // Result QoS
            feedback_qos   // Feedback QoS
        );
    }

private:
    // Implementation methods...
    rclcpp_action::Server<Fibonacci>::SharedPtr action_server_;
};
```

## Advanced Action Features

### Action with Callback Groups

```cpp
#include "rclcpp/rclcpp.hpp"
#include "rclcpp_action/rclcpp_action.hpp"
#include "example_interfaces/action/fibonacci.hpp"

class CallbackGroupActionServer : public rclcpp::Node
{
public:
    using Fibonacci = example_interfaces::action::Fibonacci;

    CallbackGroupActionServer() : Node("callback_group_action_server")
    {
        // Create callback group
        callback_group_ = this->create_callback_group(
            rclcpp::CallbackGroupType::MutuallyExclusive);

        // Create action server with callback group
        this->action_server_ = rclcpp_action::create_server<Fibonacci>(
            this->get_node_base_interface(),
            this->get_node_clock_interface(),
            this->get_node_logging_interface(),
            this->get_node_waitables_interface(),
            "fibonacci",
            std::bind(&CallbackGroupActionServer::handle_goal, this, _1, _2),
            std::bind(&CallbackGroupActionServer::handle_cancel, this, _1),
            std::bind(&CallbackGroupActionServer::handle_accepted, this, _1),
            rmw_qos_profile_services_default,
            rmw_qos_profile_services_default,
            rmw_qos_profile_services_default,
            callback_group_);
    }

private:
    rclcpp_action::Server<Fibonacci>::SharedPtr action_server_;
    rclcpp::CallbackGroup::SharedPtr callback_group_;
};
```

### Action Goal Handling with Conditions

```cpp
#include "rclcpp/rclcpp.hpp"
#include "rclcpp_action/rclcpp_action.hpp"
#include "example_interfaces/action/fibonacci.hpp"

class ConditionalActionServer : public rclcpp::Node
{
public:
    using Fibonacci = example_interfaces::action::Fibonacci;
    using GoalHandleFibonacci = rclcpp_action::ServerGoalHandle<Fibonacci>;

    ConditionalActionServer() : Node("conditional_action_server")
    {
        this->action_server_ = rclcpp_action::create_server<Fibonacci>(
            this->get_node_base_interface(),
            this->get_node_clock_interface(),
            this->get_node_logging_interface(),
            this->get_node_waitables_interface(),
            "fibonacci",
            std::bind(&ConditionalActionServer::handle_goal, this, _1, _2),
            std::bind(&ConditionalActionServer::handle_cancel, this, _1),
            std::bind(&ConditionalActionServer::handle_accepted, this, _1));
    }

private:
    rclcpp_action::GoalResponse handle_goal(
        const rclcpp_action::GoalUUID & uuid,
        std::shared_ptr<const Fibonacci::Goal> goal)
    {
        RCLCPP_INFO(this->get_logger(), "Received goal request with order %d", goal->order);
        
        // Conditionally accept or reject goals
        if (goal->order > 0 && goal->order <= 20) {
            RCLCPP_INFO(this->get_logger(), "Accepting goal");
            return rclcpp_action::GoalResponse::ACCEPT_AND_EXECUTE;
        } else {
            RCLCPP_WARN(this->get_logger(), "Rejecting goal - order must be between 1 and 20");
            return rclcpp_action::GoalResponse::REJECT;
        }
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
        std::thread{std::bind(&ConditionalActionServer::execute, this, _1), goal_handle}.detach();
    }

    void execute(const std::shared_ptr<GoalHandleFibonacci> goal_handle)
    {
        RCLCPP_INFO(this->get_logger(), "Executing goal");

        auto feedback = std::make_shared<Fibonacci::Feedback>();
        auto result = std::make_shared<Fibonacci::Result>();

        auto sequence = std::vector<int32_t>{0, 1};
        feedback->sequence = sequence;

        goal_handle->publish_feedback(feedback);

        for (int i = 1; (size_t)i < goal_handle->get_goal()->order; ++i) {
            if (goal_handle->is_canceling()) {
                RCLCPP_INFO(this->get_logger(), "Goal is canceling");
                result->sequence = sequence;
                goal_handle->canceled(result);
                RCLCPP_INFO(this->get_logger(), "Goal was canceled");
                return;
            }

            sequence.push_back(sequence[i] + sequence[i - 1]);
            
            feedback->sequence = sequence;
            feedback->current_number = sequence.back();
            
            goal_handle->publish_feedback(feedback);
            
            RCLCPP_INFO(this->get_logger(), "Publishing feedback: %d", sequence.back());

            std::this_thread::sleep_for(std::chrono::milliseconds(500));
        }

        if (goal_handle->is_canceling()) {
            RCLCPP_INFO(this->get_logger(), "Goal is canceling");
            result->sequence = sequence;
            goal_handle->canceled(result);
            RCLCPP_INFO(this->get_logger(), "Goal was canceled");
            return;
        }

        result->sequence = sequence;
        goal_handle->succeed(result);
        RCLCPP_INFO(this->get_logger(), "Goal succeeded");
    }

    rclcpp_action::Server<Fibonacci>::SharedPtr action_server_;
};
```

## Action Tools and Commands

### Command Line Tools
ROS 2 provides command-line tools for action inspection:

```bash
# List all actions
ros2 action list

# Show action information
ros2 action info /fibonacci

# Send a goal to an action
ros2 action send_goal /fibonacci example_interfaces/action/Fibonacci "{order: 5}"

# Show action type
ros2 action type /fibonacci

# Find actions by type
ros2 action find example_interfaces/action/Fibonacci
```

### Programmatic Action Inspection

```cpp
// Get list of actions
auto action_names_and_types = node->get_action_client_names_and_types();
for (const auto & action : action_names_and_types) {
    RCLCPP_INFO(node->get_logger(), "Action: %s, Type: %s", 
                action.first.c_str(), 
                action.second[0].c_str());
}
```

## Action Performance Considerations

### Threading and Execution
Actions should execute in separate threads to avoid blocking the executor:

```cpp
// Always execute action work in a separate thread
void handle_accepted(const std::shared_ptr<GoalHandleFibonacci> goal_handle)
{
    using namespace std::placeholders;
    // Use std::thread to execute in background
    std::thread{std::bind(&ActionServer::execute, this, _1), goal_handle}.detach();
}
```

### Feedback Frequency
Control feedback frequency to avoid overwhelming the system:

```cpp
void execute(const std::shared_ptr<GoalHandleFibonacci> goal_handle)
{
    // ... initialization code ...

    for (int i = 1; (size_t)i < goal_handle->get_goal()->order; ++i) {
        // ... work ...

        // Only send feedback periodically, not every iteration
        if (i % 5 == 0) {  // Send feedback every 5 iterations
            goal_handle->publish_feedback(feedback);
        }

        // Sleep to control execution rate
        std::this_thread::sleep_for(std::chrono::milliseconds(100));
    }
}
```

## Action Error Handling

### Comprehensive Error Handling

```cpp
#include "rclcpp/rclcpp.hpp"
#include "rclcpp_action/rclcpp_action.hpp"
#include "example_interfaces/action/fibonacci.hpp"

class ErrorHandlingActionServer : public rclcpp::Node
{
public:
    using Fibonacci = example_interfaces::action::Fibonacci;
    using GoalHandleFibonacci = rclcpp_action::ServerGoalHandle<Fibonacci>;

    ErrorHandlingActionServer() : Node("error_handling_action_server")
    {
        this->action_server_ = rclcpp_action::create_server<Fibonacci>(
            this->get_node_base_interface(),
            this->get_node_clock_interface(),
            this->get_node_logging_interface(),
            this->get_node_waitables_interface(),
            "fibonacci",
            [this](const rclcpp_action::GoalUUID & uuid,
                   std::shared_ptr<const Fibonacci::Goal> goal) {
                return this->handle_goal(uuid, goal);
            },
            [this](const std::shared_ptr<GoalHandleFibonacci> goal_handle) {
                return this->handle_cancel(goal_handle);
            },
            [this](const std::shared_ptr<GoalHandleFibonacci> goal_handle) {
                this->handle_accepted(goal_handle);
            });
    }

private:
    rclcpp_action::GoalResponse handle_goal(
        const rclcpp_action::GoalUUID & uuid,
        std::shared_ptr<const Fibonacci::Goal> goal)
    {
        try {
            RCLCPP_INFO(this->get_logger(), "Received goal request with order %d", goal->order);
            
            // Validate goal parameters
            if (goal->order <= 0) {
                RCLCPP_WARN(this->get_logger(), "Invalid goal order: %d", goal->order);
                return rclcpp_action::GoalResponse::REJECT;
            }
            
            if (goal->order > 100) {
                RCLCPP_WARN(this->get_logger(), "Goal order too large: %d", goal->order);
                return rclcpp_action::GoalResponse::REJECT;
            }
            
            return rclcpp_action::GoalResponse::ACCEPT_AND_EXECUTE;
        } catch (const std::exception& e) {
            RCLCPP_ERROR(this->get_logger(), "Exception in handle_goal: %s", e.what());
            return rclcpp_action::GoalResponse::REJECT;
        }
    }

    rclcpp_action::CancelResponse handle_cancel(
        const std::shared_ptr<GoalHandleFibonacci> goal_handle)
    {
        try {
            RCLCPP_INFO(this->get_logger(), "Received request to cancel goal");
            return rclcpp_action::CancelResponse::ACCEPT;
        } catch (const std::exception& e) {
            RCLCPP_ERROR(this->get_logger(), "Exception in handle_cancel: %s", e.what());
            return rclcpp_action::CancelResponse::REJECT;
        }
    }

    void handle_accepted(const std::shared_ptr<GoalHandleFibonacci> goal_handle)
    {
        try {
            using namespace std::placeholders;
            std::thread{std::bind(&ErrorHandlingActionServer::execute, this, _1), goal_handle}.detach();
        } catch (const std::exception& e) {
            RCLCPP_ERROR(this->get_logger(), "Exception in handle_accepted: %s", e.what());
        }
    }

    void execute(const std::shared_ptr<GoalHandleFibonacci> goal_handle)
    {
        try {
            RCLCPP_INFO(this->get_logger(), "Executing goal");

            auto feedback = std::make_shared<Fibonacci::Feedback>();
            auto result = std::make_shared<Fibonacci::Result>();

            // Initialize sequence
            auto sequence = std::vector<int32_t>{0, 1};
            feedback->sequence = sequence;

            goal_handle->publish_feedback(feedback);

            for (int i = 1; (size_t)i < goal_handle->get_goal()->order; ++i) {
                // Check for cancellation
                if (goal_handle->is_canceling()) {
                    RCLCPP_INFO(this->get_logger(), "Goal is canceling");
                    result->sequence = sequence;
                    goal_handle->canceled(result);
                    RCLCPP_INFO(this->get_logger(), "Goal was canceled");
                    return;
                }

                // Calculate next number with error handling
                if (sequence.size() >= 2) {
                    long long next_val = (long long)sequence[i] + sequence[i - 1];
                    
                    // Check for overflow
                    if (next_val > std::numeric_limits<int32_t>::max()) {
                        RCLCPP_ERROR(this->get_logger(), "Overflow detected, aborting");
                        result->sequence = sequence;
                        goal_handle->abort(result);
                        return;
                    }
                    
                    sequence.push_back((int32_t)next_val);
                } else {
                    RCLCPP_ERROR(this->get_logger(), "Invalid sequence state");
                    result->sequence = sequence;
                    goal_handle->abort(result);
                    return;
                }
                
                // Update and publish feedback
                feedback->sequence = sequence;
                feedback->current_number = sequence.back();
                
                goal_handle->publish_feedback(feedback);
                
                RCLCPP_INFO(this->get_logger(), "Publishing feedback: %d", sequence.back());

                // Sleep with interruption handling
                std::this_thread::sleep_for(std::chrono::milliseconds(500));
            }

            // Final cancellation check
            if (goal_handle->is_canceling()) {
                RCLCPP_INFO(this->get_logger(), "Goal is canceling");
                result->sequence = sequence;
                goal_handle->canceled(result);
                RCLCPP_INFO(this->get_logger(), "Goal was canceled");
                return;
            }

            // Complete successfully
            result->sequence = sequence;
            goal_handle->succeed(result);
            RCLCPP_INFO(this->get_logger(), "Goal succeeded");
        } catch (const std::exception& e) {
            RCLCPP_ERROR(this->get_logger(), "Exception in execute: %s", e.what());
            auto result = std::make_shared<Fibonacci::Result>();
            result->sequence = std::vector<int32_t>{};  // Empty on error
            goal_handle->abort(result);
        }
    }

    rclcpp_action::Server<Fibonacci>::SharedPtr action_server_;
};
```

## Action Best Practices

### Design Principles
1. **Use for Long-Running Tasks**: Use actions for operations that take time
2. **Provide Meaningful Feedback**: Send regular updates during execution
3. **Handle Cancellation**: Properly handle cancellation requests
4. **Validate Goals**: Check goal parameters before execution
5. **Error Handling**: Implement proper error handling and reporting

### Performance Considerations
1. **Threading**: Always execute action work in separate threads
2. **Feedback Frequency**: Control feedback rate to avoid system overload
3. **Resource Management**: Properly manage resources during execution
4. **Timeout Handling**: Consider implementing execution timeouts

### Naming Conventions
- Use descriptive names
- Use forward slashes for namespaces: `/robot1/navigation/move_to_pose`
- Use lowercase with underscores: `move_to_pose`
- Be consistent across your system

## Real-World Action Examples

### Navigation Action Example

```cpp
#include "rclcpp/rclcpp.hpp"
#include "rclcpp_action/rclcpp_action.hpp"
#include "nav2_msgs/action/navigate_to_pose.hpp"

class NavigationActionClient : public rclcpp::Node
{
public:
    using NavigateToPose = nav2_msgs::action::NavigateToPose;

    NavigationActionClient() : Node("navigation_action_client")
    {
        this->client_ptr_ = rclcpp_action::create_client<NavigateToPose>(
            this->get_node_base_interface(),
            this->get_node_graph_interface(),
            this->get_node_logging_interface(),
            this->get_node_waitables_interface(),
            "navigate_to_pose");
    }

    void navigate_to_pose(double x, double y, double theta)
    {
        if (!this->client_ptr_->wait_for_action_server(std::chrono::seconds(10))) {
            RCLCPP_ERROR(this->get_logger(), "Action server not available");
            return;
        }

        auto goal_msg = NavigateToPose::Goal();
        goal_msg.pose.header.frame_id = "map";
        goal_msg.pose.pose.position.x = x;
        goal_msg.pose.pose.position.y = y;
        goal_msg.pose.pose.position.z = 0.0;
        
        // Convert theta to quaternion
        double s = sin(theta / 2.0);
        double c = cos(theta / 2.0);
        goal_msg.pose.pose.orientation.x = 0.0;
        goal_msg.pose.pose.orientation.y = 0.0;
        goal_msg.pose.pose.orientation.z = s;
        goal_msg.pose.pose.orientation.w = c;

        auto send_goal_options = rclcpp_action::Client<NavigateToPose>::SendGoalOptions();
        send_goal_options.feedback_callback =
            [this](GoalHandleNavigateToPose::SharedPtr,
                   const std::shared_ptr<const NavigateToPose::Feedback> feedback) {
                RCLCPP_INFO(this->get_logger(),
                           "Distance remaining: %.2f", 
                           feedback->distance_remaining);
            };
        send_goal_options.result_callback =
            [this](const GoalHandleNavigateToPose::WrappedResult & result) {
                switch (result.code) {
                    case rclcpp_action::ResultCode::SUCCEEDED:
                        RCLCPP_INFO(this->get_logger(), "Navigation succeeded");
                        break;
                    case rclcpp_action::ResultCode::CANCELED:
                        RCLCPP_INFO(this->get_logger(), "Navigation was canceled");
                        break;
                    case rclcpp_action::ResultCode::ABORTED:
                        RCLCPP_ERROR(this->get_logger(), "Navigation failed");
                        break;
                }
            };

        this->client_ptr_->async_send_goal(goal_msg, send_goal_options);
    }

private:
    rclcpp_action::Client<NavigateToPose>::SharedPtr client_ptr_;
    using GoalHandleNavigateToPose = rclcpp_action::ClientGoalHandle<NavigateToPose>;
};
```

## Summary

Actions in ROS 2 provide a powerful communication pattern for long-running tasks that require feedback and cancellation capabilities. They are essential for operations like navigation, manipulation, and complex processing tasks. Understanding how to properly implement action servers and clients, handle errors, manage threading, and follow best practices is crucial for developing robust robotic applications. The combination of goals, feedback, and results makes actions ideal for operations that take time to complete and need to communicate their progress to other nodes in the system.

<div class="content-section" style={{padding: '1.5rem', textAlign: 'center', margin: '2rem 0'}}>

### Continue Learning

Explore more about ROS 2 exercises.

<div class="row" style={{marginTop: '1rem', gap: '1rem', justifyContent: 'center'}}>
  <Link to="/module1/ros2-services" className="button button--secondary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: 'transparent', border: '2px solid #00d4ff', color: '#00d4ff', fontWeight: '600', transition: 'all 0.3s ease', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
    ← Previous: ROS 2 Services
  </Link>
  <Link to="/module1/ros2-exercises" className="button button--primary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: '#007bff', border: 'none', color: 'white', fontWeight: '600', transition: 'all 0.3s ease', boxShadow: '0 4px 6px rgba(0,119,255,0.3)', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
    Next: ROS 2 Exercises →
  </Link>
</div>

</div>