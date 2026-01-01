---
sidebar_position: 7
title: VLA Exercises
---

# Vision-Language-Action (VLA) Exercises

## Exercise 1: Vision System Implementation

### Objective
Implement a vision system that can detect objects and understand spatial relationships for VLA applications.

### Requirements
1. Create a vision pipeline that processes camera input
2. Implement object detection with bounding boxes
3. Add spatial relationship detection between objects
4. Integrate with ROS/ROS2 for robotics applications

### Steps
1. Set up the development environment with required dependencies
2. Create a ROS package for the vision system
3. Implement object detection using a pre-trained model
4. Add spatial relationship computation
5. Test with sample images and video streams

### Solution Structure
```
vla_vision_system/
├── src/
│   ├── vision_node.py
│   ├── object_detector.py
│   ├── spatial_analyzer.py
│   └── utils.py
├── launch/
│   └── vision_system.launch.py
├── config/
│   └── vision_params.yaml
├── models/
│   └── yolov5s.pt  # Example model
└── CMakeLists.txt
```

### Vision Node Template
```python
#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from vision_msgs.msg import Detection2DArray, Detection2D
from geometry_msgs.msg import Point
from cv_bridge import CvBridge
import cv2
import torch
import numpy as np

class VisionSystemNode(Node):
    def __init__(self):
        super().__init__('vla_vision_node')
        
        # Create publisher and subscriber
        self.image_sub = self.create_subscription(Image, '/camera/image_raw', self.image_callback, 10)
        self.detection_pub = self.create_publisher(Detection2DArray, '/vla_detections', 10)
        
        # Initialize OpenCV bridge
        self.cv_bridge = CvBridge()
        
        # Load object detection model (using YOLOv5 as example)
        self.model = torch.hub.load('ultralytics/yolov5', 'yolov5s', pretrained=True)
        self.model.eval()
        
        # Spatial relationship analyzer
        self.spatial_analyzer = SpatialRelationshipAnalyzer()
        
        self.get_logger().info('VLA Vision System initialized')

    def image_callback(self, msg):
        """Process incoming image and detect objects with spatial relationships"""
        try:
            # Convert ROS image to OpenCV format
            cv_image = self.cv_bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
            
            # Perform object detection
            results = self.model(cv_image)
            detections = results.pandas().xyxy[0].to_dict(orient='records')
            
            # Process detections and compute spatial relationships
            processed_detections = self.process_detections(detections, cv_image.shape)
            spatial_relationships = self.spatial_analyzer.analyze(processed_detections)
            
            # Publish detections
            self.publish_detections(processed_detections, spatial_relationships, msg.header)
            
        except Exception as e:
            self.get_logger().error(f'Error processing image: {e}')

    def process_detections(self, detections, image_shape):
        """Process raw detections and add additional information"""
        height, width = image_shape[:2]
        processed = []
        
        for detection in detections:
            # Convert to normalized coordinates
            x1, y1, x2, y2 = detection['xmin'], detection['ymin'], detection['xmax'], detection['ymax']
            
            # Create detection object
            det_obj = {
                'class_name': detection['name'],
                'confidence': detection['confidence'],
                'bbox': {
                    'x': int(x1),
                    'y': int(y1),
                    'width': int(x2 - x1),
                    'height': int(y2 - y1)
                },
                'center': {
                    'x': int((x1 + x2) / 2),
                    'y': int((y1 + y2) / 2)
                }
            }
            
            processed.append(det_obj)
        
        return processed

    def publish_detections(self, detections, spatial_relationships, header):
        """Publish detections to ROS topic"""
        detection_msg = Detection2DArray()
        detection_msg.header = header
        
        for detection in detections:
            # Create detection message
            detection_2d = Detection2D()
            detection_2d.bbox.center.x = detection['bbox']['x'] + detection['bbox']['width'] / 2
            detection_2d.bbox.center.y = detection['bbox']['y'] + detection['bbox']['height'] / 2
            detection_2d.bbox.size_x = detection['bbox']['width']
            detection_2d.bbox.size_y = detection['bbox']['height']
            
            # Add results
            result = ObjectHypothesisWithPose()
            result.hypothesis.class_id = detection['class_name']
            result.hypothesis.score = detection['confidence']
            detection_2d.results.append(result)
            
            detection_msg.detections.append(detection_2d)
        
        self.detection_pub.publish(detection_msg)

class SpatialRelationshipAnalyzer:
    def __init__(self):
        # Define spatial relationship thresholds
        self.distance_threshold = 100  # pixels
        self.angle_threshold = 30  # degrees
    
    def analyze(self, detections):
        """Analyze spatial relationships between detected objects"""
        relationships = []
        
        for i, obj1 in enumerate(detections):
            for j, obj2 in enumerate(detections):
                if i != j:
                    # Calculate spatial relationship
                    rel = self.compute_relationship(obj1, obj2)
                    if rel:
                        relationships.append(rel)
        
        return relationships
    
    def compute_relationship(self, obj1, obj2):
        """Compute spatial relationship between two objects"""
        # Calculate center points
        c1 = obj1['center']
        c2 = obj2['center']
        
        # Calculate vector from obj1 to obj2
        dx = c2['x'] - c1['x']
        dy = c2['y'] - c1['y']
        
        # Calculate distance
        distance = np.sqrt(dx**2 + dy**2)
        
        # Calculate angle (in degrees)
        angle = np.degrees(np.arctan2(dy, dx))
        
        # Determine spatial relationship based on angle
        if -45 <= angle < 45:
            direction = "right"
        elif 45 <= angle < 135:
            direction = "below"
        elif -135 <= angle < -45:
            direction = "above"
        else:
            direction = "left"
        
        relationship = {
            'subject': obj1['class_name'],
            'relationship': direction,
            'object': obj2['class_name'],
            'distance': distance,
            'angle': angle
        }
        
        return relationship

def main(args=None):
    rclpy.init(args=args)
    vision_node = VisionSystemNode()
    
    try:
        rclpy.spin(vision_node)
    except KeyboardInterrupt:
        pass
    finally:
        vision_node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Exercise 2: Language Understanding System

### Objective
Implement a language understanding system that can parse natural language commands and ground them in visual context.

### Requirements
1. Create a natural language parser for robot commands
2. Implement reference resolution to link language to visual objects
3. Add spatial language understanding
4. Integrate with ROS/ROS2 for robotics applications

### Steps
1. Set up NLP dependencies (spaCy, transformers)
2. Create language processing pipeline
3. Implement command parsing and intent recognition
4. Add visual grounding capabilities
5. Test with various natural language commands

### Language Understanding Node Template
```python
#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import Pose
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import spacy
from transformers import pipeline
import json

class LanguageUnderstandingNode(Node):
    def __init__(self):
        super().__init__('vla_language_node')
        
        # Publishers and subscribers
        self.command_sub = self.create_subscription(String, '/vla_commands', self.command_callback, 10)
        self.intent_pub = self.create_publisher(String, '/vla_intents', 10)
        
        # Initialize NLP components
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            self.get_logger().error("Please install spaCy English model: python -m spacy download en_core_web_sm")
            self.nlp = None
        
        # Initialize transformer pipeline for intent classification
        self.intent_classifier = pipeline(
            "text-classification",
            model="microsoft/DialoGPT-medium"  # Example model, replace with appropriate one
        )
        
        # Initialize OpenCV bridge for visual context
        self.cv_bridge = CvBridge()
        
        # Store visual context
        self.visual_context = {}
        
        self.get_logger().info('VLA Language Understanding System initialized')

    def command_callback(self, msg):
        """Process incoming natural language command"""
        command = msg.data
        self.get_logger().info(f'Received command: {command}')
        
        # Parse command
        parsed_command = self.parse_command(command)
        
        # Ground in visual context
        grounded_command = self.ground_in_visual_context(parsed_command)
        
        # Publish intent
        intent_msg = String()
        intent_msg.data = json.dumps(grounded_command)
        self.intent_pub.publish(intent_msg)
        
        self.get_logger().info(f'Processed command: {grounded_command}')

    def parse_command(self, command):
        """Parse natural language command to extract components"""
        if not self.nlp:
            return {"error": "spaCy model not loaded"}
        
        doc = self.nlp(command)
        
        # Extract action (verb)
        action = None
        for token in doc:
            if token.pos_ == "VERB":
                action = {
                    'text': token.text,
                    'lemma': token.lemma_,
                    'pos': token.pos_
                }
                break
        
        # Extract objects and their attributes
        objects = []
        for token in doc:
            if token.pos_ in ["NOUN", "PROPN"]:
                obj_info = {
                    'text': token.text,
                    'lemma': token.lemma_,
                    'pos': token.pos_,
                    'attributes': []
                }
                
                # Get attributes (adjectives, determiners)
                for child in token.children:
                    if child.pos_ in ["ADJ", "DET"]:
                        obj_info["attributes"].append(child.text)
                
                objects.append(obj_info)
        
        # Extract spatial relations
        spatial_relations = []
        for token in doc:
            if token.pos_ == "ADP":  # Preposition
                # Prepositional phrases often indicate spatial relations
                relation = {
                    'relation': token.text,
                    'object': token.head.text if token.head else None
                }
                spatial_relations.append(relation)
        
        return {
            'action': action,
            'objects': objects,
            'spatial_relations': spatial_relations,
            'original_command': command
        }

    def ground_in_visual_context(self, parsed_command):
        """Ground linguistic elements in visual context"""
        grounded_result = {
            'command': parsed_command,
            'grounded_objects': [],
            'spatial_constraints': []
        }
        
        # Ground object references
        if 'objects' in parsed_command:
            for obj in parsed_command['objects']:
                # Find corresponding object in visual context
                visual_obj = self.find_visual_object(obj['text'])
                if visual_obj:
                    grounded_result['grounded_objects'].append({
                        'linguistic_ref': obj,
                        'visual_ref': visual_obj
                    })
        
        # Ground spatial relations
        if 'spatial_relations' in parsed_command:
            for rel in parsed_command['spatial_relations']:
                # Process spatial grounding
                spatial_grounding = self.process_spatial_grounding(rel)
                if spatial_grounding:
                    grounded_result['spatial_constraints'].append(spatial_grounding)
        
        return grounded_result

    def find_visual_object(self, object_name):
        """Find visual object corresponding to linguistic reference"""
        # This would interface with the vision system
        # For this example, we'll return a mock object
        # In a real implementation, this would query the vision system
        mock_objects = {
            'cup': {'name': 'red cup', 'pose': [1.0, 2.0, 0.0], 'type': 'graspable'},
            'book': {'name': 'blue book', 'pose': [1.5, 2.5, 0.0], 'type': 'graspable'},
            'table': {'name': 'wooden table', 'pose': [0.0, 0.0, 0.0], 'type': 'surface'}
        }
        
        for name, obj in mock_objects.items():
            if name in object_name.lower():
                return obj
        
        return None

    def process_spatial_grounding(self, relation):
        """Process spatial relation grounding"""
        # This would implement spatial relation grounding
        # For this example, we'll return a mock spatial constraint
        return {
            'relation': relation['relation'],
            'reference_object': relation.get('object'),
            'constraint_type': 'relative_position'
        }

def main(args=None):
    rclpy.init(args=args)
    language_node = LanguageUnderstandingNode()
    
    try:
        rclpy.spin(language_node)
    except KeyboardInterrupt:
        pass
    finally:
        language_node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Exercise 3: Action Planning System

### Objective
Implement an action planning system that generates executable robot actions from language commands and visual context.

### Requirements
1. Create a task planner that decomposes high-level commands
2. Implement motion planning for navigation and manipulation
3. Add execution monitoring and error handling
4. Integrate with ROS/ROS2 for robotics applications

### Steps
1. Define action library with primitive actions
2. Create task planning algorithm
3. Implement motion planning for actions
4. Add execution monitoring
5. Test with various command scenarios

### Action Planning Node Template
```python
#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import Pose, Point
from action_msgs.msg import GoalStatus
from moveit_msgs.action import MoveGroup
from rclpy.action import ActionClient
import json
import numpy as np

class ActionPlanningNode(Node):
    def __init__(self):
        super().__init__('vla_action_planning_node')
        
        # Publishers and subscribers
        self.intent_sub = self.create_subscription(String, '/vla_intents', self.intent_callback, 10)
        self.action_pub = self.create_publisher(String, '/vla_actions', 10)
        
        # Initialize action library
        self.action_library = self.initialize_action_library()
        
        # Initialize planners
        self.task_planner = TaskPlanner()
        self.motion_planner = MotionPlanner()
        
        # Initialize execution monitor
        self.execution_monitor = ExecutionMonitor()
        
        self.get_logger().info('VLA Action Planning System initialized')

    def intent_callback(self, msg):
        """Process incoming intent and generate action plan"""
        try:
            intent_data = json.loads(msg.data)
            command = intent_data.get('command', {})
            grounded_objects = intent_data.get('grounded_objects', [])
            
            # Plan actions based on intent
            action_plan = self.plan_actions(command, grounded_objects)
            
            # Publish action plan
            action_msg = String()
            action_msg.data = json.dumps(action_plan)
            self.action_pub.publish(action_msg)
            
            self.get_logger().info(f'Generated action plan: {action_plan}')
            
        except Exception as e:
            self.get_logger().error(f'Error processing intent: {e}')

    def plan_actions(self, command, grounded_objects):
        """Plan actions based on command and grounded objects"""
        # Extract command components
        action_verb = command.get('action', {}).get('lemma', '')
        objects = command.get('objects', [])
        
        # Generate action plan
        action_plan = []
        
        if action_verb in ['go', 'move', 'navigate']:
            # Navigation action
            target_location = self.extract_target_location(command, grounded_objects)
            if target_location:
                action_plan.append({
                    'action_type': 'navigation',
                    'action': 'move_to',
                    'target': target_location['visual_ref']['pose'],
                    'description': f'Move to {target_location["visual_ref"]["name"]}'
                })
        
        elif action_verb in ['pick', 'grasp', 'take', 'get']:
            # Manipulation action - pick up
            target_object = self.extract_target_object(objects, grounded_objects)
            if target_object:
                # First navigate to object if needed
                if not self.is_within_reach(target_object['visual_ref']):
                    approach_pose = self.calculate_approach_pose(target_object['visual_ref'])
                    action_plan.append({
                        'action_type': 'navigation',
                        'action': 'move_to',
                        'target': approach_pose,
                        'description': f'Move to approach {target_object["visual_ref"]["name"]}'
                    })
                
                # Then grasp the object
                action_plan.append({
                    'action_type': 'manipulation',
                    'action': 'grasp',
                    'target': target_object['visual_ref'],
                    'description': f'Grasp {target_object["visual_ref"]["name"]}'
                })
        
        elif action_verb in ['place', 'put', 'set']:
            # Manipulation action - place
            target_object = self.extract_target_object(objects, grounded_objects)
            spatial_rel = command.get('spatial_relations', [{}])[0] if command.get('spatial_relations') else {}
            
            if target_object and spatial_rel:
                # Find target location based on spatial relation
                target_location = self.find_spatial_target(spatial_rel, grounded_objects)
                if target_location:
                    action_plan.append({
                        'action_type': 'manipulation',
                        'action': 'place',
                        'target_object': target_object['visual_ref'],
                        'target_location': target_location['visual_ref'],
                        'description': f'Place {target_object["visual_ref"]["name"]} {spatial_rel["relation"]} {target_location["visual_ref"]["name"]}'
                    })
        
        return action_plan

    def extract_target_location(self, command, grounded_objects):
        """Extract target location from command and grounded objects"""
        objects = command.get('objects', [])
        for obj in objects:
            for grounded_obj in grounded_objects:
                if obj['text'].lower() in grounded_obj['visual_ref']['name'].lower():
                    return grounded_obj
        return None

    def extract_target_object(self, objects, grounded_objects):
        """Extract target object from command and grounded objects"""
        for obj in objects:
            for grounded_obj in grounded_objects:
                if obj['text'].lower() in grounded_obj['visual_ref']['name'].lower():
                    return grounded_obj
        return None

    def find_spatial_target(self, spatial_rel, grounded_objects):
        """Find target for spatial relation"""
        for grounded_obj in grounded_objects:
            if spatial_rel['object'] and spatial_rel['object'].lower() in grounded_obj['visual_ref']['name'].lower():
                return grounded_obj
        return None

    def is_within_reach(self, obj):
        """Check if object is within robot's reach"""
        # Simplified reachability check
        # In a real system, this would check robot kinematics
        return True  # Placeholder

    def calculate_approach_pose(self, obj):
        """Calculate approach pose for object"""
        obj_pose = obj['pose']
        # Simple approach: move 0.5m in front of object
        approach_pose = obj_pose.copy()
        approach_pose[0] -= 0.5  # Move back 0.5m
        return approach_pose

    def initialize_action_library(self):
        """Initialize the action library with primitive actions"""
        return {
            'move_to': {
                'name': 'move_to',
                'parameters': ['location'],
                'preconditions': ['robot_mobile', 'path_clear'],
                'effects': ['robot_at_location'],
                'cost': 1.0
            },
            'grasp': {
                'name': 'grasp',
                'parameters': ['object'],
                'preconditions': ['object_reachable', 'gripper_free', 'object_stable'],
                'effects': ['object_grasped'],
                'cost': 2.0
            },
            'place': {
                'name': 'place',
                'parameters': ['object', 'location'],
                'preconditions': ['object_grasped', 'location_reachable', 'location_free'],
                'effects': ['object_placed', 'gripper_free'],
                'cost': 2.0
            },
            'point_to': {
                'name': 'point_to',
                'parameters': ['target'],
                'preconditions': ['target_visible', 'arm_free'],
                'effects': ['target_pointed'],
                'cost': 0.5
            }
        }

class TaskPlanner:
    def __init__(self):
        pass
    
    def plan(self, goals, constraints):
        """Plan high-level tasks to achieve goals"""
        # This would implement a task planning algorithm
        # For this example, we'll return a simple sequence
        return []

class MotionPlanner:
    def __init__(self):
        pass
    
    def plan(self, task, constraints):
        """Plan low-level motions for task"""
        # This would interface with motion planning libraries like MoveIt
        # For this example, we'll return a simple motion plan
        return {
            'waypoints': [task.get('target', [0, 0, 0])],
            'trajectory': None  # Would be computed by motion planner
        }

class ExecutionMonitor:
    def __init__(self):
        pass
    
    def monitor(self, action_result):
        """Monitor action execution"""
        # This would monitor action execution and detect failures
        return {
            'success': True,
            'execution_time': 0.0,
            'feedback': []
        }

def main(args=None):
    rclpy.init(args=args)
    action_planner = ActionPlanningNode()
    
    try:
        rclpy.spin(action_planner)
    except KeyboardInterrupt:
        pass
    finally:
        action_planner.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Exercise 4: VLA System Integration

### Objective
Integrate vision, language, and action systems into a complete VLA pipeline.

### Requirements
1. Create a main VLA system node that coordinates all components
2. Implement message passing between components
3. Add system state management
4. Create a simple user interface for testing

### Steps
1. Create the main VLA system node
2. Integrate vision, language, and action components
3. Implement state management
4. Add user interface for command input
5. Test the complete system

### VLA System Integration Template
```python
#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from sensor_msgs.msg import Image
from geometry_msgs.msg import Pose
from cv_bridge import CvBridge
import json
import time

class VLASystemNode(Node):
    def __init__(self):
        super().__init__('vla_system_node')
        
        # Publishers
        self.vision_cmd_pub = self.create_publisher(String, '/vla_vision_commands', 10)
        self.lang_cmd_pub = self.create_publisher(String, '/vla_commands', 10)
        self.action_cmd_pub = self.create_publisher(String, '/vla_actions', 10)
        
        # Subscribers
        self.vision_sub = self.create_subscription(String, '/vla_detections', self.vision_callback, 10)
        self.lang_sub = self.create_subscription(String, '/vla_intents', self.language_callback, 10)
        self.action_sub = self.create_subscription(String, '/vla_actions', self.action_callback, 10)
        self.user_cmd_sub = self.create_subscription(String, '/user_commands', self.user_command_callback, 10)
        
        # Initialize components
        self.cv_bridge = CvBridge()
        self.system_state = SystemState()
        
        # Command queue
        self.command_queue = []
        
        self.get_logger().info('VLA System initialized')

    def user_command_callback(self, msg):
        """Handle user commands"""
        command = msg.data
        self.get_logger().info(f'Received user command: {command}')
        
        # Add to command queue
        self.command_queue.append(command)
        
        # Process next command if system is ready
        if self.system_state.is_ready():
            self.process_next_command()

    def vision_callback(self, msg):
        """Handle vision system output"""
        try:
            vision_data = json.loads(msg.data)
            self.system_state.update_vision_data(vision_data)
            
            # If we were waiting for vision data, continue processing
            if self.system_state.waiting_for_vision:
                self.system_state.waiting_for_vision = False
                self.process_language_understanding()
                
        except Exception as e:
            self.get_logger().error(f'Error processing vision data: {e}')

    def language_callback(self, msg):
        """Handle language understanding output"""
        try:
            language_data = json.loads(msg.data)
            self.system_state.update_language_data(language_data)
            
            # If we were waiting for language data, continue processing
            if self.system_state.waiting_for_language:
                self.system_state.waiting_for_language = False
                self.process_action_planning()
                
        except Exception as e:
            self.get_logger().error(f'Error processing language data: {e}')

    def action_callback(self, msg):
        """Handle action planning output"""
        try:
            action_data = json.loads(msg.data)
            self.system_state.update_action_data(action_data)
            
            # If we were waiting for action data, continue processing
            if self.system_state.waiting_for_actions:
                self.system_state.waiting_for_actions = False
                self.execute_actions(action_data)
                
        except Exception as e:
            self.get_logger().error(f'Error processing action data: {e}')

    def process_next_command(self):
        """Process the next command in the queue"""
        if not self.command_queue:
            return
        
        command = self.command_queue.pop(0)
        self.get_logger().info(f'Processing command: {command}')
        
        # Update system state
        self.system_state.current_command = command
        self.system_state.status = 'processing'
        
        # Request current visual context
        self.request_vision_data()

    def request_vision_data(self):
        """Request current visual context from vision system"""
        self.get_logger().info('Requesting visual context')
        self.system_state.waiting_for_vision = True
        
        # Send command to vision system to process current scene
        vision_cmd = String()
        vision_cmd.data = "process_current_scene"
        self.vision_cmd_pub.publish(vision_cmd)

    def process_language_understanding(self):
        """Process language understanding with visual context"""
        self.get_logger().info('Processing language understanding')
        self.system_state.waiting_for_language = True
        
        # Combine user command with visual context
        combined_input = {
            'command': self.system_state.current_command,
            'visual_context': self.system_state.vision_data
        }
        
        # Send to language system
        lang_msg = String()
        lang_msg.data = json.dumps(combined_input)
        self.lang_cmd_pub.publish(lang_msg)

    def process_action_planning(self):
        """Process action planning with language understanding"""
        self.get_logger().info('Processing action planning')
        self.system_state.waiting_for_actions = True
        
        # Send to action planning system
        action_msg = String()
        action_msg.data = json.dumps(self.system_state.language_data)
        self.action_cmd_pub.publish(action_msg)

    def execute_actions(self, action_plan):
        """Execute the planned actions"""
        self.get_logger().info(f'Executing action plan: {action_plan}')
        
        # In a real system, this would interface with robot execution
        # For this example, we'll just log the actions
        for i, action in enumerate(action_plan):
            self.get_logger().info(f'Executing action {i+1}: {action["description"]}')
            
            # Simulate action execution
            time.sleep(1)  # Simulate execution time
        
        self.get_logger().info('Action plan completed')
        
        # Update system state
        self.system_state.status = 'ready'
        
        # Process next command if available
        if self.command_queue:
            self.process_next_command()

class SystemState:
    def __init__(self):
        self.current_command = ""
        self.vision_data = {}
        self.language_data = {}
        self.action_data = []
        self.status = "ready"  # ready, processing, waiting
        self.waiting_for_vision = False
        self.waiting_for_language = False
        self.waiting_for_actions = False
    
    def is_ready(self):
        """Check if system is ready for new command"""
        return self.status == "ready"
    
    def update_vision_data(self, data):
        """Update vision data"""
        self.vision_data = data
    
    def update_language_data(self, data):
        """Update language data"""
        self.language_data = data
    
    def update_action_data(self, data):
        """Update action data"""
        self.action_data = data

def main(args=None):
    rclpy.init(args=args)
    vla_system = VLASystemNode()
    
    try:
        rclpy.spin(vla_system)
    except KeyboardInterrupt:
        pass
    finally:
        vla_system.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Exercise 5: NVIDIA Isaac™ VLA Integration

### Objective
Integrate the VLA system with NVIDIA Isaac™ for enhanced performance and capabilities.

### Requirements
1. Use Isaac ROS packages for vision processing
2. Implement GPU-accelerated components
3. Integrate with Isaac Sim for testing
4. Optimize for NVIDIA hardware

### Steps
1. Install Isaac ROS packages
2. Integrate with Isaac ROS vision components
3. Use GPU acceleration for deep learning models
4. Test in Isaac Sim environment

### Isaac VLA Integration Template
```python
#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from vision_msgs.msg import Detection2DArray
from std_msgs.msg import String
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

class IsaacVLANode(Node):
    def __init__(self):
        super().__init__('isaac_vla_node')
        
        # Publishers and subscribers
        self.image_sub = self.create_subscription(Image, '/camera/image_raw', self.image_callback, 10)
        self.detection_pub = self.create_publisher(Detection2DArray, '/isaac_vla_detections', 10)
        self.command_sub = self.create_subscription(String, '/vla_commands', self.command_callback, 10)
        
        # Initialize OpenCV bridge
        self.cv_bridge = CvBridge()
        
        # Initialize Isaac components if available
        if ISAAC_ROS_AVAILABLE:
            self.setup_isaac_components()
        else:
            self.get_logger().warn('Isaac ROS packages not available, using standard processing')
        
        self.get_logger().info('Isaac VLA Node initialized')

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

    def command_callback(self, msg):
        """Process incoming command"""
        command = msg.data
        self.get_logger().info(f'Received command: {command}')
        
        # In a real implementation, this would trigger action planning
        # based on the command and current visual context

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
    vla_node = IsaacVLANode()
    
    try:
        rclpy.spin(vla_node)
    except KeyboardInterrupt:
        pass
    finally:
        vla_node.destroy_node()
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

1. [ROS Vision Processing Tutorials](http://wiki.ros.org/vision_opencv)
2. [spaCy Documentation](https://spacy.io/)
3. [Hugging Face Transformers](https://huggingface.co/transformers/)
4. [NVIDIA Isaac™ Documentation](https://developer.nvidia.com/isaac-ros-gems)

## Troubleshooting Tips

1. **Vision Issues**: Check camera calibration and lighting conditions
2. **Language Processing**: Verify NLP model installations and dependencies
3. **Action Planning**: Ensure proper robot state and kinematic models
4. **Integration Problems**: Check message types and topic names