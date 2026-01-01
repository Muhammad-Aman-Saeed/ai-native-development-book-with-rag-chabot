---
sidebar_position: 6
title: ROS 2 Services
---

import Link from '@docusaurus/Link';

# ROS 2 Services

<div class="hero hero--primary" style={{background: 'linear-gradient(135deg, #16213e 0%, #0f0f1a 100%)', padding: '3rem 0', margin: '1rem 0', borderRadius: '12px', boxShadow: '0 4px 6px rgba(0,0,0,0.1)'}}>

<div class="container" style={{textAlign: 'center', maxWidth: '1200px', margin: '0 auto', padding: '0 2rem'}}>

<h1 class="hero__title" style={{fontSize: '2.2rem', color: '#00d4ff', marginBottom: '1rem', fontWeight: '600', textShadow: '0 2px 4px rgba(0,0,0,0.3)'}}>
  ROS 2 Services
</h1>

<p class="hero__subtitle" style={{fontSize: '1.4rem', color: '#e6e6e6', maxWidth: '800px', margin: '0 auto 1.5rem', lineHeight: '1.6'}}>
  Understanding services in Robot Operating System 2
</p>

</div>

</div>

## Introduction to ROS 2 Services

Services in ROS 2 provide a request-response communication pattern, where a client sends a request to a service and waits for a response. This synchronous communication model is ideal for operations that require a specific response or acknowledgment, such as configuration changes, data queries, or operations with a clear beginning and end.

## Service Fundamentals

### Request-Response Pattern
The service pattern in ROS 2 follows a request-response model:

- **Service Server**: Provides a service and responds to requests
- **Service Client**: Sends requests to a service and waits for responses
- **Synchronous**: Client waits for response before continuing
- **Typed**: Both request and response have specific types
- **Stateless**: Each request is independent

### Service Characteristics
- **Named**: Each service has a unique name within the system
- **Typed**: Each service has specific request and response message types
- **Synchronous**: Client blocks until response is received
- **Reliable**: Request-response communication is reliable by default

## Service Architecture

### Service Message Types
Services use two message types:
- **Request**: Message sent by the client
- **Response**: Message sent by the server

Common service types include:
- **std_srvs**: Basic services (Empty, SetBool, Trigger, etc.)
- **example_interfaces**: Example service types (AddTwoInts, etc.)
- **Custom services**: User-defined service types

### Service Definition
Services are defined in `.srv` files with the following format:
```
# Request part (before the '---')
string name
int32 age
---
# Response part (after the '---')
bool success
string message
```

## Creating Service Servers

### C++ Service Server Implementation

```cpp
#include "rclcpp/rclcpp.hpp"
#include "example_interfaces/srv/add_two_ints.hpp"

class MinimalService : public rclcpp::Node
{
public:
    MinimalService() : Node("minimal_service")
    {
        // Create service server
        service_ = this->create_service<example_interfaces::srv::AddTwoInts>(
            "add_two_ints",
            [this](
                const example_interfaces::srv::AddTwoInts::Request::SharedPtr request,
                example_interfaces::srv::AddTwoInts::Response::SharedPtr response) {
                response->sum = request->a + request->b;
                RCLCPP_INFO(this->get_logger(), 
                           "Incoming request\na: %ld b: %ld", 
                           request->a, request->b);
                RCLCPP_INFO(this->get_logger(), 
                           "Sending response\n[%ld]", 
                           response->sum);
            });
    }

private:
    rclcpp::Service<example_interfaces::srv::AddTwoInts>::SharedPtr service_;
};
```

### Python Service Server Implementation

```python
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class MinimalService(Node):
    def __init__(self):
        super().__init__('minimal_service')
        self.srv = self.create_service(AddTwoInts, 'add_two_ints', self.add_two_ints_callback)

    def add_two_ints_callback(self, request, response):
        response.sum = request.a + request.b
        self.get_logger().info('Incoming request\na: %d b: %d' % (request.a, request.b))
        self.get_logger().info('Sending response\n[%d]' % response.sum)
        return response
```

## Creating Service Clients

### C++ Service Client Implementation

```cpp
#include "rclcpp/rclcpp.hpp"
#include "example_interfaces/srv/add_two_ints.hpp"

class MinimalClient : public rclcpp::Node
{
public:
    MinimalClient() : Node("minimal_client")
    {
        // Create client
        client_ = this->create_client<example_interfaces::srv::AddTwoInts>("add_two_ints");
        
        // Wait for service to be available
        while (!client_->wait_for_service(std::chrono::seconds(1))) {
            if (!rclcpp::ok()) {
                RCLCPP_ERROR(this->get_logger(), "Interrupted while waiting for the service. Exiting.");
                return;
            }
            RCLCPP_INFO(this->get_logger(), "Service not available, waiting again...");
        }
        
        // Create request
        timer_ = this->create_wall_timer(
            std::chrono::milliseconds(500),
            std::bind(&MinimalClient::timer_callback, this));
    }

private:
    void timer_callback()
    {
        auto request = std::make_shared<example_interfaces::srv::AddTwoInts::Request>();
        request->a = 2;
        request->b = 3;
        
        // Asynchronously call service
        auto future = client_->async_send_request(request);
        
        // Handle response when available
        using ServiceResponseFuture = rclcpp::Client<example_interfaces::srv::AddTwoInts>::SharedFuture;
        auto callback = [this](ServiceResponseFuture future) {
            RCLCPP_INFO(this->get_logger(), "Result of add_two_ints: %ld", future.get()->sum);
        };
        
        future.then(callback);
    }
    
    rclcpp::Client<example_interfaces::srv::AddTwoInts>::SharedPtr client_;
    rclcpp::TimerBase::SharedPtr timer_;
};
```

### Python Service Client Implementation

```python
import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile
from example_interfaces.srv import AddTwoInts

class MinimalClient(Node):
    def __init__(self):
        super().__init__('minimal_client')
        self.cli = self.create_client(AddTwoInts, 'add_two_ints')
        
        # Wait for service to be available
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Service not available, waiting again...')
        
        self.req = AddTwoInts.Request()

    def send_request(self, a, b):
        self.req.a = a
        self.req.b = b
        self.future = self.cli.call_async(self.req)
        rclpy.spin_until_future_complete(self, self.future)
        return self.future.result()

def main(args=None):
    rclpy.init(args=args)
    minimal_client = MinimalClient()
    
    # Send request and get response
    response = minimal_client.send_request(2, 3)
    minimal_client.get_logger().info(
        'Result of add_two_ints: for %d + %d = %d' % 
        (2, 3, response.sum))
    
    minimal_client.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Asynchronous Service Calls

### C++ Asynchronous Client

```cpp
#include "rclcpp/rclcpp.hpp"
#include "example_interfaces/srv/add_two_ints.hpp"

class AsyncClient : public rclcpp::Node
{
public:
    AsyncClient() : Node("async_client")
    {
        client_ = this->create_client<example_interfaces::srv::AddTwoInts>("add_two_ints");
        
        // Wait for service
        while (!client_->wait_for_service(std::chrono::seconds(1))) {
            if (!rclcpp::ok()) {
                return;
            }
        }
        
        // Send multiple requests asynchronously
        send_async_requests();
    }

private:
    void send_async_requests()
    {
        for (int i = 0; i < 5; ++i) {
            auto request = std::make_shared<example_interfaces::srv::AddTwoInts::Request>();
            request->a = i;
            request->b = i * 2;
            
            auto future = client_->async_send_request(request);
            
            using ServiceResponseFuture = rclcpp::Client<example_interfaces::srv::AddTwoInts>::SharedFuture;
            auto callback = [this, i](ServiceResponseFuture future) {
                RCLCPP_INFO(this->get_logger(), 
                           "Request %d: %d + %d = %ld", 
                           i, i, i*2, future.get()->sum);
            };
            
            future.then(callback);
        }
    }
    
    rclcpp::Client<example_interfaces::srv::AddTwoInts>::SharedPtr client_;
};
```

### Python Asynchronous Client

```python
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class AsyncClient(Node):
    def __init__(self):
        super().__init__('async_client')
        self.cli = self.create_client(AddTwoInts, 'add_two_ints')
        
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Service not available, waiting again...')
        
        # Send multiple requests
        self.send_requests()

    def send_requests(self):
        for i in range(5):
            request = AddTwoInts.Request()
            request.a = i
            request.b = i * 2
            
            # Send request asynchronously
            future = self.cli.call_async(request)
            future.add_done_callback(self.create_response_callback(i))

    def create_response_callback(self, request_id):
        def response_callback(future):
            result = future.result()
            self.get_logger().info(
                f'Request {request_id}: {request_id} + {request_id*2} = {result.sum}')
        return response_callback
```

## Custom Service Types

### Creating Custom Services
Custom services are defined in `.srv` files:

```
# In srv/CustomService.srv
# Request part
string name
int32 id
float64 value
---
# Response part
bool success
string message
float64 result
```

### Using Custom Services

```cpp
// C++ usage
#include "my_package/srv/custom_service.hpp"

// Service server
auto service = node->create_service<my_package::srv::CustomService>(
    "custom_service",
    [](const my_package::srv::CustomService::Request::SharedPtr request,
       my_package::srv::CustomService::Response::SharedPtr response) {
        // Process request
        response->success = true;
        response->message = "Processed: " + request->name;
        response->result = request->value * 2.0;
    });

// Service client
auto client = node->create_client<my_package::srv::CustomService>("custom_service");

auto request = std::make_shared<my_package::srv::CustomService::Request>();
request->name = "test";
request->id = 42;
request->value = 3.14;

auto future = client->async_send_request(request);
```

```python
# Python usage
from my_package.srv import CustomService

# Service server
def custom_service_callback(request, response):
    response.success = True
    response.message = f"Processed: {request.name}"
    response.result = request.value * 2.0
    return response

service = node.create_service(CustomService, 'custom_service', custom_service_callback)

# Service client
client = node.create_client(CustomService, 'custom_service')

request = CustomService.Request()
request.name = "test"
request.id = 42
request.value = 3.14

future = client.call_async(request)
```

## Service Quality of Service

### Service QoS Settings
Services have specific QoS settings:

```cpp
#include "rclcpp/rclcpp.hpp"
#include "example_interfaces/srv/add_two_ints.hpp"

class QoSService : public rclcpp::Node
{
public:
    QoSService() : Node("qos_service")
    {
        // Create service with specific QoS
        rclcpp::QoS qos_profile(10);
        qos_profile.reliability(RMW_QOS_POLICY_RELIABILITY_RELIABLE);
        qos_profile.durability(RMW_QOS_POLICY_DURABILITY_VOLATILE);
        
        service_ = this->create_service<example_interfaces::srv::AddTwoInts>(
            "qos_service",
            [this](const example_interfaces::srv::AddTwoInts::Request::SharedPtr request,
                   example_interfaces::srv::AddTwoInts::Response::SharedPtr response) {
                response->sum = request->a + request->b;
            },
            rmw_qos_profile_services_default,  // Use service default QoS
            callback_group_);  // Optional callback group
    }

private:
    rclcpp::Service<example_interfaces::srv::AddTwoInts>::SharedPtr service_;
    rclcpp::CallbackGroup::SharedPtr callback_group_;
};
```

## Service Callback Groups

### Using Callback Groups
Callback groups allow customizing execution:

```cpp
#include "rclcpp/rclcpp.hpp"
#include "example_interfaces/srv/add_two_ints.hpp"

class CallbackGroupService : public rclcpp::Node
{
public:
    CallbackGroupService() : Node("callback_group_service")
    {
        // Create a mutext callback group
        callback_group_ = this->create_callback_group(
            rclcpp::CallbackGroupType::MutuallyExclusive);
        
        // Create service with callback group
        service_ = this->create_service<example_interfaces::srv::AddTwoInts>(
            "exclusive_service",
            [this](const example_interfaces::srv::AddTwoInts::Request::SharedPtr request,
                   example_interfaces::srv::AddTwoInts::Response::SharedPtr response) {
                response->sum = request->a + request->b;
            },
            rmw_qos_profile_services_default,
            callback_group_);
    }

private:
    rclcpp::Service<example_interfaces::srv::AddTwoInts>::SharedPtr service_;
    rclcpp::CallbackGroup::SharedPtr callback_group_;
};
```

## Service Error Handling

### Handling Service Errors

```cpp
#include "rclcpp/rclcpp.hpp"
#include "example_interfaces/srv/add_two_ints.hpp"

class ErrorHandlingService : public rclcpp::Node
{
public:
    ErrorHandlingService() : Node("error_handling_service")
    {
        client_ = this->create_client<example_interfaces::srv::AddTwoInts>("add_two_ints");
        
        // Wait for service with timeout
        if (!client_->wait_for_service(std::chrono::seconds(5))) {
            RCLCPP_ERROR(this->get_logger(), "Service not available");
            return;
        }
        
        // Send request with error handling
        send_request_with_error_handling();
    }

private:
    void send_request_with_error_handling()
    {
        auto request = std::make_shared<example_interfaces::srv::AddTwoInts::Request>();
        request->a = 1;
        request->b = 2;
        
        auto future = client_->async_send_request(request);
        
        using ServiceResponseFuture = rclcpp::Client<example_interfaces::srv::AddTwoInts>::SharedFuture;
        auto callback = [this](ServiceResponseFuture future) {
            try {
                auto result = future.get();
                RCLCPP_INFO(this->get_logger(), "Result: %ld", result->sum);
            } catch (const std::exception& e) {
                RCLCPP_ERROR(this->get_logger(), "Service call failed: %s", e.what());
            }
        };
        
        future.then(callback);
    }
    
    rclcpp::Client<example_interfaces::srv::AddTwoInts>::SharedPtr client_;
};
```

## Service Tools and Commands

### Command Line Tools
ROS 2 provides command-line tools for service inspection:

```bash
# List all services
ros2 service list

# Show service information
ros2 service info /service_name

# Call a service
ros2 service call /add_two_ints example_interfaces/srv/AddTwoInts "{a: 1, b: 2}"

# Show service type
ros2 service type /service_name

# Find services by type
ros2 service find example_interfaces/srv/AddTwoInts
```

### Programmatic Service Inspection

```cpp
// Get list of services
auto service_names_and_types = node->get_service_names_and_types();
for (const auto & service : service_names_and_types) {
    RCLCPP_INFO(node->get_logger(), "Service: %s, Type: %s", 
                service.first.c_str(), 
                service.second[0].c_str());
}
```

## Service Performance Considerations

### Timeout Handling
Set appropriate timeouts for service calls:

```cpp
// C++ timeout handling
auto request = std::make_shared<example_interfaces::srv::AddTwoInts::Request>();
request->a = 1;
request->b = 2;

auto future = client_->async_send_request(request);

// Wait for result with timeout
auto status = future.wait_for(std::chrono::seconds(5));
if (status == std::future_status::ready) {
    auto result = future.get();
    RCLCPP_INFO(this->get_logger(), "Result: %ld", result->sum);
} else {
    RCLCPP_WARN(this->get_logger(), "Service call timed out");
}
```

```python
# Python timeout handling
import rclpy.time

# Set timeout for service call
future = self.cli.call_async(request)
rclpy.spin_until_future_complete(self, future, timeout_sec=5.0)

if future.done():
    result = future.result()
    self.get_logger().info(f'Result: {result.sum}')
else:
    self.get_logger().warn('Service call timed out')
```

### Service Throttling
Control service call frequency:

```cpp
class ThrottledServiceClient : public rclcpp::Node
{
public:
    ThrottledServiceClient() : Node("throttled_client")
    {
        client_ = this->create_client<example_interfaces::srv::AddTwoInts>("add_two_ints");
        
        // Timer for throttled service calls
        timer_ = this->create_wall_timer(
            std::chrono::milliseconds(1000),  // 1 Hz
            std::bind(&ThrottledServiceClient::timer_callback, this));
    }

private:
    void timer_callback()
    {
        if (!client_->service_is_ready()) {
            RCLCPP_WARN(this->get_logger(), "Service not ready");
            return;
        }
        
        auto request = std::make_shared<example_interfaces::srv::AddTwoInts::Request>();
        request->a = count_++;
        request->b = count_ * 2;
        
        auto future = client_->async_send_request(request);
        future.then([this](auto future) {
            RCLCPP_INFO(this->get_logger(), "Result: %ld", future.get()->sum);
        });
    }
    
    rclcpp::Client<example_interfaces::srv::AddTwoInts>::SharedPtr client_;
    rclcpp::TimerBase::SharedPtr timer_;
    int count_ = 0;
};
```

## Service Security

### Secure Services
Services can be secured using DDS security features:

```cpp
// Services inherit security from the underlying DDS implementation
// Security is configured through security configuration files
// Access control and encryption can be applied to services
```

## Service Best Practices

### Design Principles
1. **Use for Synchronous Operations**: Use services for operations that require a response
2. **Keep Requests/Responses Small**: Large messages can impact performance
3. **Handle Timeouts**: Always implement timeout handling
4. **Error Handling**: Implement proper error handling and recovery
5. **Service Availability**: Check if service is available before calling

### Performance Considerations
1. **Avoid Blocking**: Use asynchronous calls when possible
2. **Appropriate Timeouts**: Set realistic timeout values
3. **Connection Management**: Properly manage service connections
4. **Resource Management**: Clean up clients and servers properly

### Naming Conventions
- Use descriptive names
- Use forward slashes for namespaces: `/robot1/control/set_velocity`
- Use lowercase with underscores: `get_robot_state`
- Be consistent across your system

## Advanced Service Patterns

### Service with Feedback
For long-running operations, consider using actions instead of services:

```cpp
// For operations that take a long time, use actions
// Services are better for quick, synchronous operations
```

### Service Composition
Combine multiple services for complex operations:

```cpp
class CompositeService : public rclcpp::Node
{
public:
    CompositeService() : Node("composite_service")
    {
        // Create clients for other services
        service1_client_ = this->create_client<Service1Type>("service1");
        service2_client_ = this->create_client<Service2Type>("service2");
        
        // Create composite service
        composite_service_ = this->create_service<CompositeType>(
            "composite_service",
            std::bind(&CompositeService::composite_callback, this, 
                     std::placeholders::_1, std::placeholders::_2));
    }

private:
    void composite_callback(
        const CompositeType::Request::SharedPtr request,
        const CompositeType::Response::SharedPtr response)
    {
        // Call service 1
        auto req1 = std::make_shared<Service1Type::Request>();
        req1->input = request->input1;
        
        auto future1 = service1_client_->async_send_request(req1);
        
        // When service 1 completes, call service 2
        future1.then([this, request, response](auto future1_result) {
            auto result1 = future1_result.get();
            
            auto req2 = std::make_shared<Service2Type::Request>();
            req2->input = result1->output + request->input2;
            
            auto future2 = service2_client_->async_send_request(req2);
            future2.then([response](auto future2_result) {
                auto result2 = future2_result.get();
                response->final_result = result2->output;
            });
        });
    }
    
    rclcpp::Client<Service1Type>::SharedPtr service1_client_;
    rclcpp::Client<Service2Type>::SharedPtr service2_client_;
    rclcpp::Service<CompositeType>::SharedPtr composite_service_;
};
```

## Summary

Services in ROS 2 provide a powerful request-response communication mechanism that is essential for synchronous operations requiring a specific response. Understanding how to properly implement service servers and clients, handle errors, manage timeouts, and follow best practices is crucial for developing robust robotic applications. The synchronous nature of services makes them ideal for configuration, queries, and operations with clear outcomes, complementing the asynchronous nature of topics.

<div class="content-section" style={{padding: '1.5rem', textAlign: 'center', margin: '2rem 0'}}>

### Continue Learning

Explore more about ROS 2 actions.

<div class="row" style={{marginTop: '1rem', gap: '1rem', justifyContent: 'center'}}>
  <Link to="/module1/ros2-topics" className="button button--secondary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: 'transparent', border: '2px solid #00d4ff', color: '#00d4ff', fontWeight: '600', transition: 'all 0.3s ease', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
    ← Previous: ROS 2 Topics
  </Link>
  <Link to="/module1/ros2-actions" className="button button--primary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: '#007bff', border: 'none', color: 'white', fontWeight: '600', transition: 'all 0.3s ease', boxShadow: '0 4px 6px rgba(0,119,255,0.3)', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
    Next: ROS 2 Actions →
  </Link>
</div>

</div>