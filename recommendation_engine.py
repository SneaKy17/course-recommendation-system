"""
Course Recommendation Engine - Core recommendation logic and algorithms.  
"""

import pandas as pd
import numpy as np
from typing import List, Dict, Tuple, Optional, Any
from datetime import datetime
import logging

class CourseRecommendationEngine:
    """
    Advanced course recommendation engine with multiple filtering strategies.
    """
    
    def __init__(self, data_processor):
        self.data_processor = data_processor
        self. courses_df = data_processor.courses_df
        self. logger = logging.getLogger(__name__)
        
    def recommend_by_criteria(self,
                            difficulty: Optional[str] = None,
                            course_type: Optional[str] = None,
                            skills:  Optional[List[str]] = None,
                            duration_range: Optional[Tuple[int, int]] = None,
                            min_rating:  Optional[float] = None,
                            institution: Optional[str] = None,
                            max_results:  int = 10) -> pd.DataFrame:
        """
        Recommend courses based on multiple criteria.
        """
        
        if self.courses_df is None or len(self.courses_df) == 0:
            self. logger.warning("No course data available")
            return pd. DataFrame()
        
        filtered_courses = self. courses_df. copy()
        filters_applied = []
        
        # Apply difficulty filter
        if difficulty:
            difficulty_lower = difficulty.lower()
            if difficulty_lower == 'beginner':
                filtered_courses = filtered_courses[
                    filtered_courses['difficulty']. str.lower() == 'beginner'
                ]
            elif difficulty_lower == 'intermediate':
                filtered_courses = filtered_courses[
                    filtered_courses['difficulty'].str.lower() == 'intermediate'
                ]
            elif difficulty_lower == 'advanced':  
                filtered_courses = filtered_courses[
                    filtered_courses['difficulty']. str.lower().isin(['advanced', 'intermediate'])
                ]
            filters_applied.append(f"difficulty:  {difficulty}")
        
        # Apply course type filter
        if course_type: 
            filtered_courses = filtered_courses[
                filtered_courses['course_type'].str.lower() == course_type.lower()
            ]
            filters_applied.append(f"course_type:  {course_type}")
        
       # Apply skills filter
        if skills: 
            skills_filter = pd.Series([False] * len(filtered_courses), index=filtered_courses.index)
        for skill in skills:   
                skill_match = filtered_courses['skills'].str.contains(
                    skill, case=False, na=False
                )
                skills_filter |= skill_match
                filtered_courses = filtered_courses[skills_filter]
        
        # Apply duration filter
        if duration_range:
            min_duration, max_duration = duration_range
            filtered_courses = filtered_courses[
                (filtered_courses['duration_weeks'] >= min_duration) &
                (filtered_courses['duration_weeks'] <= max_duration)
            ]
            filters_applied. append(f"duration: {min_duration}-{max_duration} weeks")
        
        # Apply rating filter
        if min_rating:
            filtered_courses = filtered_courses[
                filtered_courses['rating'] >= min_rating
            ]
            filters_applied.append(f"min_rating: {min_rating}")
        
        # Apply institution filter
        if institution:
            filtered_courses = filtered_courses[
                filtered_courses['institution'].str.contains(
                    institution, case=False, na=False
                )
            ]
            filters_applied. append(f"institution: {institution}")
        
        self.logger.info(f"Applied filters: {', '. join(filters_applied)}")
        self.logger.info(f"Found {len(filtered_courses)} matching courses")
        
        # If no results, provide fallback recommendations
        if len(filtered_courses) == 0:
            self.logger.warning("No courses match criteria, providing fallback recommendations")
            filtered_courses = self. courses_df.nlargest(max_results, 'rating')
        
        # Sort by rating and return top results
        result = filtered_courses.nlargest(max_results, 'rating')
        return result
    
    def recommend_by_keywords(self, keywords: List[str], max_results: int = 10) -> pd.DataFrame:
        """Search courses by keywords in title, description, or skills."""
        if not keywords or self.courses_df is None:
            return pd.DataFrame()
        
        keyword_matches = pd.Series([False] * len(self. courses_df))
        
        for keyword in keywords:
            title_match = self. courses_df['title'].str.contains(keyword, case=False, na=False)
            desc_match = self. courses_df['description'].str.contains(keyword, case=False, na=False)
            skills_match = self.courses_df['skills'].str.contains(keyword, case=False, na=False)
            keyword_matches |= (title_match | desc_match | skills_match)
        
        results = self.courses_df[keyword_matches].nlargest(max_results, 'rating')
        self.logger.info(f"Keyword search for {keywords} returned {len(results)} courses")
        return results
    
    def get_statistics(self) -> Dict[str, Any]:  
        """Get comprehensive dataset statistics."""
        if self.courses_df is None or len(self.courses_df) == 0:
            return {}
        
        stats = {
            'total_courses': len(self.courses_df),
            'avg_rating': round(self.courses_df['rating'].mean(), 2),
            'avg_duration_weeks': round(self.courses_df['duration_weeks']. mean(), 1),
            'difficulty_distribution': self.courses_df['difficulty'].value_counts().to_dict(),
            'course_type_distribution': self.courses_df['course_type'].value_counts().to_dict(),
            'top_institutions': self.courses_df['institution'].value_counts().head(5).to_dict()
        }
        
        return stats

    def get_quick_recommendations(self, category_key: str, max_results:  int = 10) -> pd.DataFrame:
        """Get quick recommendations based on predefined categories."""
        from utils import get_quick_recommendation_criteria
        
        criteria = get_quick_recommendation_criteria(category_key)
        
        if not criteria: 
            # Fallback to high-rated courses
            return self.courses_df. nlargest(max_results, 'rating')
        
        return self.recommend_by_criteria(
            difficulty=criteria.get('difficulty'),
            course_type=criteria.get('course_type'),
            skills=criteria. get('skills'),
            duration_range=criteria.get('duration_range'),
            min_rating=criteria.get('min_rating'),
            max_results=max_results
        )