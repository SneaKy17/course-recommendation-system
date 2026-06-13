"""
Data Processor - Handles data loading, cleaning, and preprocessing. 
"""

import pandas as pd
import re
import os
import logging
from typing import Optional, List, Dict, Any
import config

class DataProcessor: 
    """
    Handles all data processing operations for the course recommendation system.  
    """
    
    def __init__(self, data_path: Optional[str] = None):
        self.logger = logging. getLogger(__name__)
        self.courses_df = None
        self.data_path = data_path or config.DATA_PATH
        
        # Load data
        self._load_data()
        
        if self.courses_df is not None:
            self._process_data()
    
    def _load_data(self):
        """Load course data from CSV or create sample data."""
        try:
            if os.path.exists(self.data_path):
                self. courses_df = pd.read_csv(self.data_path)
                self. logger.info(f"Loaded {len(self.courses_df)} courses from {self.data_path}")
            else:
                self.logger.warning(f"Data file not found at {self.data_path}, creating sample data")
                self._create_sample_data()
        except Exception as e: 
            self.logger. error(f"Error loading data: {e}")
            self._create_sample_data()
    
    def _create_sample_data(self):
        """Create comprehensive sample course dataset."""
        sample_courses = [
            {
                'title': 'Python for Everybody Specialization',
                'institution': 'University of Michigan',
                'difficulty': 'Beginner',
                'course_type': 'Specialization',
                'skills': 'Python, Programming, Data Structures, Web Development',
                'duration_text': '4 months',
                'rating': 4.8,
                'description': 'Learn to program and analyze data with Python.  Develop programs to gather, clean, analyze, and visualize data.',
                'price': 'Free',
                'language': 'English'
            },
            {
                'title': 'Machine Learning by Andrew Ng',
                'institution': 'Stanford University',
                'difficulty': 'Intermediate',
                'course_type': 'Course',
                'skills': 'Machine Learning, Python, Statistics, Algorithms',
                'duration_text': '11 weeks',
                'rating': 4.9,
                'description': 'Comprehensive introduction to machine learning, datamining, and statistical pattern recognition.',
                'price': 'Free',
                'language': 'English'
            },
            {
                'title': 'Full-Stack Web Development Bootcamp',
                'institution': 'The Complete Web Developer',
                'difficulty':  'Beginner',
                'course_type': 'Course',
                'skills': 'HTML, CSS, JavaScript, React, Node.js, MongoDB',
                'duration_text': '12 weeks',
                'rating': 4.6,
                'description': 'Complete web development course covering front-end and back-end technologies.',
                'price': '$199',
                'language':  'English'
            },
            {
                'title':  'Data Science Fundamentals',
                'institution': 'IBM',
                'difficulty': 'Beginner',
                'course_type': 'Certificate',
                'skills': 'Data Science, Statistics, Python, R, SQL',
                'duration_text': '10 weeks',
                'rating': 4.3,
                'description': 'Introduction to data science concepts and tools.',
                'price': 'Free',
                'language': 'English'
            },
            {
                'title': 'AWS Cloud Practitioner',
                'institution':  'Amazon Web Services',
                'difficulty': 'Beginner',
                'course_type': 'Certificate',
                'skills': 'AWS, Cloud Computing, DevOps, Infrastructure',
                'duration_text': '6 weeks',
                'rating': 4.4,
                'description': 'Foundational AWS cloud computing concepts and services.',
                'price': 'Free',
                'language':  'English'
            },
            {
                'title':  'Advanced Python Programming',
                'institution': 'MIT',
                'difficulty': 'Advanced',
                'course_type': 'Course',
                'skills': 'Python, Advanced Programming, Design Patterns, Algorithms',
                'duration_text': '14 weeks',
                'rating': 4.9,
                'description': 'Master advanced Python concepts including decorators, generators, metaclasses, and design patterns.',
                'price': '$299',
                'language': 'English'
            },
            {
                'title': 'Digital Marketing Fundamentals',
                'institution': 'Google',
                'difficulty': 'Beginner',
                'course_type': 'Certificate',
                'skills': 'Digital Marketing, SEO, Social Media, Analytics',
                'duration_text': '6 weeks',
                'rating': 4.3,
                'description': 'Comprehensive digital marketing strategies and tools.',
                'price': 'Free',
                'language': 'English'
            },
            {
                'title': 'React.js for Beginners',
                'institution': 'Meta',
                'difficulty': 'Beginner',
                'course_type': 'Course',
                'skills': 'React, JavaScript, Frontend Development, HTML, CSS',
                'duration_text': '6 weeks',
                'rating': 4.4,
                'description': 'Learn React.js from scratch and build modern web applications.',
                'price': 'Free',
                'language': 'English'
            }
        ]
        
        self.courses_df = pd.DataFrame(sample_courses)
        self.logger.info(f"Created sample dataset with {len(sample_courses)} courses")
        
        # Save sample data for future use
        os.makedirs(os.path.dirname(self.data_path), exist_ok=True)
        self.courses_df. to_csv(self.data_path, index=False)
        self.logger.info(f"Saved sample data to {self.data_path}")
    
    def _process_data(self):
        """Process and clean the loaded data."""
        if self.courses_df is None:
            return
        
        # Process duration information
        self._process_duration()
        
        # Clean and standardize columns
        self._clean_data()
    
    def _process_duration(self):
        """Extract and normalize duration information."""
        def extract_duration_weeks(duration_text):
            if pd.isna(duration_text):
                return 8  # Default duration
            
            duration_str = str(duration_text).lower()
            
            # Regular expression to find numbers
            numbers = re.findall(r'\d+\. ?\d*', duration_str)
            if not numbers:
                return 8  # Default
            
            duration_value = float(numbers[0])
            
            # Convert to weeks based on unit
            if 'month' in duration_str:
                return duration_value * 4
            elif 'year' in duration_str:
                return duration_value * 52
            elif 'day' in duration_str:
                return duration_value / 7
            elif 'hour' in duration_str: 
                return duration_value / 40  # Assuming 40 hours per week
            else:    # Assume weeks
                return duration_value
        
        self.courses_df['duration_weeks'] = self.courses_df['duration_text']. apply(extract_duration_weeks)
    
    def _clean_data(self):
        """Clean and standardize the data."""
        # Fill missing values
        self. courses_df['description'] = self.courses_df['description']. fillna('No description available')
        self.courses_df['price'] = self.courses_df['price']. fillna('Free')
        self.courses_df['language'] = self.courses_df['language']. fillna('English')
        
        # Standardize categorical columns
        self.courses_df['difficulty'] = self.courses_df['difficulty']. str.title()
        self.courses_df['course_type'] = self. courses_df['course_type'].str. title()
        
        # Ensure rating is numeric and in valid range
        self. courses_df['rating'] = pd.to_numeric(self.courses_df['rating'], errors='coerce')
        self.courses_df['rating'] = self.courses_df['rating'].clip(1.0, 5.0)
        self.courses_df['rating'] = self. courses_df['rating'].fillna(4.0)
    
    def export_courses(self, courses_df:  pd.DataFrame, filename: str = None) -> str:
        """Export course recommendations to CSV."""
        if filename is None: 
            timestamp = pd.Timestamp.now().strftime("%Y%m%d_%H%M%S")
            filename = f"recommended_courses_{timestamp}. csv"
        
        output_path = os. path.join(config.OUTPUT_DIR, filename)
        os.makedirs(config.OUTPUT_DIR, exist_ok=True)
        
        try:
            courses_df.to_csv(output_path, index=False)
            self.logger. info(f"Exported {len(courses_df)} courses to {output_path}")
            return output_path
        except Exception as e:
            self.logger.error(f"Error exporting courses: {e}")
            return ""