#!/usr/bin/env python3
"""
Simple test script for the recommendation system
"""
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_basic_imports():
    """Test basic imports"""
    try:
        import pandas as pd
        print("✓ Pandas imported successfully")

        import numpy as np
        print("✓ NumPy imported successfully")

        from sklearn.preprocessing import StandardScaler, LabelEncoder
        print("✓ Scikit-learn imported successfully")

        from sklearn.metrics.pairwise import cosine_similarity
        print("✓ Cosine similarity imported successfully")

        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False

def test_data_loading():
    """Test data loading"""
    try:
        import pandas as pd

        df = pd.read_csv('sample_data.csv')
        print(f"✓ Loaded {len(df)} properties from sample data")

        # Check required columns
        required_columns = ['id', 'location', 'property_type', 'area_sqft', 'bedrooms', 'bathrooms', 'price']
        for col in required_columns:
            if col in df.columns:
                print(f"✓ Column '{col}' found")
            else:
                print(f"✗ Column '{col}' missing")
                return False

        return True
    except Exception as e:
        print(f"✗ Data loading error: {e}")
        return False

def test_recommendation_engine():
    """Test the recommendation engine"""
    try:
        from ml.recommendation_engine import PropertyRecommendationEngine

        engine = PropertyRecommendationEngine('sample_data.csv')
        df = engine.load_and_preprocess_data()

        print(f"✓ Recommendation engine loaded {len(df)} properties")

        # Test user preferences
        user_input = {
            'location': 'RS Puram',
            'property_type': 'Flat',
            'min_budget': 4000000,
            'max_budget': 6000000,
            'bedrooms': 2,
            'bathrooms': 2
        }

        preferences = engine.get_user_preferences(user_input)
        print(f"✓ User preferences extracted: {preferences}")

        # Test filtering
        filtered_df = engine.filter_properties_by_preferences(preferences)
        print(f"✓ Filtered to {len(filtered_df)} properties")

        # Test recommendations
        recommendations = engine.get_recommendations(user_input, top_n=3)
        print(f"✓ Got {len(recommendations)} recommendations")

        return True
    except Exception as e:
        print(f"✗ Recommendation engine error: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_api_endpoints():
    """Test API endpoints"""
    try:
        from app import app

        with app.test_client() as client:
            # Test locations endpoint
            response = client.get('/recommendations/api/locations')
            if response.status_code == 200:
                data = response.get_json()
                if data.get('success'):
                    print(f"✓ Locations API returned {len(data.get('locations', []))} locations")
                else:
                    print("✗ Locations API returned error")
                    return False
            else:
                print(f"✗ Locations API returned status {response.status_code}")
                return False

            # Test property types endpoint
            response = client.get('/recommendations/api/property-types')
            if response.status_code == 200:
                data = response.get_json()
                if data.get('success'):
                    print(f"✓ Property types API returned {len(data.get('property_types', []))} types")
                else:
                    print("✗ Property types API returned error")
                    return False
            else:
                print(f"✗ Property types API returned status {response.status_code}")
                return False

        return True
    except Exception as e:
        print(f"✗ API test error: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Testing Hunter Properties Recommendation System")
    print("=" * 50)

    tests = [
        ("Basic Imports", test_basic_imports),
        ("Data Loading", test_data_loading),
        ("Recommendation Engine", test_recommendation_engine),
        ("API Endpoints", test_api_endpoints)
    ]

    passed = 0
    total = len(tests)

    for test_name, test_func in tests:
        print(f"\n🔍 Running {test_name}...")
        if test_func():
            passed += 1
            print(f"✅ {test_name} PASSED")
        else:
            print(f"❌ {test_name} FAILED")

    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")

    if passed == total:
        print("🎉 All tests passed! The recommendation system is working correctly.")
        return 0
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
