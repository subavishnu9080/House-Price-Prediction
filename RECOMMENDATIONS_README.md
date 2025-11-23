# Smart Property Recommendation System

## Overview

The Smart Property Recommendation System is an AI-powered feature that provides personalized property suggestions based on user preferences. It uses machine learning algorithms to analyze property data and recommend the most suitable options for buyers.

## Features

### 🎯 Personalized Recommendations
- **Location-based filtering**: Filter properties by preferred locations in Coimbatore
- **Budget optimization**: Find properties within your specified budget range
- **Property type matching**: Recommend flats, apartments, houses, villas, etc.
- **Size and configuration**: Match based on bedrooms, bathrooms, and area requirements

### 📊 Market Insights
- **Location statistics**: Average prices and property counts by location
- **Property type analytics**: Market trends for different property types
- **Real-time data**: Live statistics from the current property database

### 🔍 Advanced Filtering
- **Multi-criteria search**: Combine multiple preferences for precise matching
- **Similarity scoring**: AI-powered matching scores for each recommendation
- **Smart fallbacks**: Intelligent suggestions when exact matches aren't available

## Technical Architecture

### Core Components

#### 1. Recommendation Engine (`ml/recommendation_engine.py`)
- **PropertyRecommendationEngine**: Main class for handling recommendations
- **Data preprocessing**: Normalization and encoding of categorical features
- **Similarity calculation**: Cosine similarity for property matching
- **Filtering system**: Multi-criteria property filtering

#### 2. API Routes (`routes/recommendations.py`)
- **RESTful endpoints**: Clean API for frontend integration
- **Error handling**: Comprehensive error management
- **Data validation**: Input validation and sanitization

#### 3. Frontend Interface (`templates/recommendations.html`)
- **Interactive form**: User-friendly preference input
- **Real-time results**: Dynamic property display
- **Responsive design**: Mobile and desktop optimized

### Machine Learning Features

#### Similarity Algorithm
- **Cosine similarity**: Measures similarity between property features
- **Feature weighting**: Different importance levels for various features
- **Dimensionality reduction**: Efficient similarity calculation

#### Data Processing
- **Feature engineering**: Creation of derived features (price per sq.ft)
- **Normalization**: Standard scaling for consistent comparisons
- **Encoding**: Label encoding for categorical variables

## API Endpoints

### Get Recommendations
```http
POST /recommendations/api/recommend
Content-Type: application/json

{
    "location": "RS Puram",
    "property_type": "Flat",
    "min_budget": 4000000,
    "max_budget": 6000000,
    "bedrooms": 2,
    "bathrooms": 2,
    "min_area": 1000,
    "max_area": 1500
}
```

**Response:**
```json
{
    "success": true,
    "recommendations": [
        {
            "id": "1",
            "location": "RS Puram",
            "property_type": "Flat",
            "area_sqft": 1200,
            "bedrooms": 2,
            "bathrooms": 2,
            "price": 4500000,
            "price_per_sqft": 3750,
            "description": "Beautiful 2BHK flat...",
            "match_score": 95.2
        }
    ],
    "total_found": 1
}
```

### Get Available Locations
```http
GET /recommendations/api/locations
```

### Get Property Types
```http
GET /recommendations/api/property-types
```

### Get Location Statistics
```http
GET /recommendations/api/stats/locations
```

### Get Property Type Statistics
```http
GET /recommendations/api/stats/property-types
```

## Usage Examples

### Basic Usage
```python
from ml.recommendation_engine import get_property_recommendations

# Simple recommendation request
user_preferences = {
    'location': 'RS Puram',
    'property_type': 'Flat',
    'min_budget': 4000000,
    'max_budget': 6000000
}

recommendations = get_property_recommendations(user_preferences, top_n=5)
```

### Advanced Filtering
```python
# Detailed user preferences
detailed_preferences = {
    'location': 'Saibaba Colony',
    'property_type': 'Apartment',
    'min_budget': 5000000,
    'max_budget': 8000000,
    'bedrooms': 3,
    'bathrooms': 2,
    'min_area': 1200,
    'max_area': 1800
}

recommendations = get_property_recommendations(detailed_preferences, top_n=10)
```

### Market Analysis
```python
from ml.recommendation_engine import get_location_stats, get_property_type_stats

# Get location-wise statistics
location_stats = get_location_stats()
print(f"Most expensive location: {max(location_stats, key=lambda x: x['avg_price'])}")

# Get property type statistics
property_stats = get_property_type_stats()
print(f"Most popular property type: {max(property_stats, key=lambda x: x['property_count'])}")
```

## Installation and Setup

### Prerequisites
- Python 3.8+
- Flask
- pandas
- scikit-learn
- numpy
- joblib

### Installation
```bash
pip install -r requirements.txt
```

### Running the Application
```bash
python app.py
```

### Accessing the Recommendation System
1. Navigate to `http://localhost:5000/recommendations`
2. Fill in your property preferences
3. Click "Get Recommendations" to see personalized results

## Configuration

### Model Configuration
The recommendation engine can be configured by modifying the `PropertyRecommendationEngine` class:

```python
# Custom similarity weights
feature_weights = {
    'location': 0.3,
    'property_type': 0.2,
    'price': 0.2,
    'area': 0.15,
    'bedrooms': 0.1,
    'bathrooms': 0.05
}
```

### Database Integration
For production use, integrate with a database:

```python
# Example database integration
def load_properties_from_db():
    # Connect to database
    # Fetch property data
    # Return as DataFrame
    pass
```

## Testing

### Running Tests
```bash
python -m pytest tests/test_recommendations.py -v
```

### Test Coverage
- Unit tests for recommendation engine
- API endpoint testing
- Data preprocessing validation
- Similarity calculation verification

## Performance Optimization

### Caching
- **Redis caching**: Cache frequent queries
- **Model caching**: Cache trained models
- **Result caching**: Cache recommendation results

### Database Optimization
- **Indexing**: Add indexes on frequently queried columns
- **Query optimization**: Optimize database queries
- **Connection pooling**: Use connection pooling for better performance

### Algorithm Optimization
- **Approximate nearest neighbors**: Use ANN for large datasets
- **Dimensionality reduction**: Apply PCA for high-dimensional data
- **Batch processing**: Process recommendations in batches

## Future Enhancements

### Planned Features
- **User preference learning**: Learn from user behavior
- **Collaborative filtering**: User-based recommendations
- **Image similarity**: Visual property matching
- **Real-time updates**: Live property availability
- **Mobile app integration**: Native mobile recommendations

### Advanced Analytics
- **Predictive pricing**: Future price predictions
- **Market trend analysis**: Historical trend analysis
- **Investment scoring**: ROI-based recommendations

## Troubleshooting

### Common Issues

#### No Recommendations Found
- **Solution**: Broaden your search criteria
- **Check**: Ensure budget ranges are realistic for the location

#### Poor Match Quality
- **Solution**: Provide more specific preferences
- **Check**: Verify location and property type spellings

#### Slow Performance
- **Solution**: Check database indexes
- **Optimize**: Consider caching frequently accessed data

### Debug Mode
Enable debug mode for detailed logging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## Contributing

### Development Guidelines
1. Follow PEP 8 style guidelines
2. Write comprehensive tests for new features
3. Update documentation for API changes
4. Use type hints for better code documentation

### Code Review Process
1. Create feature branch
2. Implement changes with tests
3. Submit pull request
4. Code review and approval
5. Merge to main branch

## Support

For technical support or questions:
- **Email**: support@hunterproperties.com
- **Documentation**: See inline code documentation
- **Issues**: Report bugs via GitHub issues

---

## License

This recommendation system is part of the Hunter Properties platform and is proprietary software.

© 2024 Hunter Properties. All rights reserved.
