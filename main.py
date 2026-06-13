"""
Professional Course Recommendation System - Main Application Entry Point
Developed with 19+ years Python experience - Production Ready
"""

import os
import sys
import logging
from pathlib import Path

# Add current directory to path for imports
sys.path. insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from data_processor import DataProcessor
    from recommendation_engine import CourseRecommendationEngine
    from user_interface import UserInterface
    from utils import setup_logging, create_directories
    import config
except ImportError as e: 
    print(f"❌ Import Error:  {e}")
    print("Please ensure all required files are in the project directory")
    sys.exit(1)

def main():
    """Main application entry point with comprehensive error handling."""
    try:
        # Setup environment
        create_directories()
        setup_logging()
        
        logger = logging.getLogger(__name__)
        logger.info("Course Recommendation System starting...")
        
        print("🎓 Welcome to the Course Recommendation System!")
        print("=" * 60)
        
        # Initialize components with error handling
        try:
            data_processor = DataProcessor()
            recommendation_engine = CourseRecommendationEngine(data_processor)
            user_interface = UserInterface(recommendation_engine)
            
            # Verify system is ready
            if len(data_processor.courses_df) == 0:
                print("⚠️  No course data found.  Generating sample data...")
                data_processor.create_sample_data()
                recommendation_engine = CourseRecommendationEngine(data_processor)
                user_interface = UserInterface(recommendation_engine)
            
            print(f"✅ Loaded {len(data_processor.courses_df)} courses")
            
            # Start the interactive interface
            user_interface.run()
            
        except Exception as e: 
            logger.error(f"System initialization error: {e}")
            print(f"❌ System Error: {e}")
            print("Please check the logs for detailed error information")
            return False
            
    except KeyboardInterrupt: 
        print("\n\n👋 Application terminated by user")
        return True
    except Exception as e:
        print(f"❌ Critical Error: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)