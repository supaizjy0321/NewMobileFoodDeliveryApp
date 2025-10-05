import unittest
from unittest import mock
import sys
import os

# Add the current directory to the path to import the modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from Restaurant_Browsing import RestaurantBrowsing, RestaurantDatabase, RestaurantSearch


class TestRestaurantDatabase(unittest.TestCase):
    """Enhanced unit tests for the RestaurantDatabase class."""
    
    def setUp(self):
        """Set up test environment."""
        self.database = RestaurantDatabase()
    
    def test_database_initialization(self):
        """Test database initialization with sample data."""
        restaurants = self.database.get_restaurants()
        self.assertIsInstance(restaurants, list)
        self.assertGreater(len(restaurants), 0)
        
        # Check that all restaurants have required fields
        for restaurant in restaurants:
            self.assertIn("name", restaurant)
            self.assertIn("cuisine", restaurant)
            self.assertIn("location", restaurant)
            self.assertIn("rating", restaurant)
            self.assertIn("price_range", restaurant)
            self.assertIn("delivery", restaurant)
    
    def test_get_restaurants_returns_list(self):
        """Test that get_restaurants returns a list."""
        restaurants = self.database.get_restaurants()
        self.assertIsInstance(restaurants, list)
    
    def test_restaurant_data_structure(self):
        """Test that restaurant data has correct structure."""
        restaurants = self.database.get_restaurants()
        sample_restaurant = restaurants[0]
        
        # Check data types
        self.assertIsInstance(sample_restaurant["name"], str)
        self.assertIsInstance(sample_restaurant["cuisine"], str)
        self.assertIsInstance(sample_restaurant["location"], str)
        self.assertIsInstance(sample_restaurant["rating"], (int, float))
        self.assertIsInstance(sample_restaurant["price_range"], str)
        self.assertIsInstance(sample_restaurant["delivery"], bool)


class TestRestaurantBrowsing(unittest.TestCase):
    """Enhanced unit tests for the RestaurantBrowsing class."""
    
    def setUp(self):
        """Set up test environment."""
        self.database = RestaurantDatabase()
        self.browsing = RestaurantBrowsing(self.database)
    
    def test_initialization(self):
        """Test RestaurantBrowsing initialization."""
        self.assertEqual(self.browsing.database, self.database)
    
    def test_search_by_cuisine_exact_match(self):
        """Test searching by cuisine with exact match."""
        results = self.browsing.search_by_cuisine("Italian")
        self.assertEqual(len(results), 2)  # Italian Bistro and Pizza Palace
        self.assertTrue(all(restaurant['cuisine'] == "Italian" for restaurant in results))
    
    def test_search_by_cuisine_case_insensitive(self):
        """Test searching by cuisine is case insensitive."""
        results_lower = self.browsing.search_by_cuisine("italian")
        results_upper = self.browsing.search_by_cuisine("ITALIAN")
        results_mixed = self.browsing.search_by_cuisine("Italian")
        
        self.assertEqual(len(results_lower), len(results_upper))
        self.assertEqual(len(results_lower), len(results_mixed))
        self.assertEqual(len(results_lower), 2)
    
    def test_search_by_cuisine_no_results(self):
        """Test searching by cuisine with no matching results."""
        results = self.browsing.search_by_cuisine("Thai")
        self.assertEqual(len(results), 0)
        self.assertIsInstance(results, list)
    
    def test_search_by_cuisine_empty_string(self):
        """Test searching by cuisine with empty string."""
        results = self.browsing.search_by_cuisine("")
        self.assertEqual(len(results), 0)
    
    def test_search_by_location_exact_match(self):
        """Test searching by location with exact match."""
        results = self.browsing.search_by_location("Downtown")
        self.assertEqual(len(results), 2)  # Italian Bistro and Taco Town
        self.assertTrue(all(restaurant['location'] == "Downtown" for restaurant in results))
    
    def test_search_by_location_case_insensitive(self):
        """Test searching by location is case insensitive."""
        results_lower = self.browsing.search_by_location("downtown")
        results_upper = self.browsing.search_by_location("DOWNTOWN")
        results_mixed = self.browsing.search_by_location("Downtown")
        
        self.assertEqual(len(results_lower), len(results_upper))
        self.assertEqual(len(results_lower), len(results_mixed))
        self.assertEqual(len(results_lower), 2)
    
    def test_search_by_location_no_results(self):
        """Test searching by location with no matching results."""
        results = self.browsing.search_by_location("Suburbs")
        self.assertEqual(len(results), 0)
    
    def test_search_by_rating_exact_match(self):
        """Test searching by rating with exact match."""
        results = self.browsing.search_by_rating(4.0)
        self.assertEqual(len(results), 4)  # All restaurants with rating >= 4.0
        self.assertTrue(all(restaurant['rating'] >= 4.0 for restaurant in results))
    
    def test_search_by_rating_high_threshold(self):
        """Test searching by rating with high threshold."""
        results = self.browsing.search_by_rating(4.5)
        self.assertEqual(len(results), 2)  # Italian Bistro and Sushi House
        self.assertTrue(all(restaurant['rating'] >= 4.5 for restaurant in results))
    
    def test_search_by_rating_no_results(self):
        """Test searching by rating with no matching results."""
        results = self.browsing.search_by_rating(5.0)
        self.assertEqual(len(results), 0)
    
    def test_search_by_filters_cuisine_only(self):
        """Test searching with cuisine filter only."""
        results = self.browsing.search_by_filters(cuisine_type="Italian")
        self.assertEqual(len(results), 2)
        self.assertTrue(all(restaurant['cuisine'] == "Italian" for restaurant in results))
    
    def test_search_by_filters_location_only(self):
        """Test searching with location filter only."""
        results = self.browsing.search_by_filters(location="Downtown")
        self.assertEqual(len(results), 2)
        self.assertTrue(all(restaurant['location'] == "Downtown" for restaurant in results))
    
    def test_search_by_filters_rating_only(self):
        """Test searching with rating filter only."""
        results = self.browsing.search_by_filters(min_rating=4.5)
        self.assertEqual(len(results), 2)
        self.assertTrue(all(restaurant['rating'] >= 4.5 for restaurant in results))
    
    def test_search_by_filters_multiple_filters(self):
        """Test searching with multiple filters."""
        results = self.browsing.search_by_filters(
            cuisine_type="Italian", 
            location="Downtown", 
            min_rating=4.0
        )
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['name'], "Italian Bistro")
        self.assertEqual(results[0]['cuisine'], "Italian")
        self.assertEqual(results[0]['location'], "Downtown")
        self.assertGreaterEqual(results[0]['rating'], 4.0)
    
    def test_search_by_filters_no_filters(self):
        """Test searching with no filters returns all restaurants."""
        results = self.browsing.search_by_filters()
        all_restaurants = self.database.get_restaurants()
        self.assertEqual(len(results), len(all_restaurants))
    
    def test_search_by_filters_case_insensitive(self):
        """Test that filters are case insensitive."""
        results_lower = self.browsing.search_by_filters(cuisine_type="italian", location="downtown")
        results_upper = self.browsing.search_by_filters(cuisine_type="ITALIAN", location="DOWNTOWN")
        
        self.assertEqual(len(results_lower), len(results_upper))
        self.assertEqual(len(results_lower), 1)
    
    def test_search_by_filters_no_matching_results(self):
        """Test searching with filters that yield no results."""
        results = self.browsing.search_by_filters(
            cuisine_type="Thai", 
            location="Suburbs", 
            min_rating=5.0
        )
        self.assertEqual(len(results), 0)


class TestRestaurantSearch(unittest.TestCase):
    """Enhanced unit tests for the RestaurantSearch class."""
    
    def setUp(self):
        """Set up test environment."""
        self.database = RestaurantDatabase()
        self.browsing = RestaurantBrowsing(self.database)
        self.search = RestaurantSearch(self.browsing)
    
    def test_initialization(self):
        """Test RestaurantSearch initialization."""
        self.assertEqual(self.search.browsing, self.browsing)
    
    def test_search_restaurants_cuisine_only(self):
        """Test searching restaurants with cuisine filter only."""
        results = self.search.search_restaurants(cuisine="Italian")
        self.assertEqual(len(results), 2)
        self.assertTrue(all(restaurant['cuisine'] == "Italian" for restaurant in results))
    
    def test_search_restaurants_location_only(self):
        """Test searching restaurants with location filter only."""
        results = self.search.search_restaurants(location="Downtown")
        self.assertEqual(len(results), 2)
        self.assertTrue(all(restaurant['location'] == "Downtown" for restaurant in results))
    
    def test_search_restaurants_rating_only(self):
        """Test searching restaurants with rating filter only."""
        results = self.search.search_restaurants(rating=4.5)
        self.assertEqual(len(results), 2)
        self.assertTrue(all(restaurant['rating'] >= 4.5 for restaurant in results))
    
    def test_search_restaurants_multiple_filters(self):
        """Test searching restaurants with multiple filters."""
        results = self.search.search_restaurants(
            cuisine="Italian", 
            location="Downtown", 
            rating=4.0
        )
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['name'], "Italian Bistro")
    
    def test_search_restaurants_no_filters(self):
        """Test searching restaurants with no filters."""
        results = self.search.search_restaurants()
        all_restaurants = self.database.get_restaurants()
        self.assertEqual(len(results), len(all_restaurants))
    
    def test_search_restaurants_delegates_to_browsing(self):
        """Test that search_restaurants delegates to browsing.search_by_filters."""
        with mock.patch.object(self.browsing, 'search_by_filters') as mock_search:
            mock_search.return_value = [{"name": "Test Restaurant"}]
            
            results = self.search.search_restaurants(cuisine="Italian", location="Downtown")
            
            mock_search.assert_called_once_with(cuisine_type="Italian", location="Downtown", min_rating=None)
            self.assertEqual(len(results), 1)
            self.assertEqual(results[0]["name"], "Test Restaurant")


# Stub for external restaurant data service
class RestaurantDataStub:
    """A stub implementation of an external restaurant data service."""
    
    def __init__(self, restaurants=None):
        """
        Initialize the restaurant data stub.
        
        Args:
            restaurants (list): List of restaurant data.
        """
        self.restaurants = restaurants or []
        self.call_count = 0
        self.last_query = None
    
    def get_restaurants(self, filters=None):
        """
        Get restaurants with optional filters.
        
        Args:
            filters (dict): Optional filters to apply.
            
        Returns:
            list: Filtered restaurant data.
        """
        self.call_count += 1
        self.last_query = filters
        
        if not filters:
            return self.restaurants.copy()
        
        results = self.restaurants.copy()
        
        if "cuisine" in filters:
            results = [r for r in results if r.get("cuisine", "").lower() == filters["cuisine"].lower()]
        
        if "location" in filters:
            results = [r for r in results if r.get("location", "").lower() == filters["location"].lower()]
        
        if "min_rating" in filters:
            results = [r for r in results if r.get("rating", 0) >= filters["min_rating"]]
        
        return results
    
    def add_restaurant(self, restaurant):
        """
        Add a restaurant to the stub data.
        
        Args:
            restaurant (dict): Restaurant data to add.
        """
        self.restaurants.append(restaurant)
    
    def clear_restaurants(self):
        """Clear all restaurant data."""
        self.restaurants.clear()


class TestRestaurantDataStub(unittest.TestCase):
    """Unit tests for the RestaurantDataStub."""
    
    def setUp(self):
        """Set up test environment."""
        self.stub = RestaurantDataStub([
            {"name": "Test Restaurant 1", "cuisine": "Italian", "location": "Downtown", "rating": 4.5},
            {"name": "Test Restaurant 2", "cuisine": "Japanese", "location": "Uptown", "rating": 4.0},
            {"name": "Test Restaurant 3", "cuisine": "Italian", "location": "Uptown", "rating": 3.5}
        ])
    
    def test_get_restaurants_no_filters(self):
        """Test getting restaurants without filters."""
        results = self.stub.get_restaurants()
        self.assertEqual(len(results), 3)
        self.assertEqual(self.stub.call_count, 1)
        self.assertIsNone(self.stub.last_query)
    
    def test_get_restaurants_with_cuisine_filter(self):
        """Test getting restaurants with cuisine filter."""
        results = self.stub.get_restaurants({"cuisine": "Italian"})
        self.assertEqual(len(results), 2)
        self.assertTrue(all(r["cuisine"] == "Italian" for r in results))
        self.assertEqual(self.stub.last_query, {"cuisine": "Italian"})
    
    def test_get_restaurants_with_location_filter(self):
        """Test getting restaurants with location filter."""
        results = self.stub.get_restaurants({"location": "Downtown"})
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["name"], "Test Restaurant 1")
        self.assertEqual(self.stub.last_query, {"location": "Downtown"})
    
    def test_get_restaurants_with_rating_filter(self):
        """Test getting restaurants with rating filter."""
        results = self.stub.get_restaurants({"min_rating": 4.0})
        self.assertEqual(len(results), 2)
        self.assertTrue(all(r["rating"] >= 4.0 for r in results))
        self.assertEqual(self.stub.last_query, {"min_rating": 4.0})
    
    def test_get_restaurants_with_multiple_filters(self):
        """Test getting restaurants with multiple filters."""
        results = self.stub.get_restaurants({
            "cuisine": "Italian",
            "location": "Uptown",
            "min_rating": 3.0
        })
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["name"], "Test Restaurant 3")
    
    def test_add_restaurant(self):
        """Test adding a restaurant to the stub."""
        new_restaurant = {"name": "New Restaurant", "cuisine": "Mexican", "location": "Midtown", "rating": 4.2}
        self.stub.add_restaurant(new_restaurant)
        
        results = self.stub.get_restaurants()
        self.assertEqual(len(results), 4)
        self.assertIn(new_restaurant, results)
    
    def test_clear_restaurants(self):
        """Test clearing all restaurant data."""
        self.stub.clear_restaurants()
        results = self.stub.get_restaurants()
        self.assertEqual(len(results), 0)


# Mock-based tests using unittest.mock
class TestRestaurantBrowsingWithMocks(unittest.TestCase):
    """Unit tests using mocks to isolate dependencies."""
    
    def setUp(self):
        """Set up test environment."""
        self.mock_database = mock.Mock()
        self.browsing = RestaurantBrowsing(self.mock_database)
    
    def test_search_by_cuisine_calls_database(self):
        """Test that search_by_cuisine calls database.get_restaurants."""
        mock_restaurants = [
            {"name": "Italian Place", "cuisine": "Italian", "location": "Downtown", "rating": 4.5},
            {"name": "Pizza Place", "cuisine": "Italian", "location": "Uptown", "rating": 4.0}
        ]
        self.mock_database.get_restaurants.return_value = mock_restaurants
        
        results = self.browsing.search_by_cuisine("Italian")
        
        self.mock_database.get_restaurants.assert_called_once()
        self.assertEqual(len(results), 2)
        self.assertTrue(all(r["cuisine"] == "Italian" for r in results))
    
    def test_search_by_filters_calls_database(self):
        """Test that search_by_filters calls database.get_restaurants."""
        mock_restaurants = [
            {"name": "Test Restaurant", "cuisine": "Italian", "location": "Downtown", "rating": 4.5}
        ]
        self.mock_database.get_restaurants.return_value = mock_restaurants
        
        results = self.browsing.search_by_filters(cuisine_type="Italian", location="Downtown")
        
        self.mock_database.get_restaurants.assert_called_once()
        self.assertEqual(len(results), 1)
    
    def test_search_by_filters_with_mocked_database_failure(self):
        """Test search_by_filters with mocked database failure."""
        self.mock_database.get_restaurants.side_effect = Exception("Database connection failed")
        
        with self.assertRaises(Exception):
            self.browsing.search_by_filters(cuisine_type="Italian")
    
    def test_search_by_rating_with_mocked_database(self):
        """Test search_by_rating with mocked database."""
        mock_restaurants = [
            {"name": "High Rated", "cuisine": "Italian", "location": "Downtown", "rating": 4.8},
            {"name": "Low Rated", "cuisine": "Fast Food", "location": "Uptown", "rating": 3.0}
        ]
        self.mock_database.get_restaurants.return_value = mock_restaurants
        
        results = self.browsing.search_by_rating(4.5)
        
        self.mock_database.get_restaurants.assert_called_once()
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["name"], "High Rated")


# Fake restaurant service for integration testing
class FakeRestaurantService:
    """A fake restaurant service that simulates real restaurant data behavior."""
    
    def __init__(self):
        """Initialize the fake restaurant service."""
        self.restaurants = []
        self.search_count = 0
        self.last_search_params = None
    
    def add_restaurant(self, restaurant):
        """
        Add a restaurant to the fake service.
        
        Args:
            restaurant (dict): Restaurant data.
        """
        self.restaurants.append(restaurant)
    
    def search_restaurants(self, **kwargs):
        """
        Search restaurants with given parameters.
        
        Args:
            **kwargs: Search parameters.
            
        Returns:
            list: Matching restaurants.
        """
        self.search_count += 1
        self.last_search_params = kwargs.copy()
        
        results = self.restaurants.copy()
        
        if "cuisine" in kwargs:
            results = [r for r in results if r.get("cuisine", "").lower() == kwargs["cuisine"].lower()]
        
        if "location" in kwargs:
            results = [r for r in results if r.get("location", "").lower() == kwargs["location"].lower()]
        
        if "min_rating" in kwargs:
            results = [r for r in results if r.get("rating", 0) >= kwargs["min_rating"]]
        
        return results
    
    def get_restaurant_count(self):
        """Get total number of restaurants."""
        return len(self.restaurants)
    
    def get_search_statistics(self):
        """Get search statistics."""
        return {
            "total_searches": self.search_count,
            "last_search_params": self.last_search_params,
            "total_restaurants": len(self.restaurants)
        }


class TestFakeRestaurantService(unittest.TestCase):
    """Unit tests for the FakeRestaurantService."""
    
    def setUp(self):
        """Set up test environment."""
        self.service = FakeRestaurantService()
        
        # Add sample restaurants
        self.service.add_restaurant({
            "name": "Fake Italian", "cuisine": "Italian", "location": "Downtown", "rating": 4.5
        })
        self.service.add_restaurant({
            "name": "Fake Japanese", "cuisine": "Japanese", "location": "Uptown", "rating": 4.0
        })
        self.service.add_restaurant({
            "name": "Fake Italian 2", "cuisine": "Italian", "location": "Uptown", "rating": 3.5
        })
    
    def test_add_restaurant(self):
        """Test adding restaurants to the fake service."""
        self.assertEqual(self.service.get_restaurant_count(), 3)
        
        self.service.add_restaurant({
            "name": "New Restaurant", "cuisine": "Mexican", "location": "Midtown", "rating": 4.2
        })
        
        self.assertEqual(self.service.get_restaurant_count(), 4)
    
    def test_search_restaurants_cuisine(self):
        """Test searching restaurants by cuisine."""
        results = self.service.search_restaurants(cuisine="Italian")
        self.assertEqual(len(results), 2)
        self.assertTrue(all(r["cuisine"] == "Italian" for r in results))
    
    def test_search_restaurants_location(self):
        """Test searching restaurants by location."""
        results = self.service.search_restaurants(location="Downtown")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["name"], "Fake Italian")
    
    def test_search_restaurants_rating(self):
        """Test searching restaurants by rating."""
        results = self.service.search_restaurants(min_rating=4.0)
        self.assertEqual(len(results), 2)
        self.assertTrue(all(r["rating"] >= 4.0 for r in results))
    
    def test_search_restaurants_multiple_filters(self):
        """Test searching restaurants with multiple filters."""
        results = self.service.search_restaurants(
            cuisine="Italian", 
            location="Uptown", 
            min_rating=3.0
        )
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["name"], "Fake Italian 2")
    
    def test_search_statistics(self):
        """Test search statistics tracking."""
        self.service.search_restaurants(cuisine="Italian")
        self.service.search_restaurants(location="Downtown")
        
        stats = self.service.get_search_statistics()
        self.assertEqual(stats["total_searches"], 2)
        self.assertEqual(stats["total_restaurants"], 3)
        self.assertEqual(stats["last_search_params"], {"location": "Downtown"})


if __name__ == "__main__":
    unittest.main()
