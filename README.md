# 🎓 Course Recommendation System

A comprehensive Python-based course recommendation system that helps users find the perfect online courses based on their preferences and learning goals.

## 📋 Features

- **Personalized Recommendations**: Get course suggestions based on difficulty, skills, duration, and rating preferences
- **Keyword Search**: Find courses by searching for specific topics or technologies
- **Category Browsing**:  Explore courses in predefined categories like Python, Machine Learning, Web Development
- **Advanced Filtering**: Filter by institution, course type, duration, and minimum rating
- **Export Functionality**: Save recommendations to CSV files for later reference
- **Comprehensive Statistics**: View detailed information about the course database
- **Interactive CLI**: User-friendly command-line interface with clear navigation

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. **Download/Clone the project** to your computer
2. **Navigate to the project directory**: 
   ```bash
   cd course-recommendation-system
   ```

3. **Install required packages**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**:
   ```bash
   python main.py
   ```

## 📁 Project Structure

```
course-recommendation-system/
├── main. py                    # Main application entry point
├── recommendation_engine.py   # Core recommendation algorithms
├── data_processor.py         # Data loading and processing
├── user_interface.py         # Interactive command-line interface
├── config.py                 # Configuration settings
├── utils.py                  # Utility functions
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── data/                     # Course data files
│   └── courses.csv           # Course dataset (auto-generated)
├── output/                   # Exported recommendations
└── logs/                     # Application logs
```

## 💡 How to Use

### 1. Personalized Recommendations
- Select difficulty level (Beginner, Intermediate, Advanced)
- Specify skills you want to learn
- Choose preferred course duration
- Set minimum rating threshold

### 2. Keyword Search
- Enter keywords separated by commas
- Search across course titles, descriptions, and skills
- Get relevant results ranked by rating

### 3. Browse Categories
- **Python for Beginners**:  Courses focused on Python programming
- **Machine Learning**: AI and ML related courses
- **Web Development**: Frontend and backend development
- **Data Science**: Data analysis and visualization
- **Short Courses**: Quick learning options (1-6 weeks)
- **Highly Rated**: Top-rated courses (4.7+ stars)

### 4. Export Recommendations
- Save any recommendation list to CSV
- Files are automatically timestamped
- Stored in the `output/` directory

## 📊 Sample Dataset

The system comes with a curated sample dataset including: 

- **Python Programming** courses from University of Michigan
- **Machine Learning** by Andrew Ng (Stanford)
- **Full-Stack Web Development** bootcamps
- **Data Science** fundamentals from IBM
- **AWS Cloud** practitioner courses
- **Digital Marketing** from Google
- **React. js** development from Meta

## 🔧 Configuration

Modify `config.py` to customize: 

- File paths and directories
- Default filtering parameters
- Display settings
- Quick recommendation categories
- Logging configuration

## 📝 Example Usage

```python
# Example:  Get Python courses for beginners
recommendations = engine.recommend_by_criteria(
    difficulty='Beginner',
    skills=['Python'],
    duration_range=(1, 12),
    min_rating=4.0
)

# Example: Search for machine learning courses
results = engine.recommend_by_keywords(['machine learning', 'AI'])
```

## 🚨 Troubleshooting

### Common Issues

**"ModuleNotFoundError"**
- Ensure you've installed requirements:  `pip install -r requirements.txt`

**"No courses found"**
- Try adjusting your filter criteria
- Check if the sample data loaded correctly

**"Permission denied"**
- Make sure you have write permissions in the project directory
- Try running as administrator if needed

### Logs

Check `logs/course_recomm`
