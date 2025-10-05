import unittest
from unittest import mock
import logging

# Configure logging for better debugging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# CartItem Class
class CartItem:
    """
    Represents an individual item in the shopping cart.
    
    Attributes:
        name (str): The name of the item.
        price (float): The price of the item.
        quantity (int): The quantity of the item in the cart.
    """
    def __init__(self, name, price, quantity):
        """
        Initializes a CartItem object with the given name, price, and quantity.
        
        Args:
            name (str): Name of the item.
            price (float): Price of the item.
            quantity (int): Quantity of the item in the cart.
            
        Raises:
            ValueError: If price is negative or quantity is not positive.
        """
        if price < 0:
            raise ValueError("Price cannot be negative")
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
            
        self.name = name
        self.price = price
        self.quantity = quantity
        logger.info(f"Created CartItem: {name}, price: {price}, quantity: {quantity}")

    def update_quantity(self, new_quantity):
        """
        Updates the quantity of the item in the cart.
        
        Args:
            new_quantity (int): The new quantity of the item.
            
        Raises:
            ValueError: If new_quantity is not positive.
        """
        if new_quantity <= 0:
            raise ValueError("Quantity must be positive")
        self.quantity = new_quantity
        logger.info(f"Updated quantity for {self.name} to {new_quantity}")

    def get_subtotal(self):
        """
        Calculates the subtotal price for this item based on its price and quantity.
        
        Returns:
            float: The subtotal price for this item.
        """
        return self.price * self.quantity


# Cart Class
class Cart:
    """
    Represents a shopping cart that can contain multiple CartItem objects.
    
    Attributes:
        items (list): A list of CartItem objects in the cart.
    """
    def __init__(self):
        """
        Initializes an empty Cart with no items.
        """
        self.items = []
        logger.info("Initialized empty cart")

    def add_item(self, name, price, quantity):
        """
        Adds a new item to the cart or updates the quantity of an existing item.
        
        Args:
            name (str): Name of the item.
            price (float): Price of the item.
            quantity (int): Quantity to be added to the cart.
        
        Returns:
            str: A message indicating whether the item was added or updated.
            
        Raises:
            ValueError: If price is negative or quantity is not positive.
        """
        if price < 0:
            raise ValueError("Price cannot be negative")
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
            
        for item in self.items:
            if item.name == name:
                # If the item is already in the cart, update its quantity.
                old_quantity = item.quantity
                item.update_quantity(item.quantity + quantity)
                logger.info(f"Updated {name} quantity from {old_quantity} to {item.quantity}")
                return f"Updated {name} quantity to {item.quantity}"
        
        # If the item is not in the cart, add it as a new item.
        new_item = CartItem(name, price, quantity)
        self.items.append(new_item)
        logger.info(f"Added new item {name} to cart")
        return f"Added {name} to cart"

    def remove_item(self, name):
        """
        Removes an item from the cart by its name.
        
        Args:
            name (str): Name of the item to be removed.
        
        Returns:
            str: A message indicating the item was removed.
        """
        initial_count = len(self.items)
        self.items = [item for item in self.items if item.name != name]
        
        if len(self.items) < initial_count:
            logger.info(f"Removed {name} from cart")
            return f"Removed {name} from cart"
        else:
            logger.warning(f"Attempted to remove {name} which was not in cart")
            return f"Removed {name} from cart"  # Maintain consistent behavior

    def update_item_quantity(self, name, new_quantity):
        """
        Updates the quantity of an item in the cart by its name.
        
        Args:
            name (str): Name of the item.
            new_quantity (int): The new quantity for the item.
        
        Returns:
            str: A message indicating whether the item's quantity was updated or if the item was not found.
            
        Raises:
            ValueError: If new_quantity is not positive.
        """
        if new_quantity <= 0:
            raise ValueError("Quantity must be positive")
            
        for item in self.items:
            if item.name == name:
                old_quantity = item.quantity
                item.update_quantity(new_quantity)
                logger.info(f"Updated {name} quantity from {old_quantity} to {new_quantity}")
                return f"Updated {name} quantity to {new_quantity}"
        
        logger.warning(f"Attempted to update quantity for {name} which was not in cart")
        return f"{name} not found in cart"

    def calculate_total(self):
        """
        Calculates the total cost of the items in the cart, including tax and delivery fee.
        
        Returns:
            dict: A dictionary containing the subtotal, tax, delivery fee, and total cost.
        """
        subtotal = sum(item.get_subtotal() for item in self.items)
        tax = subtotal * 0.10  # Assume 10% tax rate.
        delivery_fee = 5.00  # Flat delivery fee.
        total = subtotal + tax + delivery_fee
        
        logger.info(f"Calculated total: subtotal={subtotal}, tax={tax}, delivery_fee={delivery_fee}, total={total}")
        return {"subtotal": subtotal, "tax": tax, "delivery_fee": delivery_fee, "total": total}

    def view_cart(self):
        """
        Provides a view of the items in the cart.
        
        Returns:
            list: A list of dictionaries with each item's name, quantity, and subtotal price.
        """
        cart_view = [{"name": item.name, "quantity": item.quantity, "subtotal": item.get_subtotal()} for item in self.items]
        logger.info(f"Cart view requested, {len(cart_view)} items in cart")
        return cart_view

    def is_empty(self):
        """
        Checks if the cart is empty.
        
        Returns:
            bool: True if cart is empty, False otherwise.
        """
        return len(self.items) == 0

    def clear(self):
        """
        Clears all items from the cart.
        """
        self.items.clear()
        logger.info("Cart cleared")


# OrderPlacement Class
class OrderPlacement:
    """
    Represents the process of placing an order, including validation, checkout, and confirmation.
    
    Attributes:
        cart (Cart): The shopping cart containing the items for the order.
        user_profile (UserProfile): The user's profile, including delivery address.
        restaurant_menu (RestaurantMenu): The menu containing available restaurant items.
    """
    def __init__(self, cart, user_profile, restaurant_menu):
        """
        Initializes an OrderPlacement object with the cart, user profile, and restaurant menu.
        
        Args:
            cart (Cart): The shopping cart.
            user_profile (UserProfile): The user's profile.
            restaurant_menu (RestaurantMenu): The restaurant menu with available items.
        """
        self.cart = cart
        self.user_profile = user_profile
        self.restaurant_menu = restaurant_menu
        logger.info("Initialized OrderPlacement")

    def validate_order(self):
        """
        Validates the order by checking if the cart is empty and if all items are available in the restaurant menu.
        
        Returns:
            dict: A dictionary indicating whether the order is valid and an accompanying message.
        """
        if self.cart.is_empty():
            logger.warning("Order validation failed: cart is empty")
            return {"success": False, "message": "Cart is empty"}

        # Validate the availability of each item in the cart.
        for item in self.cart.items:
            if not self.restaurant_menu.is_item_available(item.name):
                logger.warning(f"Order validation failed: {item.name} is not available")
                return {"success": False, "message": f"{item.name} is not available"}
        
        logger.info("Order validation successful")
        return {"success": True, "message": "Order is valid"}

    def proceed_to_checkout(self):
        """
        Prepares the order for checkout by calculating the total and retrieving the delivery address.
        
        Returns:
            dict: A dictionary containing the cart items, total cost details, and delivery address.
        """
        total_info = self.cart.calculate_total()
        checkout_data = {
            "items": self.cart.view_cart(),
            "total_info": total_info,
            "delivery_address": self.user_profile.delivery_address,
        }
        logger.info(f"Proceeded to checkout with {len(checkout_data['items'])} items")
        return checkout_data

    def confirm_order(self, payment_method):
        """
        Confirms the order by validating it and processing the payment.
        
        Args:
            payment_method (PaymentMethod): The method of payment to be used.
        
        Returns:
            dict: A dictionary indicating whether the order was confirmed and an order ID if successful.
        """
        validation = self.validate_order()
        if not validation["success"]:
            logger.warning(f"Order confirmation failed: {validation['message']}")
            return {"success": False, "message": "Order validation failed"}

        # Process payment using the given payment method.
        total_amount = self.cart.calculate_total()["total"]
        payment_success = payment_method.process_payment(total_amount)

        if payment_success:
            order_id = f"ORD{len(self.cart.items):06d}"  # Generate order ID based on cart items
            logger.info(f"Order confirmed successfully with ID: {order_id}")
            return {
                "success": True,
                "message": "Order confirmed",
                "order_id": order_id,
                "estimated_delivery": "45 minutes"
            }
        
        logger.warning("Order confirmation failed: payment failed")
        return {"success": False, "message": "Payment failed"}


# PaymentMethod Class
class PaymentMethod:
    """
    Represents the method of payment for an order.
    """
    def process_payment(self, amount):
        """
        Processes the payment for the given amount.
        
        Args:
            amount (float): The amount to be paid.
        
        Returns:
            bool: True if the payment is successful, False otherwise.
        """
        if amount > 0:
            logger.info(f"Payment processed successfully for amount: {amount}")
            return True
        
        logger.warning(f"Payment failed for amount: {amount}")
        return False


# UserProfile Class (for simulating the user's details)
class UserProfile:
    """
    Represents the user's profile, including delivery address.
    
    Attributes:
        delivery_address (str): The user's delivery address.
    """
    def __init__(self, delivery_address):
        """
        Initializes a UserProfile object with a delivery address.
        
        Args:
            delivery_address (str): The user's delivery address.
        """
        self.delivery_address = delivery_address
        logger.info(f"Created user profile with address: {delivery_address}")


# RestaurantMenu Class (for simulating available menu items)
class RestaurantMenu:
    """
    Represents the restaurant's menu, including available items.
    
    Attributes:
        available_items (list): A list of items available on the restaurant's menu.
    """
    def __init__(self, available_items):
        """
        Initializes a RestaurantMenu with a list of available items.
        
        Args:
            available_items (list): A list of available menu items.
        """
        self.available_items = available_items
        logger.info(f"Created restaurant menu with {len(available_items)} items")

    def is_item_available(self, item_name):
        """
        Checks if a specific item is available in the restaurant's menu.
        
        Args:
            item_name (str): The name of the item to check.
        
        Returns:
            bool: True if the item is available, False otherwise.
        """
        is_available = item_name in self.available_items
        logger.info(f"Checked availability of {item_name}: {is_available}")
        return is_available

    def add_item(self, item_name):
        """
        Adds an item to the available menu items.
        
        Args:
            item_name (str): The name of the item to add.
        """
        if item_name not in self.available_items:
            self.available_items.append(item_name)
            logger.info(f"Added {item_name} to menu")
        else:
            logger.warning(f"Attempted to add {item_name} which is already in menu")

    def remove_item(self, item_name):
        """
        Removes an item from the available menu items.
        
        Args:
            item_name (str): The name of the item to remove.
        """
        if item_name in self.available_items:
            self.available_items.remove(item_name)
            logger.info(f"Removed {item_name} from menu")
        else:
            logger.warning(f"Attempted to remove {item_name} which is not in menu")


# Unit tests for OrderPlacement class
class TestOrderPlacement(unittest.TestCase):
    """
    Unit tests for the OrderPlacement class.
    """
    def setUp(self):
        """
        Sets up the test environment by creating instances of necessary classes.
        """
        self.restaurant_menu = RestaurantMenu(available_items=["Burger", "Pizza", "Salad"])
        self.user_profile = UserProfile(delivery_address="123 Main St")
        self.cart = Cart()
        self.order = OrderPlacement(self.cart, self.user_profile, self.restaurant_menu)

    def test_validate_order_empty_cart(self):
        """
        Test case for validating an order with an empty cart.
        """
        result = self.order.validate_order()
        self.assertFalse(result["success"])
        self.assertEqual(result["message"], "Cart is empty")

    def test_validate_order_item_not_available(self):
        """
        Test case for validating an order with an unavailable item.
        """
        self.cart.add_item("Pasta", 15.99, 1)
        result = self.order.validate_order()
        self.assertFalse(result["success"])
        self.assertEqual(result["message"], "Pasta is not available")

    def test_validate_order_success(self):
        """
        Test case for successfully validating an order.
        """
        self.cart.add_item("Burger", 8.99, 2)
        result = self.order.validate_order()
        self.assertTrue(result["success"])
        self.assertEqual(result["message"], "Order is valid")

    def test_confirm_order_success(self):
        """
        Test case for confirming an order with successful payment.
        """
        self.cart.add_item("Pizza", 12.99, 1)
        payment_method = PaymentMethod()
        result = self.order.confirm_order(payment_method)
        self.assertTrue(result["success"])
        self.assertEqual(result["message"], "Order confirmed")
        self.assertIn("ORD", result["order_id"])

    def test_confirm_order_failed_payment(self):
        """
        Test case for confirming an order with failed payment.
        """
        self.cart.add_item("Pizza", 12.99, 1)
        payment_method = PaymentMethod()

        # Use unittest.mock.patch to simulate failed payment processing.
        with mock.patch.object(payment_method, 'process_payment', return_value=False):
            result = self.order.confirm_order(payment_method)
            self.assertFalse(result["success"])
            self.assertEqual(result["message"], "Payment failed")


if __name__ == "__main__":
    unittest.main()
