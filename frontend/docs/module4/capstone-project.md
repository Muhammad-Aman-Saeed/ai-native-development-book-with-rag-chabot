---
sidebar_position: 5
title: Capstone Project
---

import Link from '@docusaurus/Link';

# Capstone Project: Integrated VLA System for Humanoid Robotics

<div class="hero hero--primary" style={{background: 'linear-gradient(135deg, #16213e 0%, #0f0f1a 100%)', padding: '3rem 0', margin: '1rem 0', borderRadius: '12px', boxShadow: '0 4px 6px rgba(0,0,0,0.1)'}}>

<div class="container" style={{textAlign: 'center', maxWidth: '1200px', margin: '0 auto', padding: '0 2rem'}}>

<h1 class="hero__title" style={{fontSize: '2.2rem', color: '#00d4ff', marginBottom: '1rem', fontWeight: '600', textShadow: '0 2px 4px rgba(0,0,0,0.3)'}}>
  Capstone Project: Integrated VLA System
</h1>

<p class="hero__subtitle" style={{fontSize: '1.4rem', color: '#e6e6e6', maxWidth: '800px', margin: '0 auto 1.5rem', lineHeight: '1.6'}}>
  Comprehensive project integrating vision, language, and action for humanoid robotics
</p>

</div>

</div>

## Project Overview

The capstone project for this module integrates all the concepts learned in the Vision-Language-Action (VLA) systems course into a comprehensive humanoid robotics application. Students will design, implement, and evaluate a complete VLA system that enables a humanoid robot to understand natural language commands, perceive its environment visually, and execute complex tasks in a real-world setting.

## Project Objectives

### Primary Goals
1. **Integration**: Combine vision, language, and action components into a unified system
2. **Real-World Application**: Deploy the system on a physical or simulated humanoid robot
3. **Natural Interaction**: Enable intuitive human-robot interaction through natural language
4. **Robust Performance**: Demonstrate reliable operation in unstructured environments

### Learning Outcomes
By completing this capstone project, students will:
- Integrate multiple AI components into a cohesive system
- Understand the challenges of embodied AI in real-world settings
- Develop skills in system-level debugging and optimization
- Gain experience with humanoid robot platforms
- Learn to evaluate complex AI systems

## Project Requirements

### Technical Requirements
1. **Vision System**: Real-time object detection, recognition, and spatial understanding
2. **Language System**: Natural language understanding with visual grounding
3. **Action System**: Task and motion planning with execution monitoring
4. **Integration**: Seamless coordination between all components
5. **Humanoid Platform**: Implementation on a humanoid robot (physical or simulated)

### Performance Requirements
1. **Response Time**: System responds to commands within 5 seconds
2. **Success Rate**: 80% task completion rate in standard scenarios
3. **Robustness**: System handles 90% of common failure cases gracefully
4. **Natural Interaction**: System understands 95% of standard commands

### Evaluation Requirements
1. **Quantitative Metrics**: Task success rate, response time, accuracy metrics
2. **Qualitative Assessment**: User experience evaluation
3. **Robustness Testing**: Performance under various conditions
4. **Scalability Analysis**: Performance with increasing task complexity

## Project Phases

### Phase 1: System Design and Architecture (Weeks 1-2)

#### Design Document
Create a comprehensive system design document that includes:

1. **System Architecture**
   - Component diagrams showing vision, language, and action modules
   - Data flow between components
   - Hardware and software requirements
   - Communication protocols

2. **Component Specifications**
   - Vision system requirements and interfaces
   - Language understanding capabilities
   - Action planning and execution specifications
   - Integration points and APIs

3. **Implementation Plan**
   - Development timeline
   - Resource allocation
   - Risk mitigation strategies
   - Testing and validation approach

#### Architecture Example
```mermaid
graph TB
    A[Human User] --> B[Natural Language Input]
    B --> C[Language Understanding Module]
    D[Camera Input] --> E[Vision Processing Module]
    E --> F[Object Detection & Recognition]
    F --> G[Spatial Understanding]
    
    C --> H[Intent Parser]
    G --> I[Object Grounding]
    H --> J[Action Planner]
    I --> J
    
    J --> K[Task Planner]
    K --> L[Motion Planner]
    L --> M[Robot Controller]
    M --> N[Humanoid Robot]
    
    N --> O[Sensor Feedback]
    O --> P[State Estimator]
    P --> E
    P --> C
```

### Phase 2: Component Development (Weeks 3-6)

#### Vision System Development
Implement the vision system with the following components:

```python
import torch
import torch.nn as nn
import torchvision.transforms as transforms
from transformers import CLIPProcessor, CLIPModel
import numpy as np

class VLAIntegratedVisionSystem(nn.Module):
    def __init__(self, clip_model_name="openai/clip-vit-base-patch32"):
        super().__init__()
        
        # Load pre-trained CLIP model
        self.clip_model = CLIPModel.from_pretrained(clip_model_name)
        self.processor = CLIPProcessor.from_pretrained(clip_model_name)
        
        # Vision encoder
        self.vision_encoder = self.clip_model.vision_model
        
        # Object detection head
        self.obj_detector = nn.Linear(768, 80)  # COCO classes
        
        # Spatial relation detector
        self.spatial_detector = nn.Sequential(
            nn.Linear(768 * 2, 512),
            nn.ReLU(),
            nn.Linear(512, 10)  # 10 spatial relations
        )
        
        # Affordance detector
        self.affordance_detector = nn.Sequential(
            nn.Linear(768, 256),
            nn.ReLU(),
            nn.Linear(256, 10)  # 10 affordance types
        )
    
    def forward(self, images, text_queries=None):
        # Extract visual features
        vision_outputs = self.vision_encoder(images)
        visual_features = vision_outputs.last_hidden_state.mean(dim=1)  # Global features
        
        outputs = {
            'visual_features': visual_features,
            'object_detections': self.obj_detector(visual_features),
            'affordances': self.affordance_detector(visual_features)
        }
        
        # If text queries provided, compute alignment
        if text_queries is not None:
            text_inputs = self.processor(text=text_queries, 
                                       return_tensors="pt", 
                                       padding=True)
            text_features = self.clip_model.get_text_features(**text_inputs)
            
            # Compute image-text similarity
            similarity = torch.matmul(visual_features, text_features.t())
            outputs['text_alignment'] = similarity
        
        return outputs
    
    def detect_objects(self, image, candidate_labels):
        """
        Detect objects using open-vocabulary approach
        """
        inputs = self.processor(
            text=candidate_labels,
            images=image,
            return_tensors="pt",
            padding=True
        )
        
        outputs = self.clip_model(**inputs)
        logits_per_image = outputs.logits_per_image
        probs = logits_per_image.softmax(dim=-1)
        
        return probs
```

#### Language Understanding System
Implement the language understanding system:

```python
from transformers import AutoTokenizer, AutoModel
import spacy

class VLAIntegratedLanguageSystem:
    def __init__(self, model_name='bert-base-uncased'):
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.text_encoder = AutoModel.from_pretrained(model_name)
        
        # Load spaCy model for linguistic analysis
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            print("Please install spaCy English model: python -m spacy download en_core_web_sm")
            self.nlp = None
        
        # Command parser
        self.command_parser = CommandParser()
        
        # Intent classifier
        self.intent_classifier = nn.Sequential(
            nn.Linear(768, 256),
            nn.ReLU(),
            nn.Linear(256, 50)  # 50 different intents
        )
    
    def process_command(self, command, visual_context=None):
        """
        Process natural language command with optional visual context
        """
        # Tokenize and encode command
        inputs = self.tokenizer(
            command, 
            return_tensors="pt", 
            padding=True, 
            truncation=True,
            max_length=128
        )
        
        outputs = self.text_encoder(**inputs)
        command_embedding = outputs.last_hidden_state.mean(dim=1)
        
        # Parse command structure
        parsed_command = self.command_parser.parse_command(command)
        
        # Classify intent
        intent_logits = self.intent_classifier(command_embedding)
        intent_probs = torch.softmax(intent_logits, dim=-1)
        predicted_intent = torch.argmax(intent_probs, dim=-1).item()
        
        # If visual context provided, ground in vision
        if visual_context is not None:
            grounded_result = self.ground_in_vision(
                parsed_command, 
                visual_context
            )
            parsed_command.update(grounded_result)
        
        result = {
            'command': command,
            'parsed_command': parsed_command,
            'intent': predicted_intent,
            'intent_confidence': intent_probs[0][predicted_intent].item(),
            'embedding': command_embedding
        }
        
        return result
    
    def ground_in_vision(self, parsed_command, visual_context):
        """
        Ground linguistic elements in visual context
        """
        grounded_result = {}
        
        # Ground object references
        if 'objects' in parsed_command:
            for obj in parsed_command['objects']:
                # Find corresponding object in visual context
                visual_obj = self.find_visual_object(obj['text'], visual_context)
                if visual_obj:
                    grounded_result[f"grounded_{obj['text']}"] = visual_obj
        
        # Ground spatial relations
        if 'spatial_relations' in parsed_command:
            for rel in parsed_command['spatial_relations']:
                # Process spatial grounding
                spatial_grounding = self.process_spatial_grounding(rel, visual_context)
                grounded_result[f"spatial_{rel['relation']}"] = spatial_grounding
        
        return grounded_result
    
    def find_visual_object(self, object_name, visual_context):
        """
        Find visual object corresponding to linguistic reference
        """
        # This would implement reference resolution
        # Simplified implementation
        for obj in visual_context.get('objects', []):
            if object_name.lower() in obj.get('name', '').lower():
                return obj
        return None
    
    def process_spatial_grounding(self, relation, visual_context):
        """
        Process spatial relation grounding
        """
        # This would implement spatial relation grounding
        # Simplified implementation
        return {
            'relation': relation['relation'],
            'reference_object': relation.get('object'),
            'spatial_coordinates': [0, 0, 0]  # Placeholder
        }

class CommandParser:
    def __init__(self):
        # This would initialize NLP components
        pass
    
    def parse_command(self, command):
        """
        Parse command to extract action, objects, and spatial relations
        """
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
        
        # Extract objects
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
```

#### Action Planning System
Implement the action planning system:

```python
import numpy as np
from typing import List, Dict, Any

class VLAIntegratedActionPlanner:
    def __init__(self):
        # Initialize action library
        self.action_library = ActionLibrary()
        
        # Initialize planners
        self.task_planner = TaskPlanner()
        self.motion_planner = MotionPlanner()
        
        # Initialize execution monitor
        self.execution_monitor = ExecutionMonitor()
    
    def plan(self, command, visual_context, language_context):
        """
        Plan actions based on command, visual context, and language context
        """
        # Extract goals from command and context
        goals = self.extract_goals(command, visual_context, language_context)
        
        # Generate task plan
        task_plan = self.task_planner.plan(goals, visual_context)
        
        # Generate motion plans for each task
        full_plan = []
        for task in task_plan:
            motion_plan = self.motion_planner.plan(task, visual_context)
            
            # Create executable action
            executable_action = {
                'task': task,
                'motion_plan': motion_plan,
                'execution_monitor': self.execution_monitor.create_monitor(task),
                'estimated_time': self.estimate_execution_time(motion_plan)
            }
            
            full_plan.append(executable_action)
        
        return full_plan
    
    def extract_goals(self, command, visual_context, language_context):
        """
        Extract goals from command and contexts
        """
        goals = []
        
        # Parse command intent
        intent = language_context.get('intent', 0)
        parsed_command = language_context.get('parsed_command', {})
        
        # Generate goals based on intent and visual context
        if intent == 0:  # Navigation intent
            target_location = self.extract_navigation_target(
                parsed_command, visual_context
            )
            if target_location:
                goals.append({
                    'type': 'navigation',
                    'target': target_location,
                    'action': 'move_to'
                })
        
        elif intent == 1:  # Manipulation intent
            target_object = self.extract_manipulation_target(
                parsed_command, visual_context
            )
            if target_object:
                goals.append({
                    'type': 'manipulation',
                    'target': target_object,
                    'action': parsed_command.get('action', {}).get('lemma', 'grasp')
                })
        
        return goals
    
    def extract_navigation_target(self, parsed_command, visual_context):
        """
        Extract navigation target from command and visual context
        """
        # Look for location references in command
        for obj in parsed_command.get('objects', []):
            obj_name = obj['text'].lower()
            
            # Find corresponding location in visual context
            for vis_obj in visual_context.get('objects', []):
                if obj_name in vis_obj.get('name', '').lower():
                    return vis_obj.get('pose', [0, 0, 0])
        
        return None
    
    def extract_manipulation_target(self, parsed_command, visual_context):
        """
        Extract manipulation target from command and visual context
        """
        # Look for object references in command
        for obj in parsed_command.get('objects', []):
            obj_name = obj['text'].lower()
            
            # Find corresponding object in visual context
            for vis_obj in visual_context.get('objects', []):
                if obj_name in vis_obj.get('name', '').lower():
                    return vis_obj
        
        return None
    
    def execute_plan(self, plan, robot_interface):
        """
        Execute the planned actions on the robot
        """
        execution_results = []
        
        for i, action in enumerate(plan):
            try:
                # Execute action
                result = robot_interface.execute_action(
                    action['task'], 
                    action['motion_plan']
                )
                
                # Monitor execution
                monitor_result = action['execution_monitor'].monitor(result)
                
                execution_results.append({
                    'action_index': i,
                    'success': result['success'],
                    'monitor_result': monitor_result,
                    'execution_time': result.get('execution_time', 0)
                })
                
                # If action failed, handle failure
                if not result['success']:
                    print(f"Action {i} failed, attempting recovery...")
                    recovery_plan = self.generate_recovery_plan(action, result)
                    if recovery_plan:
                        recovery_result = self.execute_plan(recovery_plan, robot_interface)
                        execution_results.extend(recovery_result)
                
            except Exception as e:
                print(f"Error executing action {i}: {e}")
                execution_results.append({
                    'action_index': i,
                    'success': False,
                    'error': str(e)
                })
        
        return execution_results

class ActionLibrary:
    def __init__(self):
        self.actions = self._initialize_actions()
    
    def _initialize_actions(self):
        """
        Initialize common actions for humanoid robots
        """
        actions = {}
        
        # Navigation actions
        actions['move_to'] = {
            'name': 'move_to',
            'parameters': ['location'],
            'preconditions': ['robot_mobile', 'path_clear'],
            'effects': ['robot_at_location'],
            'cost': 1.0
        }
        
        # Manipulation actions
        actions['grasp'] = {
            'name': 'grasp',
            'parameters': ['object'],
            'preconditions': ['object_reachable', 'gripper_free', 'object_stable'],
            'effects': ['object_grasped'],
            'cost': 2.0
        }
        
        actions['place'] = {
            'name': 'place',
            'parameters': ['object', 'location'],
            'preconditions': ['object_grasped', 'location_reachable', 'location_free'],
            'effects': ['object_placed', 'gripper_free'],
            'cost': 2.0
        }
        
        # Interaction actions
        actions['point_to'] = {
            'name': 'point_to',
            'parameters': ['target'],
            'preconditions': ['target_visible', 'arm_free'],
            'effects': ['target_pointed'],
            'cost': 0.5
        }
        
        return actions

class TaskPlanner:
    def plan(self, goals, visual_context):
        """
        Plan high-level tasks to achieve goals
        """
        task_plan = []
        
        for goal in goals:
            if goal['type'] == 'navigation':
                task_plan.append({
                    'action': 'move_to',
                    'target': goal['target'],
                    'type': 'navigation',
                    'priority': 1
                })
            elif goal['type'] == 'manipulation':
                # May need navigation first
                if not self.is_reachable(goal['target'], visual_context):
                    # Add navigation task first
                    task_plan.append({
                        'action': 'move_to',
                        'target': self.get_approach_pose(goal['target']),
                        'type': 'navigation',
                        'priority': 1
                    })
                
                # Add manipulation task
                task_plan.append({
                    'action': goal['action'],
                    'target': goal['target'],
                    'type': 'manipulation',
                    'priority': 2
                })
        
        return task_plan
    
    def is_reachable(self, target, visual_context):
        """
        Check if target is reachable by robot
        """
        # Simplified reachability check
        robot_pose = visual_context.get('robot_pose', [0, 0, 0])
        target_pose = target.get('pose', [0, 0, 0]) if isinstance(target, dict) else target
        
        distance = np.linalg.norm(
            np.array(robot_pose[:2]) - np.array(target_pose[:2])
        )
        
        return distance < 1.5  # 1.5m reachability threshold
    
    def get_approach_pose(self, target):
        """
        Get approach pose for target
        """
        target_pose = target.get('pose', [0, 0, 0]) if isinstance(target, dict) else target
        approach_pose = target_pose.copy()
        approach_pose[0] -= 0.5  # Approach 0.5m away
        return approach_pose

class MotionPlanner:
    def plan(self, task, visual_context):
        """
        Plan low-level motions for task
        """
        if task['type'] == 'navigation':
            return self.plan_navigation(task, visual_context)
        elif task['type'] == 'manipulation':
            return self.plan_manipulation(task, visual_context)
        else:
            return None
    
    def plan_navigation(self, task, visual_context):
        """
        Plan navigation motion
        """
        # This would interface with navigation stack
        # Simplified implementation
        return {
            'waypoints': [task['target']],
            'path': [visual_context.get('robot_pose', [0, 0, 0]), task['target']],
            'trajectory': None  # Would be computed by navigation system
        }
    
    def plan_manipulation(self, task, visual_context):
        """
        Plan manipulation motion
        """
        # This would interface with manipulation stack
        # Simplified implementation
        return {
            'joint_trajectory': None,  # Would be computed by motion planner
            'end_effector_pose': task['target'].get('pose', [0, 0, 0]),
            'grasp_type': 'top_grasp'  # Default grasp type
        }

class ExecutionMonitor:
    def __init__(self):
        self.monitors = {}
    
    def create_monitor(self, task):
        """
        Create monitor for specific task
        """
        monitor_id = f"monitor_{len(self.monitors)}"
        self.monitors[monitor_id] = {
            'task': task,
            'start_time': None,
            'end_time': None,
            'status': 'pending',
            'feedback': []
        }
        return monitor_id
    
    def monitor(self, result):
        """
        Monitor execution result
        """
        # Process result and return monitor status
        return {
            'success': result.get('success', False),
            'execution_time': result.get('execution_time', 0),
            'feedback': result.get('feedback', [])
        }
```

### Phase 3: System Integration (Weeks 7-9)

#### Integration Framework
Create the main integration framework:

```python
class VLAIntegratedSystem:
    def __init__(self):
        # Initialize components
        self.vision_system = VLAIntegratedVisionSystem()
        self.language_system = VLAIntegratedLanguageSystem()
        self.action_planner = VLAIntegratedActionPlanner()
        
        # Initialize robot interface
        self.robot_interface = None
        
        # Initialize state manager
        self.state_manager = StateManager()
        
        # Initialize evaluation metrics
        self.evaluator = VLAEvaluator()
        
        print("VLA Integrated System initialized")
    
    def connect_robot(self, robot_interface):
        """
        Connect to robot interface
        """
        self.robot_interface = robot_interface
        print("Robot interface connected")
    
    def process_command(self, command, image_input=None):
        """
        Process a complete command through the VLA system
        """
        print(f"Processing command: {command}")
        
        # Step 1: Get visual context
        if image_input is not None:
            visual_context = self.vision_system(image_input)
        else:
            # Get current visual context from robot
            visual_context = self.get_current_visual_context()
        
        # Step 2: Process language command
        language_context = self.language_system.process_command(
            command, 
            visual_context
        )
        
        # Step 3: Plan actions
        plan = self.action_planner.plan(
            command, 
            visual_context, 
            language_context
        )
        
        # Step 4: Execute plan
        if self.robot_interface:
            execution_results = self.action_planner.execute_plan(
                plan, 
                self.robot_interface
            )
            
            # Update state
            self.state_manager.update_state(execution_results)
            
            # Evaluate performance
            evaluation = self.evaluator.evaluate(
                command, 
                plan, 
                execution_results
            )
            
            return {
                'command': command,
                'visual_context': visual_context,
                'language_context': language_context,
                'plan': plan,
                'execution_results': execution_results,
                'evaluation': evaluation
            }
        else:
            print("No robot interface connected")
            return {
                'command': command,
                'visual_context': visual_context,
                'language_context': language_context,
                'plan': plan,
                'error': 'No robot interface'
            }
    
    def get_current_visual_context(self):
        """
        Get current visual context from robot sensors
        """
        # This would interface with robot's camera system
        # Simplified implementation
        return {
            'objects': [
                {'name': 'red cup', 'pose': [1.0, 2.0, 0.0], 'type': 'graspable'},
                {'name': 'table', 'pose': [0.0, 0.0, 0.0], 'type': 'surface'},
                {'name': 'book', 'pose': [1.5, 2.5, 0.0], 'type': 'graspable'}
            ],
            'robot_pose': [0.0, 0.0, 0.0],
            'environment_map': None
        }

class StateManager:
    def __init__(self):
        self.current_state = {
            'robot_pose': [0, 0, 0],
            'held_object': None,
            'task_history': [],
            'environment_state': {}
        }
    
    def update_state(self, execution_results):
        """
        Update system state based on execution results
        """
        for result in execution_results:
            if result['success']:
                # Update state based on successful action
                self.update_successful_action(result)
            else:
                # Handle failed action
                self.handle_failed_action(result)
    
    def update_successful_action(self, result):
        """
        Update state for successful action
        """
        # This would update state based on action effects
        pass
    
    def handle_failed_action(self, result):
        """
        Handle failed action
        """
        # This would implement failure handling
        pass

class VLAEvaluator:
    def __init__(self):
        self.metrics = {
            'task_success_rate': 0.0,
            'response_time': 0.0,
            'accuracy': 0.0,
            'user_satisfaction': 0.0
        }
    
    def evaluate(self, command, plan, execution_results):
        """
        Evaluate system performance
        """
        # Calculate task success
        successful_actions = sum(1 for r in execution_results if r['success'])
        total_actions = len(execution_results)
        success_rate = successful_actions / total_actions if total_actions > 0 else 0
        
        # Calculate response time
        total_time = sum(r.get('execution_time', 0) for r in execution_results)
        
        # Calculate accuracy based on command fulfillment
        accuracy = self.calculate_accuracy(command, execution_results)
        
        evaluation = {
            'task_success_rate': success_rate,
            'total_execution_time': total_time,
            'accuracy': accuracy,
            'command': command,
            'plan_length': len(plan),
            'execution_results': execution_results
        }
        
        return evaluation
    
    def calculate_accuracy(self, command, execution_results):
        """
        Calculate accuracy of command fulfillment
        """
        # This would implement command-specific accuracy calculation
        # Simplified implementation
        return 0.85  # Placeholder accuracy
```

### Phase 4: Testing and Evaluation (Weeks 10-12)

#### Evaluation Framework
Create a comprehensive evaluation framework:

```python
import time
import json
from datetime import datetime

class VLACapstoneEvaluator:
    def __init__(self):
        self.results = []
        self.metrics = {
            'task_success_rate': [],
            'response_time': [],
            'accuracy': [],
            'user_satisfaction': [],
            'robustness_score': []
        }
    
    def run_comprehensive_evaluation(self, vla_system, test_scenarios):
        """
        Run comprehensive evaluation on test scenarios
        """
        print("Starting comprehensive evaluation...")
        
        for i, scenario in enumerate(test_scenarios):
            print(f"Running scenario {i+1}/{len(test_scenarios)}: {scenario['name']}")
            
            # Run scenario
            result = self.run_scenario(vla_system, scenario)
            self.results.append(result)
            
            # Update metrics
            self.update_metrics(result)
        
        # Generate final report
        report = self.generate_final_report()
        return report
    
    def run_scenario(self, vla_system, scenario):
        """
        Run a single evaluation scenario
        """
        start_time = time.time()
        
        scenario_results = []
        for command_data in scenario['commands']:
            command = command_data['command']
            expected_outcome = command_data.get('expected_outcome', {})
            
            # Process command
            result = vla_system.process_command(command)
            
            # Evaluate result
            evaluation = self.evaluate_command_result(
                command, 
                result, 
                expected_outcome
            )
            
            scenario_results.append({
                'command': command,
                'result': result,
                'evaluation': evaluation
            })
        
        end_time = time.time()
        
        scenario_result = {
            'scenario_name': scenario['name'],
            'commands_executed': len(scenario['commands']),
            'successful_commands': sum(1 for r in scenario_results if r['evaluation']['success']),
            'total_time': end_time - start_time,
            'results': scenario_results,
            'timestamp': datetime.now().isoformat()
        }
        
        return scenario_result
    
    def evaluate_command_result(self, command, result, expected_outcome):
        """
        Evaluate the result of a single command
        """
        # Check if command was processed successfully
        success = result.get('execution_results', [{}])[0].get('success', False) if result.get('execution_results') else False
        
        # Calculate accuracy
        accuracy = self.calculate_command_accuracy(command, result, expected_outcome)
        
        # Calculate response time
        response_time = result.get('evaluation', {}).get('total_execution_time', 0)
        
        evaluation = {
            'command': command,
            'success': success,
            'accuracy': accuracy,
            'response_time': response_time,
            'expected_outcome': expected_outcome,
            'actual_outcome': self.extract_actual_outcome(result)
        }
        
        return evaluation
    
    def calculate_command_accuracy(self, command, result, expected_outcome):
        """
        Calculate accuracy of command execution
        """
        # This would implement command-specific accuracy calculation
        # Simplified implementation
        if result.get('execution_results'):
            # If any action succeeded, consider command partially successful
            successful_actions = sum(1 for r in result['execution_results'] if r['success'])
            total_actions = len(result['execution_results'])
            return successful_actions / total_actions if total_actions > 0 else 0
        return 0
    
    def extract_actual_outcome(self, result):
        """
        Extract actual outcome from result
        """
        # This would extract meaningful outcome from execution results
        # Simplified implementation
        return {
            'actions_executed': len(result.get('execution_results', [])),
            'success_count': sum(1 for r in result.get('execution_results', []) if r.get('success', False))
        }
    
    def update_metrics(self, result):
        """
        Update evaluation metrics
        """
        successful = result['successful_commands']
        total = result['commands_executed']
        
        if total > 0:
            self.metrics['task_success_rate'].append(successful / total)
        
        self.metrics['response_time'].append(result['total_time'])
    
    def generate_final_report(self):
        """
        Generate final evaluation report
        """
        avg_success_rate = np.mean(self.metrics['task_success_rate']) if self.metrics['task_success_rate'] else 0
        avg_response_time = np.mean(self.metrics['response_time']) if self.metrics['response_time'] else 0
        
        report = {
            'summary': {
                'total_scenarios': len(self.results),
                'average_success_rate': avg_success_rate,
                'average_response_time': avg_response_time,
                'total_commands': sum(r['commands_executed'] for r in self.results),
                'successful_commands': sum(r['successful_commands'] for r in self.results)
            },
            'detailed_results': self.results,
            'metrics': self.metrics,
            'timestamp': datetime.now().isoformat()
        }
        
        # Save report to file
        with open(f'vla_capstone_evaluation_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json', 'w') as f:
            json.dump(report, f, indent=2)
        
        return report

# Example test scenarios
TEST_SCENARIOS = [
    {
        'name': 'Basic Navigation',
        'commands': [
            {'command': 'Go to the kitchen', 'expected_outcome': {'location': 'kitchen'}},
            {'command': 'Move to the table', 'expected_outcome': {'location': 'table'}}
        ]
    },
    {
        'name': 'Simple Manipulation',
        'commands': [
            {'command': 'Pick up the red cup', 'expected_outcome': {'object_grasped': 'red cup'}},
            {'command': 'Place the cup on the table', 'expected_outcome': {'object_placed': 'red cup', 'location': 'table'}}
        ]
    },
    {
        'name': 'Complex Task',
        'commands': [
            {'command': 'Go to the shelf and bring me the book', 'expected_outcome': {'object_delivered': 'book'}},
            {'command': 'Point to the door and then go to the kitchen', 'expected_outcome': {'actions_completed': ['point', 'navigate']}}
        ]
    }
]
```

## Project Deliverables

### Required Deliverables
1. **System Implementation**: Complete VLA system code
2. **Technical Documentation**: Architecture, design, and implementation details
3. **Evaluation Report**: Comprehensive evaluation results
4. **Demo Video**: Demonstration of system capabilities
5. **Final Presentation**: Project presentation and lessons learned

### Evaluation Criteria
- **Functionality (40%)**: Does the system work as intended?
- **Integration (25%)**: How well do components work together?
- **Performance (20%)**: Does the system meet performance requirements?
- **Innovation (15%)**: Are there novel approaches or improvements?

## Implementation Guidelines

### Development Environment
- Use ROS/ROS2 for robot communication
- Implement using Python and PyTorch
- Use Docker for environment consistency
- Implement proper error handling and logging

### Code Quality
- Follow PEP 8 coding standards
- Include comprehensive unit tests
- Document all major components
- Use version control (Git) properly

### Performance Optimization
- Optimize for real-time execution
- Use GPU acceleration where possible
- Implement efficient data structures
- Profile and optimize critical paths

## Resources and Support

### Hardware Platforms
- NVIDIA Jetson AGX Orin for edge AI
- ROS-compatible humanoid robots
- RGB-D cameras for perception
- Simulation environments (Isaac Sim, Gazebo)

### Software Libraries
- NVIDIA Isaac ROS packages
- PyTorch for deep learning
- OpenCV for computer vision
- spaCy for NLP
- MoveIt for manipulation

### Evaluation Metrics
- Task success rate
- Response time
- Accuracy of command understanding
- User satisfaction scores
- Robustness to failures

## Timeline

### Week 1-2: System Design
- Complete system architecture
- Design component interfaces
- Plan implementation approach

### Week 3-6: Component Development
- Implement vision system
- Implement language understanding
- Implement action planning
- Test individual components

### Week 7-9: System Integration
- Integrate all components
- Implement communication protocols
- Test integrated system
- Debug integration issues

### Week 10-12: Testing and Evaluation
- Conduct comprehensive testing
- Evaluate system performance
- Prepare final deliverables
- Create demonstration

## Success Metrics

### Technical Metrics
- **Task Success Rate**: ≥80% of tasks completed successfully
- **Response Time**: ≤5 seconds for command processing
- **Accuracy**: ≥85% accuracy in command understanding
- **Robustness**: Handles ≥90% of common failure cases

### Qualitative Metrics
- **Natural Interaction**: Users find interaction intuitive
- **Reliability**: System operates consistently
- **Scalability**: System handles increasing complexity
- **Maintainability**: Code is well-structured and documented

## Conclusion

The VLA Capstone Project provides students with hands-on experience in developing a complete Vision-Language-Action system for humanoid robotics. By integrating perception, language understanding, and action planning into a unified system, students will gain deep insights into the challenges and solutions involved in creating intelligent robotic systems. The project emphasizes practical implementation, system-level thinking, and comprehensive evaluation, preparing students for advanced work in embodied AI and robotics.

The project's success depends on careful planning, iterative development, thorough testing, and effective integration of multiple AI components. Students should focus on creating a robust, efficient, and user-friendly system that demonstrates the power of VLA approaches in robotics.

<div class="content-section" style={{padding: '1.5rem', textAlign: 'center', margin: '2rem 0'}}>

### Course Completion

Congratulations on completing the AI-native textbook!

<div class="row" style={{marginTop: '1rem', gap: '1rem', justifyContent: 'center'}}>
  <Link to="/module4/vla-intro" className="button button--secondary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: 'transparent', border: '2px solid #00d4ff', color: '#00d4ff', fontWeight: '600', transition: 'all 0.3s ease', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
    ← Previous: VLA Introduction
  </Link>
  <Link to="/" className="button button--primary button--lg" style={{fontSize: '1.2rem', padding: '0.9rem 2.5rem', borderRadius: '8px', backgroundColor: '#007bff', border: 'none', color: 'white', fontWeight: '600', transition: 'all 0.3s ease', boxShadow: '0 4px 6px rgba(0,119,255,0.3)', textDecoration: 'none', transform: 'translateY(0)', transition: 'transform 0.3s ease'}}>
    Return to Home →
  </Link>
</div>

</div>