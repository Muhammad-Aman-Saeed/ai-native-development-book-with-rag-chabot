// @ts-check

/** @type {import('@docusaurus/plugin-content-docs').SidebarsConfig} */
const sidebars = {
  textbookSidebar: [
    {
      type: 'category',
      label: 'Introduction',
      items: ['intro'],
    },
    {
      type: 'category',
      label: 'Module 1: The Robotic Nervous System (ROS 2)',
      items: [
        'module1/intro-to-ros2',
        'module1/ros2-concepts',
        'module1/ros2-architecture',
        'module1/ros2-nodes',
        'module1/ros2-topics',
        'module1/ros2-services',
        'module1/ros2-actions',
        'module1/ros2-exercises'
      ],
    },
    {
      type: 'category',
      label: 'Module 2: The Digital Twin (Gazebo & Unity)',
      items: [
        'module2/digital-twin-intro',
        'module2/gazebo-simulation',
        'module2/unity-integration',
        'module2/digital-twin-exercises'
      ],
    },
    {
      type: 'category',
      label: 'Module 3: The AI-Robot Brain (NVIDIA Isaac™)',
      items: [
        'module3/ai-robot-brain-intro',
        'module3/nvidia-isaac-overview',
        'module3/perception-systems',
        'module3/planning-systems',
        'module3/control-systems',
        'module3/ai-robot-brain-exercises'
      ],
    },
    {
      type: 'category',
      label: 'Module 4: Vision-Language-Action (VLA) + Capstone',
      items: [
        'module4/vla-intro',
        'module4/vision-systems',
        'module4/language-understanding',
        'module4/action-planning',
        'module4/capstone-project',
        'module4/vla-exercises'
      ],
    },
    {
      type: 'category',
      label: 'Hardware Requirements',
      items: ['hardware/hardware-requirements'],
    },
    {
      type: 'category',
      label: 'Assessments',
      items: [
        'assessments/weekly-breakdown',
        'assessments/module-assessments',
        'assessments/capstone-assessment'
      ],
    }
  ],
};

module.exports = sidebars;