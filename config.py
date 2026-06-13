"""
Configuration settings for the Course Recommendation System.
"""

import os

# Base directories
BASE_DIR = os. path.dirname(os.path. abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')
OUTPUT_DIR = os.path.join(BASE_DIR, 'output')
LOGS_DIR = os.path.join(BASE_DIR, 'logs')

# Data files
DATA_PATH = os.path.join(DATA_DIR, 'courses.csv')
LOG_PATH = os.path.join(LOGS_DIR, 'course_recommender.log')

# Application settings
DEFAULT_MAX_RESULTS = 10
DEFAULT_MIN_RATING = 4.0

# Display settings
DISPLAY_WIDTH = 80
COURSE_DESCRIPTION_LENGTH = 100

# Supported formats
SUPPORTED_DIFFICULTIES = ['Beginner', 'Intermediate', 'Advanced']
SUPPORTED_COURSE_TYPES = ['Course', 'Specialization', 'Certificate', 'Degree']
SUPPORTED_EXPORT_FORMATS = ['csv']

# Quick recommendation categories
QUICK_CATEGORIES = {
    'beginner_python': {'difficulty': 'Beginner', 'skills': ['Python']},
    'machine_learning':  {'skills': ['Machine Learning', 'Data Science']},
    'web_development': {'skills': ['Web Development', 'JavaScript', 'HTML', 'CSS']},
    'data_science': {'skills': ['Data Science', 'Python', 'Statistics']},
    'short_courses':  {'duration_range': (1, 6), 'min_rating': 4.3},
    'high_rated':  {'min_rating': 4.7},
    'specializations': {'course_type': 'Specialization'}
}

# Logging configuration
LOGGING_CONFIG = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'standard': {
            'format': '%(asctime)s [%(levelname)s] %(name)s: %(message)s'
        },
    },
    'handlers': {
        'default': {
            'level': 'INFO',
            'formatter': 'standard',
            'class': 'logging.StreamHandler',
        },
        'file': {
            'level': 'DEBUG',
            'formatter': 'standard',
            'class': 'logging.FileHandler',
            'filename': LOG_PATH,
            'mode': 'a',
        },
    },
    'loggers': {
        '': {
            'handlers': ['default', 'file'],
            'level': 'DEBUG',
            'propagate': False
        }
    }
}