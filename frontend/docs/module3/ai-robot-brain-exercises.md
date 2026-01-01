---
sidebar_position: 6
title: AI-Robot Brain Exercises
---

import Link from '@docusaurus/Link';

# AI-Robot Brain Exercises

<div class="hero hero--primary" style={{background: 'linear-gradient(135deg, #16213e 0%, #0f0f1a 100%)', padding: '3rem 0', margin: '1rem 0', borderRadius: '12px', boxShadow: '0 4px 6px rgba(0,0,0,0.1)'}}>

<div class="container" style={{textAlign: 'center', maxWidth: '1200px', margin: '0 auto', padding: '0 2rem'}}>

<h1 class="hero__title" style={{fontSize: '2.2rem', color: '#00d4ff', marginBottom: '1rem', fontWeight: '600', textShadow: '0 2px 4px rgba(0,0,0,0.3)'}}>
  AI-Robot Brain Exercises
</h1>

<p class="hero__subtitle" style={{fontSize: '1.4rem', color: '#e6e6e6', maxWidth: '800px', margin: '0 auto 1.5rem', lineHeight: '1.6'}}>
  Practical exercises for AI-robot brain development
</p>

</div>

</div>

## Exercise 1: Perception Pipeline Implementation

### Objective
Implement a complete perception pipeline that processes sensor data to detect and classify objects in the environment.

### Requirements
1. Create a perception node that subscribes to camera data
2. Implement object detection using a deep learning model
3. Integrate the perception system with ROS/ROS 2
4. Visualize the detection results

### Steps
1. Set up the development environment with Isaac ROS
2. Create a ROS package for perception
3. Implement image preprocessing
4. Integrate a pre-trained object detection model
5. Process detection results and publish them
6. Create a visualization node to display results

### Solution Structure
```
perception_pipeline/
├── src/
│   ├── perception_node.py
│   ├── detection_processor.py
│   └── visualizer.py
├── launch/
│   └── perception_pipeline.launch.py
├── config/
│   └── perception_params.yaml
└── CMakeLists.txt
```

### Perception Node Template
```python
#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from vision_msgs.msg import Detection2DArray
from cv_bridge import CvBridge
import cv2
import numpy as np

class PerceptionNode(Node):
    def __init__(self):
        super().__init__('perception_node')
        
        # Create publisher and subscriber
        self.image_sub = self.create_subscription(
            Image,
            '/camera/image_raw',
            self.image_callback,
            10
        )
        
        self.detection_pub = self.create_publisher(
            Detection2DArray,
            '/detections',
            10
        )
        
        # Initialize OpenCV bridge
        self.cv_bridge = CvBridge()
        
        # Load detection model (using OpenCV DNN as example)
        self.net = cv2.dnn.readNetFromDarknet(
            '/path/to/yolov4.cfg',
            '/path/to/yolov4.weights'
        )
        
        # Get output layer names
        self.layer_names = self.net.getLayerNames()
        self.output_layers = [self.layer_names[i[0] - 1] for i in self.net.getUnconnectedOutLayers()]
        
        self.get_logger().info('Perception node initialized')

    def image_callback(self, msg):
        """Process incoming image and detect objects"""
        try:
            # Convert ROS image to OpenCV format
            cv_image = self.cv_bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
            
            # Perform object detection
            detections = self.detect_objects(cv_image)
            
            # Publish detections
            self.publish_detections(detections, msg.header)
            
        except Exception as e:
            self.get_logger().error(f'Error processing image: {e}')

    def detect_objects(self, image):
        """Detect objects in the image using YOLO"""
        height, width, channels = image.shape
        
        # Create blob from image
        blob = cv2.dnn.blobFromImage(
            image, 
            0.00392, 
            (416, 416), 
            (0, 0, 0), 
            True, 
            crop=False
        )
        
        self.net.setInput(blob)
        outputs = self.net.forward(self.output_layers)
        
        # Process outputs
        boxes = []
        confidences = []
        class_ids = []
        
        for output in outputs:
            for detection in output:
                scores = detection[5:]
                class_id = np.argmax(scores)
                confidence = scores[class_id]
                
                if confidence > 0.5:  # Confidence threshold
                    # Object detected
                    center_x = int(detection[0] * width)
                    center_y = int(detection[1] * height)
                    w = int(detection[2] * width)
                    h = int(detection[3] * height)
                    
                    # Rectangle coordinates
                    x = int(center_x - w / 2)
                    y = int(center_y - h / 2)
                    
                    boxes.append([x, y, w, h])
                    confidences.append(float(confidence))
                    class_ids.append(class_id)
        
        # Apply non-maximum suppression
        indexes = cv2.dnn.NMSBoxes(boxes, confidences, 0.5, 0.4)
        
        # Format detections
        detections = []
        if len(indexes) > 0:
            for i in indexes.flatten():
                x, y, w, h = boxes[i]
                confidence = confidences[i]
                class_id = class_ids[i]
                
                detection = {
                    'bbox': (x, y, w, h),
                    'confidence': confidence,
                    'class_id': class_id
                }
                detections.append(detection)
        
        return detections

    def publish_detections(self, detections, header):
        """Publish detections to ROS topic"""
        detection_msg = Detection2DArray()
        detection_msg.header = header
        
        for detection in detections:
            # Create detection message
            detection_2d = Detection2D()
            detection_2d.bbox.center.x = detection['bbox'][0] + detection['bbox'][2]/2
            detection_2d.bbox.center.y = detection['bbox'][1] + detection['bbox'][3]/2
            detection_2d.bbox.size_x = detection['bbox'][2]
            detection_2d.bbox.size_y = detection['bbox'][3]
            
            # Add results
            result = ObjectHypothesisWithPose()
            result.hypothesis.class_id = str(detection['class_id'])
            result.hypothesis.score = detection['confidence']
            detection_2d.results.append(result)
            
            detection_msg.detections.append(detection_2d)
        
        self.detection_pub.publish(detection_msg)

def main(args=None):
    rclpy.init(args=args)
    perception_node = PerceptionNode()
    
    try:
        rclpy.spin(perception_node)
    except KeyboardInterrupt:
        pass
    finally:
        perception_node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Exercise 2: Path Planning Implementation

### Objective
Implement a path planning algorithm that generates collision-free paths for a mobile robot.

### Requirements
1. Create a grid-based map representation
2. Implement the A* pathfinding algorithm
3. Integrate with ROS navigation stack
4. Visualize the planned path

### Steps
1. Create a map representation
2. Implement the A* algorithm
3. Test with different map configurations
4. Integrate with visualization tools

### A* Implementation Template
```python
#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from nav_msgs.msg import OccupancyGrid, Path
from geometry_msgs.msg import PoseStamped
import numpy as np
import heapq

class PathPlanner(Node):
    def __init__(self):
        super().__init__('path_planner')
        
        # Publishers and subscribers
        self.map_sub = self.create_subscription(
            OccupancyGrid,
            '/map',
            self.map_callback,
            10
        )
        
        self.path_pub = self.create_publisher(
            Path,
            '/path',
            10
        )
        
        self.goal_sub = self.create_subscription(
            PoseStamped,
            '/move_base_simple/goal',
            self.goal_callback,
            10
        )
        
        # Map data
        self.map_data = None
        self.map_resolution = 0.05  # meters per cell
        self.origin = (0, 0)
        
        self.get_logger().info('Path planner initialized')

    def map_callback(self, msg):
        """Callback for receiving map data"""
        self.map_data = {
            'data': np.array(msg.data).reshape(msg.info.height, msg.info.width),
            'origin': (msg.info.origin.position.x, msg.info.origin.position.y),
            'resolution': msg.info.resolution,
            'width': msg.info.width,
            'height': msg.info.height
        }
        self.get_logger().info(f'Map received: {msg.info.width}x{msg.info.height}')

    def goal_callback(self, msg):
        """Callback for receiving navigation goal"""
        if self.map_data is None:
            self.get_logger().warn('Map not received yet, cannot plan to goal')
            return
        
        # Convert goal pose to map coordinates
        goal_x = int((msg.pose.position.x - self.map_data['origin'][0]) / self.map_data['resolution'])
        goal_y = int((msg.pose.position.y - self.map_data['origin'][1]) / self.map_data['resolution'])
        
        # Get current robot position (simplified - in real system, use localization)
        # For this example, we'll assume robot is at center of map
        robot_x = self.map_data['width'] // 2
        robot_y = self.map_data['height'] // 2
        
        # Plan path
        path = self.plan_path((robot_x, robot_y), (goal_x, goal_y))
        
        if path:
            # Convert path to ROS Path message
            ros_path = self.create_path_message(path)
            self.path_pub.publish(ros_path)
            self.get_logger().info(f'Published path with {len(path)} waypoints')
        else:
            self.get_logger().warn('No path found to goal')

    def plan_path(self, start: Tuple[int, int], goal: Tuple[int, int]) -> List[Tuple[int, int]]:
        """Plan path using A* algorithm"""
        if not self.is_valid_cell(start[0], start[1]) or not self.is_valid_cell(goal[0], goal[1]):
            self.get_logger().warn('Start or goal position is invalid')
            return []
        
        # Define possible movements (8 directions)
        movements = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1),           (0, 1),
            (1, -1),  (1, 0),  (1, 1)
        ]
        
        # Initialize open and closed sets
        open_set = []
        heapq.heappush(open_set, (0, start))
        came_from = {}
        g_score = {start: 0}
        f_score = {start: self.heuristic(start, goal)}
        
        while open_set:
            current = heapq.heappop(open_set)[1]
            
            if self.distance(current, goal) <= self.path_tolerance / self.map_data['resolution']:
                # Reconstruct path
                path = []
                while current in came_from:
                    path.append(current)
                    current = came_from[current]
                path.append(start)
                return path[::-1]  # Return reversed path
            
            for dx, dy in movements:
                neighbor = (current[0] + dx, current[1] + dy)
                
                # Check if neighbor is within grid bounds and not an obstacle
                if (0 <= neighbor[0] < self.map_data['width'] and 
                    0 <= neighbor[1] < self.map_data['height'] and 
                    self.is_valid_cell(neighbor[0], neighbor[1])):
                    
                    # Calculate tentative g_score
                    movement_cost = self.get_movement_cost(current, neighbor)
                    tentative_g_score = g_score[current] + movement_cost
                    
                    if neighbor not in g_score or tentative_g_score < g_score[neighbor]:
                        came_from[neighbor] = current
                        g_score[neighbor] = tentative_g_score
                        f_score[neighbor] = tentative_g_score + self.heuristic(neighbor, goal)
                        heapq.heappush(open_set, (f_score[neighbor], neighbor))
        
        return []  # No path found

    def is_valid_cell(self, x: int, y: int) -> bool:
        """Check if cell is valid (not an obstacle)"""
        if not self.map_data:
            return False
        
        # Check bounds
        if x < 0 or x >= self.map_data['width'] or y < 0 or y >= self.map_data['height']:
            return False
        
        # Check if cell is free space (value 0) or unknown (value -1)
        cell_value = self.map_data['data'][y, x]
        return cell_value == 0 or cell_value == -1

    def get_movement_cost(self, from_cell: Tuple[int, int], to_cell: Tuple[int, int]) -> float:
        """Calculate movement cost between adjacent cells"""
        # Diagonal movement costs more than orthogonal
        dx = abs(from_cell[0] - to_cell[0])
        dy = abs(from_cell[1] - to_cell[1])
        
        if dx == 1 and dy == 1:  # Diagonal
            return 1.414  # sqrt(2)
        else:  # Orthogonal
            return 1.0

    def heuristic(self, a: Tuple[int, int], b: Tuple[int, int]) -> float:
        """Heuristic function (Euclidean distance)"""
        return np.sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)

    def distance(self, a: Tuple[int, int], b: Tuple[int, int]) -> float:
        """Calculate Euclidean distance between two points"""
        return np.sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)

    def create_path_message(self, path: List[Tuple[int, int]]) -> Path:
        """Convert path coordinates to ROS Path message"""
        path_msg = Path()
        path_msg.header.stamp = self.get_clock().now().to_msg()
        path_msg.header.frame_id = 'map'
        
        for x, y in path:
            # Convert grid coordinates to world coordinates
            world_x = x * self.map_data['resolution'] + self.map_data['origin'][0]
            world_y = y * self.map_data['resolution'] + self.map_data['origin'][1]
            
            pose = PoseStamped()
            pose.header.stamp = self.get_clock().now().to_msg()
            pose.header.frame_id = 'map'
            pose.pose.position.x = world_x
            pose.pose.position.y = world_y
            pose.pose.position.z = 0.0
            pose.pose.orientation.w = 1.0  # No rotation
            
            path_msg.poses.append(pose)
        
        return path_msg

def main(args=None):
    rclpy.init(args=args)
    path_planner = PathPlanner()
    
    try:
        rclpy.spin(path_planner)
    except KeyboardInterrupt:
        pass
    finally:
        path_planner.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Exercise 3: Control System Implementation

### Objective
Implement a PID controller to track a desired trajectory for a robot joint.

### Requirements
1. Create a PID controller class
2. Implement trajectory tracking
3. Integrate with robot simulation
4. Tune controller parameters

### Steps
1. Implement PID controller class
2. Create trajectory generator
3. Integrate with robot simulation
4. Tune parameters for optimal performance

### PID Controller Template
```python
#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64
from sensor_msgs.msg import JointState
import numpy as np

class PIDController:
    def __init__(self, kp, ki, kd, dt=0.01):
        self.kp = kp  # Proportional gain
        self.ki = ki  # Integral gain
        self.kd = kd  # Derivative gain
        self.dt = dt  # Time step
        
        self.prev_error = 0
        self.integral = 0
    
    def compute(self, setpoint, measured_value):
        error = setpoint - measured_value
        
        # Proportional term
        p_term = self.kp * error
        
        # Integral term
        self.integral += error * self.dt
        i_term = self.ki * self.integral
        
        # Derivative term
        derivative = (error - self.prev_error) / self.dt
        d_term = self.kd * derivative
        
        # Store error for next iteration
        self.prev_error = error
        
        # Compute output
        output = p_term + i_term + d_term
        return output

class JointController(Node):
    def __init__(self):
        super().__init__('joint_controller')
        
        # Publisher and subscriber
        self.joint_command_pub = self.create_publisher(
            Float64,
            '/joint_command',
            10
        )
        
        self.joint_state_sub = self.create_subscription(
            JointState,
            '/joint_states',
            self.joint_state_callback,
            10
        )
        
        # Timer for control loop
        self.control_timer = self.create_timer(0.01, self.control_loop)  # 100 Hz
        
        # Initialize PID controller
        self.pid = PIDController(kp=10.0, ki=0.1, kd=0.01)
        
        # Trajectory parameters
        self.time = 0.0
        self.amplitude = 1.0  # rad
        self.frequency = 0.5  # Hz
        
        # Joint state
        self.current_position = 0.0
        self.current_velocity = 0.0
        
        self.get_logger().info('Joint controller initialized')

    def joint_state_callback(self, msg):
        """Callback for joint state updates"""
        # Find the joint we're controlling (simplified)
        if len(msg.position) > 0:
            self.current_position = msg.position[0]
        if len(msg.velocity) > 0:
            self.current_velocity = msg.velocity[0]

    def control_loop(self):
        """Main control loop"""
        # Generate trajectory (sinusoidal for this example)
        desired_position = self.amplitude * np.sin(2 * np.pi * self.frequency * self.time)
        desired_velocity = self.amplitude * 2 * np.pi * self.frequency * np.cos(2 * np.pi * self.frequency * self.time)
        
        # Compute control command
        control_command = self.pid.compute(desired_position, self.current_position)
        
        # Publish command
        cmd_msg = Float64()
        cmd_msg.data = float(control_command)
        self.joint_command_pub.publish(cmd_msg)
        
        # Update time
        self.time += 0.01
        
        # Log performance
        error = abs(desired_position - self.current_position)
        self.get_logger().debug(f'Time: {self.time:.2f}, Error: {error:.3f}, Command: {control_command:.3f}')

def main(args=None):
    rclpy.init(args=args)
    joint_controller = JointController()
    
    try:
        rclpy.spin(joint_controller)
    except KeyboardInterrupt:
        pass
    finally:
        joint_controller.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Exercise 4: AI-Integrated Robot System

### Objective
Combine perception, planning, and control into a complete AI-robot brain system.

### Requirements
1. Integrate perception, planning, and control modules
2. Implement decision-making logic
3. Create a behavior state machine
4. Test with simulated environment

### Steps
1. Create a main AI-robot brain node
2. Integrate perception, planning, and control
3. Implement behavior state machine
4. Test the complete system

### AI-Robot Brain Template
```python
#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, LaserScan
from geometry_msgs.msg import Twist, PoseStamped
from nav_msgs.msg import Odometry
from vision_msgs.msg import Detection2DArray
from std_msgs.msg import String
import numpy as np
import time

class AI_RobotBrain(Node):
    def __init__(self):
        super().__init__('ai_robot_brain')
        
        # Publishers
        self.cmd_vel_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.goal_pub = self.create_publisher(PoseStamped, '/goal', 10)
        
        # Subscribers
        self.image_sub = self.create_subscription(Image, '/camera/image_raw', self.image_callback, 10)
        self.laser_sub = self.create_subscription(LaserScan, '/scan', self.laser_callback, 10)
        self.odom_sub = self.create_subscription(Odometry, '/odom', self.odom_callback, 10)
        self.detection_sub = self.create_subscription(Detection2DArray, '/detections', self.detection_callback, 10)
        
        # Timer for main loop
        self.main_loop_timer = self.create_timer(0.1, self.main_loop)  # 10 Hz
        
        # Robot state
        self.robot_pose = np.array([0.0, 0.0, 0.0])  # x, y, theta
        self.laser_ranges = []
        self.detections = []
        self.current_behavior = 'explore'  # explore, navigate, avoid, interact
        
        # Perception parameters
        self.object_detected = False
        self.object_distance = float('inf')
        self.object_angle = 0.0
        
        # Navigation parameters
        self.goal_reached = True
        self.current_goal = None
        
        self.get_logger().info('AI Robot Brain initialized')

    def image_callback(self, msg):
        """Process camera data"""
        # In a real implementation, this would interface with perception module
        pass

    def laser_callback(self, msg):
        """Process laser scan data"""
        self.laser_ranges = np.array(msg.ranges)
        
        # Check for obstacles
        if len(self.laser_ranges) > 0:
            min_distance = np.min(self.laser_ranges[np.isfinite(self.laser_ranges)])
            if min_distance < 0.5:  # 0.5m threshold
                self.current_behavior = 'avoid'

    def odom_callback(self, msg):
        """Update robot pose from odometry"""
        self.robot_pose[0] = msg.pose.pose.position.x
        self.robot_pose[1] = msg.pose.pose.position.y
        
        # Convert quaternion to euler
        quat = msg.pose.pose.orientation
        siny_cosp = 2 * (quat.w * quat.z + quat.x * quat.y)
        cosy_cosp = 1 - 2 * (quat.y * quat.y + quat.z * quat.z)
        self.robot_pose[2] = np.arctan2(siny_cosp, cosy_cosp)

    def detection_callback(self, msg):
        """Process object detections"""
        self.detections = msg.detections
        
        if len(self.detections) > 0:
            # Simple logic: if we detect an object, set behavior to interact
            self.object_detected = True
            self.current_behavior = 'interact'
        else:
            self.object_detected = False

    def main_loop(self):
        """Main AI decision-making loop"""
        # Update behavior based on current state
        self.update_behavior()
        
        # Execute current behavior
        cmd_vel = Twist()
        
        if self.current_behavior == 'explore':
            cmd_vel = self.explore_behavior()
        elif self.current_behavior == 'navigate':
            cmd_vel = self.navigate_behavior()
        elif self.current_behavior == 'avoid':
            cmd_vel = self.avoid_behavior()
        elif self.current_behavior == 'interact':
            cmd_vel = self.interact_behavior()
        
        # Publish command
        self.cmd_vel_pub.publish(cmd_vel)

    def update_behavior(self):
        """Update robot behavior based on sensor data"""
        # Reset behavior if we were avoiding obstacles and now clear
        if self.current_behavior == 'avoid':
            if len(self.laser_ranges) > 0:
                min_distance = np.min(self.laser_ranges[np.isfinite(self.laser_ranges)])
                if min_distance > 1.0:  # Clear to move
                    self.current_behavior = 'explore'
        
        # If we're exploring and detect an object, switch to interact
        if self.current_behavior == 'explore' and self.object_detected:
            self.current_behavior = 'interact'

    def explore_behavior(self):
        """Simple exploration behavior"""
        cmd_vel = Twist()
        cmd_vel.linear.x = 0.2  # Move forward slowly
        cmd_vel.angular.z = 0.0  # No rotation
        return cmd_vel

    def navigate_behavior(self):
        """Navigation behavior (simplified)"""
        cmd_vel = Twist()
        
        if self.current_goal is not None:
            # Calculate direction to goal
            dx = self.current_goal.pose.position.x - self.robot_pose[0]
            dy = self.current_goal.pose.position.y - self.robot_pose[1]
            
            distance_to_goal = np.sqrt(dx**2 + dy**2)
            
            if distance_to_goal > 0.2:  # 20cm threshold
                # Move toward goal
                cmd_vel.linear.x = min(0.3, distance_to_goal)  # Scale speed with distance
                cmd_vel.angular.z = np.arctan2(dy, dx) - self.robot_pose[2]  # Turn toward goal
            else:
                self.goal_reached = True
        else:
            # No goal, explore
            cmd_vel.linear.x = 0.1
            cmd_vel.angular.z = 0.0
        
        return cmd_vel

    def avoid_behavior(self):
        """Obstacle avoidance behavior"""
        cmd_vel = Twist()
        
        # Simple wall-following behavior
        if len(self.laser_ranges) > 0:
            # Check front, left, and right ranges
            front_idx = len(self.laser_ranges) // 2
            left_idx = len(self.laser_ranges) * 3 // 4
            right_idx = len(self.laser_ranges) // 4
            
            front_dist = self.laser_ranges[front_idx] if np.isfinite(self.laser_ranges[front_idx]) else float('inf')
            left_dist = self.laser_ranges[left_idx] if np.isfinite(self.laser_ranges[left_idx]) else float('inf')
            right_dist = self.laser_ranges[right_idx] if np.isfinite(self.laser_ranges[right_idx]) else float('inf')
            
            if front_dist < 0.5:  # Obstacle in front
                # Turn away from obstacle
                if left_dist > right_dist:
                    cmd_vel.angular.z = 0.5  # Turn left
                else:
                    cmd_vel.angular.z = -0.5  # Turn right
            else:
                cmd_vel.linear.x = 0.2  # Move forward
        
        return cmd_vel

    def interact_behavior(self):
        """Object interaction behavior"""
        cmd_vel = Twist()
        
        # For this example, just stop and look around
        cmd_vel.linear.x = 0.0
        cmd_vel.angular.z = 0.2  # Slow rotation to look at object
        
        # After some time, return to exploration
        time.sleep(0.1)  # Small delay
        
        # Reset to explore after interaction
        self.current_behavior = 'explore'
        
        return cmd_vel

def main(args=None):
    rclpy.init(args=args)
    ai_robot_brain = AI_RobotBrain()
    
    try:
        rclpy.spin(ai_robot_brain)
    except KeyboardInterrupt:
        pass
    finally:
        ai_robot_brain.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Exercise 5: NVIDIA Isaac™ Integration

### Objective
Integrate your AI-robot brain with NVIDIA Isaac™ packages for enhanced performance.

### Requirements
1. Use Isaac ROS packages for perception
2. Implement GPU-accelerated processing
3. Integrate with Isaac Sim for testing
4. Optimize for NVIDIA hardware

### Steps
1. Install Isaac ROS packages
2. Integrate with perception pipeline
3. Use GPU acceleration where possible
4. Test in Isaac Sim

### Isaac ROS Integration Template
```python
#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from vision_msgs.msg import Detection2DArray
from cv_bridge import CvBridge
import numpy as np

# Import Isaac ROS packages if available
try:
    import nvidia.rs.core as rs
    from nvidia.rs.gxf import Message
    print("Isaac ROS packages available")
    ISAAC_ROS_AVAILABLE = True
except ImportError:
    print("Isaac ROS packages not available, using standard ROS")
    ISAAC_ROS_AVAILABLE = False

class IsaacPerceptionNode(Node):
    def __init__(self):
        super().__init__('isaac_perception_node')
        
        # Create publisher and subscriber
        self.image_sub = self.create_subscription(
            Image,
            '/camera/image_raw',
            self.image_callback,
            10
        )
        
        self.detection_pub = self.create_publisher(
            Detection2DArray,
            '/isaac_detections',
            10
        )
        
        # Initialize OpenCV bridge
        self.cv_bridge = CvBridge()
        
        # Initialize Isaac components if available
        if ISAAC_ROS_AVAILABLE:
            self.setup_isaac_components()
        else:
            self.get_logger().warn('Isaac ROS packages not available, using standard processing')
        
        self.get_logger().info('Isaac Perception Node initialized')

    def setup_isaac_components(self):
        """Setup Isaac-specific components"""
        # This would include setting up Isaac ROS DNN inference,
        # Isaac ROS image format converters, etc.
        self.get_logger().info('Isaac components initialized')

    def image_callback(self, msg):
        """Process incoming image using Isaac components if available"""
        try:
            if ISAAC_ROS_AVAILABLE:
                # Use Isaac-optimized processing
                detections = self.isaac_process_image(msg)
            else:
                # Fallback to standard processing
                detections = self.standard_process_image(msg)
            
            # Publish detections
            self.publish_detections(detections, msg.header)
            
        except Exception as e:
            self.get_logger().error(f'Error processing image: {e}')

    def standard_process_image(self, msg):
        """Standard image processing (fallback)"""
        # Convert ROS image to OpenCV format
        cv_image = self.cv_bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        
        # Perform simple processing (in a real system, this would be more complex)
        # For example, simple color-based object detection
        hsv = cv2.cvtColor(cv_image, cv2.COLOR_BGR2HSV)
        
        # Define range for red color (example)
        lower_red = np.array([0, 50, 50])
        upper_red = np.array([10, 255, 255])
        
        mask1 = cv2.inRange(hsv, lower_red, upper_red)
        
        lower_red = np.array([170, 50, 50])
        upper_red = np.array([180, 255, 255])
        mask2 = cv2.inRange(hsv, lower_red, upper_red)
        
        mask = mask1 + mask2
        
        # Find contours
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        detections = []
        for contour in contours:
            if cv2.contourArea(contour) > 100:  # Filter small contours
                x, y, w, h = cv2.boundingRect(contour)
                detection = {
                    'bbox': (x, y, w, h),
                    'confidence': 0.8,  # Fixed confidence for example
                    'class_id': 0,  # Red object class
                    'class_name': 'red_object'
                }
                detections.append(detection)
        
        return detections

    def isaac_process_image(self, msg):
        """Isaac-optimized image processing"""
        # This would use Isaac ROS packages for GPU-accelerated processing
        # For example, using Isaac ROS DNN inference
        self.get_logger().info('Using Isaac-optimized processing')
        
        # Placeholder for Isaac processing
        # In a real implementation, this would use Isaac ROS packages
        return self.standard_process_image(msg)

    def publish_detections(self, detections, header):
        """Publish detections to ROS topic"""
        detection_msg = Detection2DArray()
        detection_msg.header = header
        
        for detection in detections:
            # Create detection message
            detection_2d = Detection2D()
            detection_2d.bbox.center.x = detection['bbox'][0] + detection['bbox'][2]/2
            detection_2d.bbox.center.y = detection['bbox'][1] + detection['bbox'][3]/2
            detection_2d.bbox.size_x = detection['bbox'][2]
            detection_2d.bbox.size_y = detection['bbox'][3]
            
            # Add results
            result = ObjectHypothesisWithPose()
            result.hypothesis.class_id = str(detection['class_id'])
            result.hypothesis.score = detection['confidence']
            detection_2d.results.append(result)
            
            detection_msg.detections.append(detection_2d)
        
        self.detection_pub.publish(detection_msg)

def main(args=None):
    rclpy.init(args=args)
    perception_node = IsaacPerceptionNode()
    
    try:
        rclpy.spin(perception_node)
    except KeyboardInterrupt:
        pass
    finally:
        perception_node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Assessment Criteria

### For Each Exercise:
- **Functionality (40%)**: Does the system work as expected?
- **Code Quality (25%)**: Is the code well-structured and documented?
- **Integration (20%)**: How well do components work together?
- **Innovation (15%)**: Are there creative solutions or improvements?

## Additional Resources

1. [ROS Navigation Tutorials](http://wiki.ros.org/navigation/Tutorials)
2. [OpenCV Documentation](https://docs.opencv.org/)
3. [NVIDIA Isaac™ Documentation](https://developer.nvidia.com/isaac-ros-gems)
4. [Robot Operating System (ROS) Documentation](https://docs.ros.org/)

## Troubleshooting Tips

1. **Perception Issues**: Check camera calibration and lighting conditions
2. **Planning Problems**: Verify map accuracy and obstacle detection
3. **Control Instability**: Retune PID parameters or check sensor noise
4. **Integration Failures**: Ensure proper message types and frame conventions

<div class="content-section" style={{padding: '1.5rem', textAlign: 'center', margin: '2rem 0'}}>

### Continue Learning

Explore the next module.

<div class="row" style={{marginTop: '1rem', gap: '1rem', justifyContent: 'center'}}>
  <Link to="/module3/control-systems" className="button button--secondary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: 'transparent', border: '2px solid #00d4ff', color: '#00d4ff', fontWeight: '600', transition: 'all 0.3s ease', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
    ← Previous: Control Systems
  </Link>
  <Link to="/module4/vla-intro" className="button button--primary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: '#007bff', border: 'none', color: 'white', fontWeight: '600', transition: 'all 0.3s ease', boxShadow: '0 4px 6px rgba(0,119,255,0.3)', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
    Next: Module 4 - Vision-Language-Action →
  </Link>
</div>

</div>