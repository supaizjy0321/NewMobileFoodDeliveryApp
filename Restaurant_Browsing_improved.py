import unittest
import logging
from typing import List, Dict, Optional

# Configure logging for better debugging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class RestaurantBrowsing:
    """
    A class for browsing restaurants in a database based on various criteria like cuisine type, location, and rating.
    
    Attributes:
        database (RestaurantDatabase): An instance of RestaurantDatabase that holds restaurant data.
    """

    def __init__(self, database):
        """
        Initialize RestaurantBrowsing with a reference to a restaurant database.
        
        Args:
            database (RestaurantDatabase): The database object containing restaurant information.
        """
        self.database = database
        logger.info("Initialized RestaurantBrowsing")

    def search_by_cuisine(self, cuisine_type: str) -> List[Dict]:
        """
        Search for restaurants based on their cuisine type.
        
        Args:
            cuisine_type (str): The type of cuisine to filter by (e.g., "Italian").
        
        Returns:
            list: A list of restaurants that match the given cuisine type.
        """
        if not cuisine_type or not cuisine_type.strip():
            logger.warning("Empty cuisine type provided for search")
            return []
            
        logger.info(f"Searching restaurants by cuisine: {cuisine_type}")
        results = [restaurant for restaurant in self.database.get_restaurants() 
                if restaurant['cuisine'].lower() == cuisine_type.lower()]
        logger.info(f"Found {len(results)} restaurants with cuisine: {cuisine_type}")
        return results

    def search_by_location(self, location: str) -> List[Dict]:
        """
        Search for restaurants based on their location.
        
        Args:
            location (str): The location to filter by (e.g., "Downtown").
        
        Returns:
            list: A list of restaurants that are located in the specified area.
        """
        if not location or not location.strip():
            logger.warning("Empty location provided for search")
            return []
            
        logger.info(f"Searching restaurants by location: {location}")
        results = [restaurant for restaurant in self.database.get_restaurants() 
                if restaurant['location'].lower() == location.lower()]
        logger.info(f"Found {len(results)} restaurants in location: {location}")
        return results

    def search_by_rating(self, min_rating: float) -> List[Dict]:
        """
        Search for restaurants based on their minimum rating.
        
        Args:
            min_rating (float): The minimum acceptable rating to filter by (e.g., 4.0).
        
        Returns:
            list: A list of restaurants that have a rating greater than or equal to the specified rating.
        """
        if min_rating < 0 or min_rating > 5:
            logger.warning(f"Invalid rating range: {min_rating}")
            return []
            
        logger.info(f"Searching restaurants with minimum rating: {min_rating}")
        results = [restaurant for restaurant in self.database.get_restaurants() 
                if restaurant['rating'] >= min_rating]
        logger.info(f"Found {len(results)} restaurants with rating >= {min_rating}")
        return results

    def search_by_filters(self, cuisine_type: Optional[str] = None, 
                         location: Optional[str] = None, 
                         min_rating: Optional[float] = None) -> List[Dict]:
        """
        Search for restaurants based on multiple filters: cuisine type, location, and/or rating.
        
        Args:
            cuisine_type (str, optional): The type of cuisine to filter by.
            location (str, optional): The location to filter by.
            min_rating (float, optional): The minimum acceptable rating to filter by.
        
        Returns:
            list: A list of restaurants that match all specified filters.
        """
        logger.info(f"Searching restaurants with filters - cuisine: {cuisine_type}, location: {location}, min_rating: {min_rating}")
        results = self.database.get_restaurants()  # Start with all restaurants

        if cuisine_type and cuisine_type.strip():
            results = [restaurant for restaurant in results 
                       if restaurant['cuisine'].lower() == cuisine_type.lower()]

        if location and location.strip():
            results = [restaurant for restaurant in results 
                       if restaurant['location'].lower() == location.lower()]

        if min_rating is not None and min_rating >= 0:
            results = [restaurant for restaurant in results 
                       if restaurant['rating'] >= min_rating]

        logger.info(f"Found {len(results)} restaurants matching all filters")
        return results

    def search_by_price_range(self, price_range: str) -> List[Dict]:
        """
        Search for restaurants based on their price range.
        
        Args:
            price_range (str): The price range to filter by (e.g., "$", "$$", "$$$").
        
        Returns:
            list: A list of restaurants that match the given price range.
        """
        if not price_range or not price_range.strip():
            logger.warning("Empty price range provided for search")
            return []
            
        logger.info(f"Searching restaurants by price range: {price_range}")
        results = [restaurant for restaurant in self.database.get_restaurants() 
                if restaurant['price_range'] == price_range]
        logger.info(f"Found {len(results)} restaurants with price range: {price_range}")
        return results

    def search_by_delivery_availability(self, delivery_available: bool = True) -> List[Dict]:
        """
        Search for restaurants based on delivery availability.
        
        Args:
            delivery_available (bool): Whether to search for restaurants that offer delivery.
        
        Returns:
            list: A list of restaurants that match the delivery availability criteria.
        """
        logger.info(f"Searching restaurants with delivery available: {delivery_available}")
        results = [restaurant for restaurant in self.database.get_restaurants() 
                if restaurant['delivery'] == delivery_available]
        logger.info(f"Found {len(results)} restaurants with delivery available: {delivery_available}")
        return results

    def get_all_restaurants(self) -> List[Dict]:
        """
        Get all restaurants from the database.
        
        Returns:
            list: A list of all restaurants.
        """
        logger.info("Retrieving all restaurants")
        return self.database.get_restaurants()


class RestaurantDatabase:
    """
    A simulated in-memory database that stores restaurant information.
    
    Attributes:
        restaurants (list): A list of dictionaries, where each dictionary represents a restaurant with
                            fields like name, cuisine, location, rating, price range, and delivery status.
    """

    def __init__(self):
        """
        Initialize the RestaurantDatabase with a predefined set of restaurant data.
        """
        self.restaurants = [
            {"name": "Italian Bistro", "cuisine": "Italian", "location": "Downtown", "rating": 4.5, 
             "price_range": "$$", "delivery": True},
            {"name": "Sushi House", "cuisine": "Japanese", "location": "Midtown", "rating": 4.8, 
             "price_range": "$$$", "delivery": False},
            {"name": "Burger King", "cuisine": "Fast Food", "location": "Uptown", "rating": 4.0, 
             "price_range": "$", "delivery": True},
            {"name": "Taco Town", "cuisine": "Mexican", "location": "Downtown", "rating": 4.2, 
             "price_range": "$", "delivery": True},
            {"name": "Pizza Palace", "cuisine": "Italian", "location": "Uptown", "rating": 3.9, 
             "price_range": "$$", "delivery": True}
        ]
        logger.info(f"Initialized RestaurantDatabase with {len(self.restaurants)} restaurants")

    def get_restaurants(self) -> List[Dict]:
        """
        Retrieve the list of restaurants in the database.
        
        Returns:
            list: A list of dictionaries, where each dictionary contains restaurant information.
        """
        logger.info(f"Retrieved {len(self.restaurants)} restaurants from database")
        return self.restaurants.copy()

    def add_restaurant(self, restaurant: Dict) -> bool:
        """
        Add a new restaurant to the database.
        
        Args:
            restaurant (dict): Restaurant information to add.
        
        Returns:
            bool: True if restaurant was added successfully, False otherwise.
        """
        required_fields = ["name", "cuisine", "location", "rating", "price_range", "delivery"]
        if not all(field in restaurant for field in required_fields):
            logger.warning("Restaurant missing required fields")
            return False
        
        if restaurant["name"] in [r["name"] for r in self.restaurants]:
            logger.warning(f"Restaurant with name '{restaurant['name']}' already exists")
            return False
        
        self.restaurants.append(restaurant)
        logger.info(f"Added restaurant: {restaurant['name']}")
        return True

    def remove_restaurant(self, name: str) -> bool:
        """
        Remove a restaurant from the database by name.
        
        Args:
            name (str): Name of the restaurant to remove.
        
        Returns:
            bool: True if restaurant was removed successfully, False otherwise.
        """
        initial_count = len(self.restaurants)
        self.restaurants = [r for r in self.restaurants if r["name"] != name]
        
        if len(self.restaurants) < initial_count:
            logger.info(f"Removed restaurant: {name}")
            return True
        else:
            logger.warning(f"Restaurant '{name}' not found for removal")
            return False

    def update_restaurant(self, name: str, updates: Dict) -> bool:
        """
        Update restaurant information.
        
        Args:
            name (str): Name of the restaurant to update.
            updates (dict): Fields to update.
        
        Returns:
            bool: True if restaurant was updated successfully, False otherwise.
        """
        for restaurant in self.restaurants:
            if restaurant["name"] == name:
                restaurant.update(updates)
                logger.info(f"Updated restaurant: {name}")
                return True
        
        logger.warning(f"Restaurant '{name}' not found for update")
        return False

    def get_restaurant_count(self) -> int:
        """
        Get the total number of restaurants in the database.
        
        Returns:
            int: Number of restaurants.
        """
        return len(self.restaurants)

    def get_restaurants_by_cuisine_count(self) -> Dict[str, int]:
        """
        Get count of restaurants by cuisine type.
        
        Returns:
            dict: Dictionary mapping cuisine types to counts.
        """
        cuisine_counts = {}
        for restaurant in self.restaurants:
            cuisine = restaurant["cuisine"]
            cuisine_counts[cuisine] = cuisine_counts.get(cuisine, 0) + 1
        return cuisine_counts


class RestaurantSearch:
    """
    A class that interfaces with RestaurantBrowsing to perform restaurant searches based on user input.
    
    Attributes:
        browsing (RestaurantBrowsing): An instance of RestaurantBrowsing used to perform searches.
    """

    def __init__(self, browsing):
        """
        Initialize the RestaurantSearch with a reference to a RestaurantBrowsing instance.
        
        Args:
            browsing (RestaurantBrowsing): An instance of the RestaurantBrowsing class.
        """
        self.browsing = browsing
        logger.info("Initialized RestaurantSearch")

    def search_restaurants(self, cuisine: Optional[str] = None, 
                         location: Optional[str] = None, 
                         rating: Optional[float] = None,
                         price_range: Optional[str] = None,
                         delivery_available: Optional[bool] = None) -> List[Dict]:
        """
        Search for restaurants using multiple optional filters: cuisine, location, rating, price range, and delivery availability.
        
        Args:
            cuisine (str, optional): The type of cuisine to filter by.
            location (str, optional): The location to filter by.
            rating (float, optional): The minimum rating to filter by.
            price_range (str, optional): The price range to filter by.
            delivery_available (bool, optional): Whether to filter by delivery availability.
        
        Returns:
            list: A list of restaurants that match the provided search criteria.
        """
        logger.info(f"Searching restaurants with criteria: cuisine={cuisine}, location={location}, rating={rating}, price_range={price_range}, delivery_available={delivery_available}")
        
        # Start with basic filters
        results = self.browsing.search_by_filters(cuisine_type=cuisine, location=location, min_rating=rating)
        
        # Apply additional filters
        if price_range:
            price_filtered = self.browsing.search_by_price_range(price_range)
            results = [r for r in results if r in price_filtered]
        
        if delivery_available is not None:
            delivery_filtered = self.browsing.search_by_delivery_availability(delivery_available)
            results = [r for r in results if r in delivery_filtered]
        
        logger.info(f"Search completed, found {len(results)} restaurants")
        return results

    def get_search_suggestions(self, partial_query: str) -> List[str]:
        """
        Get search suggestions based on partial query.
        
        Args:
            partial_query (str): Partial search query.
        
        Returns:
            list: List of suggested search terms.
        """
        if not partial_query or len(partial_query) < 2:
            return []
        
        suggestions = set()
        restaurants = self.browsing.get_all_restaurants()
        
        for restaurant in restaurants:
            # Add cuisine suggestions
            if partial_query.lower() in restaurant["cuisine"].lower():
                suggestions.add(restaurant["cuisine"])
            
            # Add location suggestions
            if partial_query.lower() in restaurant["location"].lower():
                suggestions.add(restaurant["location"])
            
            # Add name suggestions
            if partial_query.lower() in restaurant["name"].lower():
                suggestions.add(restaurant["name"])
        
        return sorted(list(suggestions))


# Unit tests for RestaurantBrowsing class
class TestRestaurantBrowsing(unittest.TestCase):
    """
    Unit tests for the RestaurantBrowsing class, testing various search functionalities.
    """

    def setUp(self):
        """
        Set up the test case by initializing a RestaurantDatabase and RestaurantBrowsing instance.
        """
        self.database = RestaurantDatabase()
        self.browsing = RestaurantBrowsing(self.database)

    def test_initialization(self):
        """Test RestaurantBrowsing initialization."""
        self.assertEqual(self.browsing.database, self.database)

    def test_search_by_cuisine(self):
        """
        Test searching for restaurants by cuisine type.
        """
        results = self.browsing.search_by_cuisine("Italian")
        self.assertEqual(len(results), 2)  # There should be 2 Italian restaurants
        self.assertTrue(all([restaurant['cuisine'] == "Italian" for restaurant in results]))

    def test_search_by_cuisine_case_insensitive(self):
        """Test searching by cuisine is case insensitive."""
        results_lower = self.browsing.search_by_cuisine("italian")
        results_upper = self.browsing.search_by_cuisine("ITALIAN")
        self.assertEqual(len(results_lower), len(results_upper))
        self.assertEqual(len(results_lower), 2)

    def test_search_by_cuisine_empty_string(self):
        """Test searching by cuisine with empty string."""
        results = self.browsing.search_by_cuisine("")
        self.assertEqual(len(results), 0)

    def test_search_by_location(self):
        """
        Test searching for restaurants by location.
        """
        results = self.browsing.search_by_location("Downtown")
        self.assertEqual(len(results), 2)  # There should be 2 restaurants located Downtown
        self.assertTrue(all([restaurant['location'] == "Downtown" for restaurant in results]))

    def test_search_by_rating(self):
        """
        Test searching for restaurants by minimum rating.
        """
        results = self.browsing.search_by_rating(4.0)
        self.assertEqual(len(results), 4)  # There should be 4 restaurants with a rating >= 4.0
        self.assertTrue(all([restaurant['rating'] >= 4.0 for restaurant in results]))

    def test_search_by_rating_invalid_range(self):
        """Test searching by rating with invalid range."""
        results = self.browsing.search_by_rating(-1.0)
        self.assertEqual(len(results), 0)
        
        results = self.browsing.search_by_rating(6.0)
        self.assertEqual(len(results), 0)

    def test_search_by_price_range(self):
        """Test searching by price range."""
        results = self.browsing.search_by_price_range("$")
        self.assertEqual(len(results), 2)  # Burger King and Taco Town
        self.assertTrue(all([restaurant['price_range'] == "$" for restaurant in results]))

    def test_search_by_delivery_availability(self):
        """Test searching by delivery availability."""
        results = self.browsing.search_by_delivery_availability(True)
        self.assertEqual(len(results), 4)  # 4 restaurants offer delivery
        
        results = self.browsing.search_by_delivery_availability(False)
        self.assertEqual(len(results), 1)  # Only Sushi House doesn't offer delivery

    def test_search_by_filters(self):
        """
        Test searching for restaurants by multiple filters (cuisine type, location, and minimum rating).
        """
        results = self.browsing.search_by_filters(cuisine_type="Italian", location="Downtown", min_rating=4.0)
        self.assertEqual(len(results), 1)  # Only one restaurant should match all the filters
        self.assertEqual(results[0]['name'], "Italian Bistro")

    def test_search_by_filters_no_filters(self):
        """Test searching with no filters."""
        results = self.browsing.search_by_filters()
        all_restaurants = self.database.get_restaurants()
        self.assertEqual(len(results), len(all_restaurants))

    def test_get_all_restaurants(self):
        """Test getting all restaurants."""
        results = self.browsing.get_all_restaurants()
        self.assertEqual(len(results), 5)
        self.assertIsInstance(results, list)


class TestRestaurantDatabase(unittest.TestCase):
    """Unit tests for the RestaurantDatabase class."""

    def setUp(self):
        """Set up test environment."""
        self.database = RestaurantDatabase()

    def test_initialization(self):
        """Test database initialization."""
        self.assertEqual(len(self.database.restaurants), 5)

    def test_add_restaurant_success(self):
        """Test successful restaurant addition."""
        new_restaurant = {
            "name": "New Restaurant",
            "cuisine": "Thai",
            "location": "Midtown",
            "rating": 4.3,
            "price_range": "$$",
            "delivery": True
        }
        result = self.database.add_restaurant(new_restaurant)
        self.assertTrue(result)
        self.assertEqual(len(self.database.restaurants), 6)

    def test_add_restaurant_duplicate(self):
        """Test adding duplicate restaurant."""
        new_restaurant = {
            "name": "Italian Bistro",  # Already exists
            "cuisine": "Italian",
            "location": "Downtown",
            "rating": 4.5,
            "price_range": "$$",
            "delivery": True
        }
        result = self.database.add_restaurant(new_restaurant)
        self.assertFalse(result)
        self.assertEqual(len(self.database.restaurants), 5)

    def test_remove_restaurant_success(self):
        """Test successful restaurant removal."""
        result = self.database.remove_restaurant("Italian Bistro")
        self.assertTrue(result)
        self.assertEqual(len(self.database.restaurants), 4)

    def test_remove_restaurant_not_found(self):
        """Test removing non-existent restaurant."""
        result = self.database.remove_restaurant("Non-existent Restaurant")
        self.assertFalse(result)
        self.assertEqual(len(self.database.restaurants), 5)

    def test_update_restaurant_success(self):
        """Test successful restaurant update."""
        updates = {"rating": 4.8}
        result = self.database.update_restaurant("Italian Bistro", updates)
        self.assertTrue(result)

    def test_get_restaurant_count(self):
        """Test getting restaurant count."""
        count = self.database.get_restaurant_count()
        self.assertEqual(count, 5)

    def test_get_restaurants_by_cuisine_count(self):
        """Test getting restaurants by cuisine count."""
        counts = self.database.get_restaurants_by_cuisine_count()
        self.assertEqual(counts["Italian"], 2)
        self.assertEqual(counts["Japanese"], 1)


class TestRestaurantSearch(unittest.TestCase):
    """Unit tests for the RestaurantSearch class."""

    def setUp(self):
        """Set up test environment."""
        self.database = RestaurantDatabase()
        self.browsing = RestaurantBrowsing(self.database)
        self.search = RestaurantSearch(self.browsing)

    def test_initialization(self):
        """Test RestaurantSearch initialization."""
        self.assertEqual(self.search.browsing, self.browsing)

    def test_search_restaurants_basic(self):
        """Test basic restaurant search."""
        results = self.search.search_restaurants(cuisine="Italian")
        self.assertEqual(len(results), 2)

    def test_search_restaurants_multiple_filters(self):
        """Test restaurant search with multiple filters."""
        results = self.search.search_restaurants(
            cuisine="Italian", 
            location="Downtown", 
            rating=4.0,
            price_range="$$",
            delivery_available=True
        )
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["name"], "Italian Bistro")

    def test_get_search_suggestions(self):
        """Test getting search suggestions."""
        suggestions = self.search.get_search_suggestions("Ita")
        self.assertIn("Italian", suggestions)
        
        suggestions = self.search.get_search_suggestions("Dow")
        self.assertIn("Downtown", suggestions)

    def test_get_search_suggestions_short_query(self):
        """Test getting search suggestions with short query."""
        suggestions = self.search.get_search_suggestions("I")
        self.assertEqual(len(suggestions), 0)


if __name__ == '__main__':
    unittest.main()
