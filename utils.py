"""
Utility functions for the Course Recommendation System. 
"""

import os
import logging
import logging.config
from typing import Dict, Any
import config

def setup_logging():
    """Setup logging configuration."""
    # Ensure logs directory exists
    os.makedirs(config.LOGS_DIR, exist_ok=True)
    
    # Setup logging
    logging. config.dictConfig(config.LOGGING_CONFIG)
    
    logger = logging.getLogger(__name__)
    logger.info("Logging initialized successfully")

def create_directories():
    """Create necessary directories if they don't exist."""
    directories = [config.DATA_DIR, config.OUTPUT_DIR, config. LOGS_DIR]
    
    for directory in directories:
        try: 
            os.makedirs(directory, exist_ok=True)
        except Exception as e:
            print(f"Warning: Could not create directory {directory}: {e}")

def validate_rating(rating: float) -> float:
    """Validate and normalize rating value."""
    if rating is None:
        return 4.0
    
    try:
        rating = float(rating)
        return max(1.0, min(5.0, rating))
    except (ValueError, TypeError):
        return 4.0

def validate_duration(duration: int) -> int:
    """Validate and normalize duration value."""
    if duration is None: 
        return 8
    
    try: 
        duration = int(duration)
        return max(1, min(104, duration))  # 1 week to 2 years
    except (ValueError, TypeError):
        return 8

def format_course_display(course: Dict[str, Any]) -> str:
    """Format course information for display."""
    title = course.get('title', 'Unknown Course')
    institution = course.get('institution', 'Unknown')
    rating = course.get('rating', 0)
    difficulty = course.get('difficulty', 'Unknown')
    
    return f"📚 {title} | 🏛️ {institution} | ⭐ {rating}/5 | 🎓 {difficulty}"

def truncate_text(text: str, max_length: int = 100) -> str:
    """Truncate text to specified length."""
    if len(text) <= max_length: 
        return text
    return text[:max_length-3] + "..."

def get_quick_recommendation_criteria(category_key: str) -> Dict[str, Any]:
    """Get criteria for quick recommendations."""
    return config.QUICK_CATEGORIES.get(category_key, {})

def validate_skills_list(skills:  str) -> list:
    """Validate and clean skills list from string input."""
    if not skills:
        return []
    
    # Split by comma and clean each skill
    skills_list = []
    for skill in skills. split(','):
        cleaned_skill = skill. strip()
        if cleaned_skill: 
            skills_list. append(cleaned_skill)
    
    return skills_list

def format_duration_display(weeks: float) -> str:
    """Format duration for display."""
    if weeks <= 0:
        return "Duration not specified"
    elif weeks == 1:
        return "1 week"
    elif weeks < 4:
        return f"{int(weeks)} weeks"
    elif weeks < 52:
        months = weeks / 4
        if months < 2:
            return f"{weeks:. 0f} weeks"
        else: 
            return f"{months:. 1f} months"
    else: 
        years = weeks / 52
        return f"{years:.1f} years"

def clean_filename(filename: str) -> str:
    """Clean filename for safe file operations."""
    import re
    # Remove invalid characters
    cleaned = re.sub(r'[<>:"/\\|?*]', '', filename)
    # Replace spaces with underscores
    cleaned = cleaned.replace(' ', '_')
    return cleaned

def get_file_size(filepath: str) -> str:
    """Get human-readable file size."""
    try: 
        size_bytes = os.path.getsize(filepath)
        if size_bytes < 1024:
            return f"{size_bytes} B"
        elif size_bytes < 1024**2:
            return f"{size_bytes/1024:.1f} KB"
        elif size_bytes < 1024**3:
            return f"{size_bytes/(1024**2):.1f} MB"
        else: 
            return f"{size_bytes/(1024**3):.1f} GB"
    except OSError:
        return "Unknown size"

def print_separator(char: str = "-", length: int = 50):
    """Print a separator line."""
    print(char * length)

def print_header(text: str, char: str = "="):
    """Print a formatted header."""
    length = len(text) + 4
    print(char * length)
    print(f"  {text}  ")
    print(char * length)

def safe_get(dictionary: dict, key:  str, default: Any = "N/A"):
    """Safely get value from dictionary with default."""
    return dictionary.get(key, default) if dictionary else default

def format_price(price: str) -> str:
    """Format price for display."""
    if not price or price. lower() in ['free', '0', 'none', 'null']:
        return "🆓 Free"
    elif price.startswith('$'):
        return f"💰 {price}"
    else:
        return f"💰 ${price}"

def calculate_completion_time(duration_weeks: float, hours_per_week:  int = 5) -> str:
    """Calculate estimated completion time based on study hours."""
    if duration_weeks <= 0:
        return "Time varies"
    
    total_hours = duration_weeks * hours_per_week
    
    if total_hours < 10:
        return f"~{total_hours:. 0f} hours"
    elif total_hours < 40:
        return f"~{total_hours:. 0f} hours ({hours_per_week}h/week)"
    else:
        return f"~{duration_weeks:.0f} weeks ({hours_per_week}h/week)"