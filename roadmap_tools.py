def generate_learning_path(skill, level, duration, difficulty, placement_mode=False):

    skill = skill.lower().strip()

    if skill == "python":
        roadmap = f"""
# Python Learning Path

**Level:** {level}  
**Duration:** {duration}  
**Difficulty:** {difficulty}

## Week 1: Python Basics
- Variables
- Data Types
- Operators
- Input and Output
- Conditions

## Week 2: Core Python
- Loops
- Functions
- Lists
- Tuples
- Dictionaries

## Week 3: Advanced Python
- OOP
- File Handling
- Exception Handling
- Modules

## Week 4: Mini Project
- Build a To-Do List
- Build a Student Grade Calculator
- Upload project to GitHub
"""

        if placement_mode:
            roadmap += """
## Placement Preparation
- Practice LeetCode problems
- Learn Arrays and Strings
- Practice Aptitude
- Attend Mock Interviews
- Prepare Resume
"""

        return roadmap

    elif skill == "java":
        return f"""
# Java Learning Path

**Level:** {level}  
**Duration:** {duration}  
**Difficulty:** {difficulty}

## Week 1: Java Basics
- Variables
- Data Types
- Operators
- Conditions
- Loops

## Week 2: Core Java
- Methods
- Arrays
- Strings
- Exception Handling

## Week 3: OOP
- Classes
- Objects
- Inheritance
- Polymorphism

## Week 4: Project and Placement
- Collections
- Student Management System
- Interview Questions
"""

    elif skill == "data science":
        return f"""
# Data Science Learning Path

**Level:** {level}  
**Duration:** {duration}  
**Difficulty:** {difficulty}

## Week 1: Python for Data Science
- Python Basics
- NumPy
- Pandas

## Week 2: Data Analysis
- Data Cleaning
- Data Visualization
- Matplotlib

## Week 3: Statistics
- Mean
- Median
- Probability
- Correlation

## Week 4: Project
- Sales Data Analysis
- Create Charts
- Upload project to GitHub
"""

    elif skill == "ai" or skill == "artificial intelligence":
        return f"""
# Artificial Intelligence Learning Path

**Level:** {level}  
**Duration:** {duration}  
**Difficulty:** {difficulty}

## Week 1: AI Fundamentals
- What is AI
- Types of AI
- AI Applications

## Week 2: Python for AI
- NumPy
- Pandas
- Data Visualization

## Week 3: Machine Learning Basics
- Supervised Learning
- Unsupervised Learning
- Model Training

## Week 4: AI Project
- Build a Chatbot
- Build a Spam Classifier
- Document Project
"""

    else:
        return f"""
# Learning Path for {skill.title()}

**Level:** {level}  
**Duration:** {duration}  
**Difficulty:** {difficulty}

## Week 1: Basics
- Learn basic concepts
- Watch tutorials
- Take notes

## Week 2: Core Concepts
- Practice important topics
- Solve exercises

## Week 3: Mini Project
- Build a project
- Test your project

## Week 4: Interview Preparation
- Revise concepts
- Practice interview questions
"""


def get_project_suggestions(skill, difficulty):

    skill = skill.lower().strip()

    if skill == "python":
        if difficulty == "Easy":
            return [
                "Calculator Application",
                "To-Do List Application",
                "Student Grade Calculator"
            ]
        elif difficulty == "Medium":
            return [
                "Expense Tracker",
                "Library Management System",
                "Quiz Application"
            ]
        else:
            return [
                "Flask Student Portal",
                "AI Resume Analyzer",
                "Online Learning Management System"
            ]

    elif skill == "java":
        return [
            "Student Management System",
            "Bank Account Management System",
            "Library Management System"
        ]

    elif skill == "data science":
        return [
            "Sales Data Analysis",
            "Netflix Dataset Analysis",
            "Student Performance Prediction"
        ]

    elif skill == "ai" or skill == "artificial intelligence":
        return [
            "Rule-Based Chatbot",
            "Movie Recommendation System",
            "Spam Email Classifier"
        ]

    else:
        return [
            f"Beginner project using {skill.title()}",
            f"Portfolio project using {skill.title()}",
            f"Interview project using {skill.title()}"
        ]
