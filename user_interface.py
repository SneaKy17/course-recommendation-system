"""
User Interface - Command-line interface for the course recommendation system.
"""

import pandas as pd
from typing import List, Optional
import logging

class UserInterface:
    """
    Interactive command-line interface for the course recommendation system. 
    """
    
    def __init__(self, recommendation_engine):
        self.engine = recommendation_engine
        self.logger = logging.getLogger(__name__)
        
    def run(self):
        """Main interface loop."""
        print("\n🚀 Course Recommendation System Ready!")
        
        while True: 
            self._display_menu()
            choice = input("\nEnter your choice (1-8): ").strip()
            
            try:
                if choice == '1': 
                    self._personalized_recommendations()
                elif choice == '2':
                    self._search_by_keywords()
                elif choice == '3': 
                    self._browse_by_category()
                elif choice == '4': 
                    self._view_statistics()
                elif choice == '5': 
                    self._export_recommendations()
                elif choice == '6':
                    self._quick_recommendations()
                elif choice == '7': 
                    self._help()
                elif choice == '8':
                    print("\n👋 Thank you for using the Course Recommendation System!")
                    print("Happy learning! 📚")
                    break
                else: 
                    print("\n❌ Invalid choice. Please enter a number between 1-8.")
                    
            except KeyboardInterrupt: 
                print("\n\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"\n❌ An error occurred: {e}")
                self.logger.error(f"Interface error: {e}")
                
            input("\nPress Enter to continue...")
    
    def _display_menu(self):
        """Display the main menu."""
        print("\n" + "="*60)
        print("🎓 COURSE RECOMMENDATION SYSTEM")
        print("="*60)
        print("1. 🎯 Get Personalized Recommendations")
        print("2. 🔍 Search Courses by Keywords")
        print("3. 📚 Browse by Category")
        print("4. 📊 View Dataset Statistics")
        print("5. 💾 Export Recommendations")
        print("6. ⚡ Quick Recommendations")
        print("7. ❓ Help")
        print("8. 🚪 Exit")
        print("="*60)
    
    def _personalized_recommendations(self):
        """Get personalized course recommendations."""
        print("\n🎯 Personalized Course Recommendations")
        print("-" * 40)
        
        # Collect user preferences
        difficulty = self._get_difficulty_preference()
        skills = self._get_skills_preference()
        duration = self._get_duration_preference()
        min_rating = self._get_rating_preference()
        
        # Get recommendations
        recommendations = self.engine.recommend_by_criteria(
            difficulty=difficulty,
            skills=skills,
            duration_range=duration,
            min_rating=min_rating,
            max_results=10
        )
        
        self._display_courses(recommendations, "🎯 Your Personalized Recommendations")
    
    def _search_by_keywords(self):
        """Search courses by keywords."""
        print("\n🔍 Search Courses by Keywords")
        print("-" * 30)
        
        keywords_input = input("Enter keywords (comma-separated): ").strip()
        if not keywords_input:
            print("❌ No keywords entered.")
            return
            
        keywords = [k.strip() for k in keywords_input.split(',') if k.strip()]
        
        results = self.engine. recommend_by_keywords(keywords, max_results=10)
        self._display_courses(results, f"🔍 Search Results for: {', '.join(keywords)}")
    
    def _browse_by_category(self):
        """Browse courses by predefined categories."""
        print("\n📚 Browse by Category")
        print("-" * 20)
        
        categories = {
            '1': ('beginner_python', 'Python for Beginners'),
            '2': ('machine_learning', 'Machine Learning'),
            '3':  ('web_development', 'Web Development'),
            '4':  ('data_science', 'Data Science'),
            '5':  ('short_courses', 'Short Courses (1-6 weeks)'),
            '6': ('high_rated', 'Highly Rated Courses (4.7+)'),
        }
        
        for key, (_, name) in categories.items():
            print(f"{key}.  {name}")
        
        choice = input("\nSelect a category (1-6): ").strip()
        
        if choice in categories:
            category_key, category_name = categories[choice]
            recommendations = self.engine. get_quick_recommendations(category_key)
            self._display_courses(recommendations, f"📚 {category_name}")
        else:
            print("❌ Invalid category selection.")
    
    def _view_statistics(self):
        """Display dataset statistics."""
        print("\n📊 Dataset Statistics")
        print("-" * 20)
        
        stats = self.engine.get_statistics()
        
        if not stats:
            print("❌ No statistics available.")
            return
        
        print(f"📈 Total Courses: {stats. get('total_courses', 0)}")
        print(f"⭐ Average Rating:  {stats.get('avg_rating', 0)}")
        print(f"⏱️  Average Duration: {stats. get('avg_duration_weeks', 0)} weeks")
        
        print("\n🎓 Difficulty Distribution:")
        for difficulty, count in stats. get('difficulty_distribution', {}).items():
            print(f"  • {difficulty}: {count} courses")
        
        print("\n📚 Course Type Distribution:")
        for course_type, count in stats.get('course_type_distribution', {}).items():
            print(f"  • {course_type}: {count} courses")
        
        print("\n🏛️  Top Institutions:")
        for institution, count in stats. get('top_institutions', {}).items():
            print(f"  • {institution}: {count} courses")
    
    def _export_recommendations(self):
        """Export the last recommendations to CSV."""
        print("\n💾 Export Recommendations")
        print("-" * 25)
        
        # Get some recommendations to export
        recommendations = self.engine. get_quick_recommendations('high_rated')
        
        if recommendations. empty:
            print("❌ No recommendations to export.")
            return
        
        try:
            filename = self. engine.data_processor.export_courses(recommendations)
            if filename:
                print(f"✅ Recommendations exported to: {filename}")
            else:
                print("❌ Failed to export recommendations.")
        except Exception as e:
            print(f"❌ Export error: {e}")
    
    def _quick_recommendations(self):
        """Show quick recommendation options."""
        print("\n⚡ Quick Recommendations")
        print("-" * 25)
        
        options = {
            '1':  ('beginner_python', '🐍 Python for Beginners'),
            '2': ('machine_learning', '🤖 Machine Learning'),
            '3':  ('high_rated', '⭐ Highest Rated'),
            '4': ('short_courses', '⚡ Quick Courses'),
        }
        
        for key, (_, name) in options.items():
            print(f"{key}. {name}")
        
        choice = input("\nSelect an option (1-4): ").strip()
        
        if choice in options: 
            option_key, option_name = options[choice]
            recommendations = self.engine. get_quick_recommendations(option_key)
            self._display_courses(recommendations, f"⚡ {option_name}")
        else: 
            print("❌ Invalid option selection.")
    
    def _help(self):
        """Display help information."""
        print("\n❓ Help - Course Recommendation System")
        print("-" * 45)
        print("This system helps you find the perfect online courses!")
        print()
        print("🎯 Personalized Recommendations:")
        print("   Get courses tailored to your preferences")
        print()
        print("🔍 Keyword Search:")
        print("   Search for courses by topic, skill, or technology")
        print()
        print("📚 Browse Categories:")
        print("   Explore courses in popular categories")
        print()
        print("📊 Statistics:")
        print("   View information about the course database")
        print()
        print("💡 Tips:")
        print("   • Be specific with your preferences for better results")
        print("   • Try different keyword combinations")
        print("   • Check course difficulty levels")
        print("   • Look at ratings and duration")
    
    def _get_difficulty_preference(self):
        """Get user's difficulty preference."""
        print("\n🎓 Select difficulty level:")
        print("1. Beginner")
        print("2. Intermediate") 
        print("3. Advanced")
        print("4. Any")
        
        choice = input("Choose (1-4): ").strip()
        difficulty_map = {'1': 'Beginner', '2': 'Intermediate', '3': 'Advanced', '4': None}
        return difficulty_map.get(choice)
    
    def _get_skills_preference(self):
        """Get user's skills preference."""
        skills_input = input("\n💡 Enter skills you want to learn (comma-separated, or press Enter to skip): ").strip()
        if skills_input:
            return [skill.strip() for skill in skills_input.split(',') if skill.strip()]
        return None
    
    def _get_duration_preference(self):
        """Get user's duration preference."""
        print("\n⏱️  Preferred course duration:")
        print("1. Short (1-4 weeks)")
        print("2. Medium (5-12 weeks)")
        print("3. Long (13+ weeks)")
        print("4. Any")
        
        choice = input("Choose (1-4): ").strip()
        duration_map = {
            '1':  (1, 4),
            '2': (5, 12),
            '3': (13, 52),
            '4': None
        }
        return duration_map.get(choice)
    
    def _get_rating_preference(self):
        """Get user's minimum rating preference."""
        print("\n⭐ Minimum rating:")
        print("1. Any rating")
        print("2. Good (4.0+)")
        print("3. Excellent (4.5+)")
        
        choice = input("Choose (1-3): ").strip()
        rating_map = {'1': None, '2': 4.0, '3': 4.5}
        return rating_map.get(choice)
    
    def _display_courses(self, courses_df:  pd.DataFrame, title: str):
        """Display course recommendations."""
        print(f"\n{title}")
        print("=" * len(title))
        
        if courses_df.empty:
            print("❌ No courses found matching your criteria.")
            print("💡 Try adjusting your preferences or search terms.")
            return
        
        for idx, course in courses_df. iterrows():
            print(f"\n📚 {course['title']}")
            print(f"🏛️  Institution: {course['institution']}")
            print(f"🎓 Difficulty: {course['difficulty']}")
            print(f"⭐ Rating:  {course['rating']}/5.0")
            print(f"⏱️  Duration: {course. get('duration_weeks', 'N/A')} weeks")
            print(f"💡 Skills: {course['skills']}")
            print(f"📝 Description: {course['description'][: 100]}...")
            print("-" * 50)
        
        print(f"\n✅ Found {len(courses_df)} courses")