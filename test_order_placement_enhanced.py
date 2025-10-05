import unittest
from unittest import mock
import sys
import os

# Add the current directory to the path to import the modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from Order_Placement import Cart, CartItem, OrderPlacement, UserProfile, RestaurantMenu, PaymentMethod


class TestCart(unittest.TestCase):
    """Enhanced unit tests for the Cart class with comprehensive coverage."""
    
    def setUp(self):
        """Set up test environment with a fresh cart."""
        self.cart = Cart()
    
    def test_cart_initialization(self):
        """Test that cart initializes as empty."""
        self.assertEqual(len(self.cart.items), 0)
        self.assertIsInstance(self.cart.items, list)
    
    def test_add_item_new_item(self):
        """Test adding a new item to the cart."""
        result = self.cart.add_item("Burger", 8.99, 2)
        self.assertEqual(result, "Added Burger to cart")
        self.assertEqual(len(self.cart.items), 1)
        self.assertEqual(self.cart.items[0].name, "Burger")
        self.assertEqual(self.cart.items[0].price, 8.99)
        self.assertEqual(self.cart.items[0].quantity, 2)
    
    def test_add_item_updates_quantity(self):
        """Test that adding an existing item updates its quantity."""
        self.cart.add_item("Pizza", 12.99, 1)
        result = self.cart.add_item("Pizza", 12.99, 2)
        self.assertEqual(result, "Updated Pizza quantity to 3")
        self.assertEqual(len(self.cart.items), 1)
        self.assertEqual(self.cart.items[0].quantity, 3)
    
    def test_remove_item_present(self):
        """Test removing an item that exists in the cart."""
        self.cart.add_item("Burger", 8.99, 1)
        self.cart.add_item("Pizza", 12.99, 2)
        result = self.cart.remove_item("Burger")
        self.assertEqual(result, "Removed Burger from cart")
        self.assertEqual(len(self.cart.items), 1)
        self.assertEqual(self.cart.items[0].name, "Pizza")
    
    def test_remove_item_not_present(self):
        """Test removing an item that doesn't exist in the cart."""
        self.cart.add_item("Burger", 8.99, 1)
        initial_count = len(self.cart.items)
        result = self.cart.remove_item("Salad")
        self.assertEqual(result, "Removed Salad from cart")
        self.assertEqual(len(self.cart.items), initial_count)  # No change
    
    def test_update_item_quantity_success(self):
        """Test successfully updating item quantity."""
        self.cart.add_item("Burger", 8.99, 1)
        result = self.cart.update_item_quantity("Burger", 3)
        self.assertEqual(result, "Updated Burger quantity to 3")
        self.assertEqual(self.cart.items[0].quantity, 3)
    
    def test_update_item_quantity_not_found(self):
        """Test updating quantity for non-existent item."""
        result = self.cart.update_item_quantity("Salad", 2)
        self.assertEqual(result, "Salad not found in cart")
    
    def test_calculate_total_empty_cart(self):
        """Test calculating total for empty cart."""
        total = self.cart.calculate_total()
        expected = {"subtotal": 0, "tax": 0, "delivery_fee": 5.00, "total": 5.00}
        self.assertEqual(total, expected)
    
    def test_calculate_total_with_items(self):
        """Test calculating total with items in cart."""
        self.cart.add_item("Burger", 10.00, 2)  # 20.00
        self.cart.add_item("Pizza", 15.00, 1)   # 15.00
        # Subtotal: 35.00, Tax: 3.50, Delivery: 5.00, Total: 43.50
        total = self.cart.calculate_total()
        expected = {"subtotal": 35.00, "tax": 3.50, "delivery_fee": 5.00, "total": 43.50}
        self.assertEqual(total, expected)
    
    def test_view_cart_empty(self):
        """Test viewing empty cart."""
        items = self.cart.view_cart()
        self.assertEqual(len(items), 0)
        self.assertIsInstance(items, list)
    
    def test_view_cart_with_items(self):
        """Test viewing cart with items."""
        self.cart.add_item("Burger", 8.99, 2)
        self.cart.add_item("Pizza", 12.99, 1)
        items = self.cart.view_cart()
        self.assertEqual(len(items), 2)
        self.assertEqual(items[0]["name"], "Burger")
        self.assertEqual(items[0]["quantity"], 2)
        self.assertEqual(items[0]["subtotal"], 17.98)
        self.assertEqual(items[1]["name"], "Pizza")
        self.assertEqual(items[1]["quantity"], 1)
        self.assertEqual(items[1]["subtotal"], 12.99)


class TestCartItem(unittest.TestCase):
    """Unit tests for the CartItem class."""
    
    def test_cart_item_initialization(self):
        """Test CartItem initialization."""
        item = CartItem("Burger", 8.99, 2)
        self.assertEqual(item.name, "Burger")
        self.assertEqual(item.price, 8.99)
        self.assertEqual(item.quantity, 2)
    
    def test_update_quantity(self):
        """Test updating item quantity."""
        item = CartItem("Burger", 8.99, 2)
        item.update_quantity(5)
        self.assertEqual(item.quantity, 5)
    
    def test_get_subtotal(self):
        """Test calculating item subtotal."""
        item = CartItem("Burger", 8.99, 2)
        subtotal = item.get_subtotal()
        self.assertEqual(subtotal, 17.98)


class TestOrderPlacement(unittest.TestCase):
    """Enhanced unit tests for the OrderPlacement class."""
    
    def setUp(self):
        """Set up test environment."""
        self.restaurant_menu = RestaurantMenu(available_items=["Burger", "Pizza", "Salad"])
        self.user_profile = UserProfile(delivery_address="123 Main St")
        self.cart = Cart()
        self.order = OrderPlacement(self.cart, self.user_profile, self.restaurant_menu)
    
    def test_validate_order_empty_cart(self):
        """Test order validation with empty cart."""
        result = self.order.validate_order()
        self.assertFalse(result["success"])
        self.assertEqual(result["message"], "Cart is empty")
    
    def test_validate_order_item_not_available(self):
        """Test order validation with unavailable item."""
        self.cart.add_item("Pasta", 15.99, 1)
        result = self.order.validate_order()
        self.assertFalse(result["success"])
        self.assertEqual(result["message"], "Pasta is not available")
    
    def test_validate_order_success(self):
        """Test successful order validation."""
        self.cart.add_item("Burger", 8.99, 2)
        result = self.order.validate_order()
        self.assertTrue(result["success"])
        self.assertEqual(result["message"], "Order is valid")
    
    def test_proceed_to_checkout_returns_correct_info(self):
        """Test that proceed_to_checkout returns correct structure."""
        self.cart.add_item("Burger", 10.00, 2)
        checkout = self.order.proceed_to_checkout()
        
        # Verify keys exist
        self.assertIn("items", checkout)
        self.assertIn("total_info", checkout)
        self.assertIn("delivery_address", checkout)
        
        # Verify delivery address
        self.assertEqual(checkout["delivery_address"], "123 Main St")
        
        # Verify total_info matches cart calculation
        expected_total = self.cart.calculate_total()
        self.assertEqual(checkout["total_info"], expected_total)
        
        # Verify items match cart view
        expected_items = self.cart.view_cart()
        self.assertEqual(checkout["items"], expected_items)
    
    def test_confirm_order_success(self):
        """Test successful order confirmation."""
        self.cart.add_item("Pizza", 12.99, 1)
        payment_method = PaymentMethod()
        result = self.order.confirm_order(payment_method)
        self.assertTrue(result["success"])
        self.assertEqual(result["message"], "Order confirmed")
        self.assertEqual(result["order_id"], "ORD123456")
        self.assertEqual(result["estimated_delivery"], "45 minutes")
    
    def test_confirm_order_empty_cart_fails(self):
        """Test order confirmation fails with empty cart."""
        payment_method = PaymentMethod()
        result = self.order.confirm_order(payment_method)
        self.assertFalse(result["success"])
        self.assertEqual(result["message"], "Order validation failed")
    
    def test_confirm_order_unavailable_item_fails(self):
        """Test order confirmation fails with unavailable item."""
        self.cart.add_item("Pasta", 15.99, 1)  # Not in menu
        payment_method = PaymentMethod()
        result = self.order.confirm_order(payment_method)
        self.assertFalse(result["success"])
        self.assertEqual(result["message"], "Order validation failed")
    
    def test_confirm_order_payment_failure(self):
        """Test order confirmation with payment failure using mock."""
        self.cart.add_item("Pizza", 12.99, 1)
        payment_method = PaymentMethod()
        
        # Mock payment failure
        with mock.patch.object(payment_method, 'process_payment', return_value=False):
            result = self.order.confirm_order(payment_method)
            self.assertFalse(result["success"])
            self.assertEqual(result["message"], "Payment failed")
    
    def test_confirm_order_calls_payment_with_correct_amount(self):
        """Test that confirm_order calls payment with correct total amount."""
        self.cart.add_item("Burger", 10.0, 1)
        mock_payment = mock.Mock()
        mock_payment.process_payment.return_value = True
        
        result = self.order.confirm_order(mock_payment)
        
        # Verify payment was called with correct amount
        total_amount = self.cart.calculate_total()["total"]
        mock_payment.process_payment.assert_called_once_with(total_amount)
        self.assertTrue(result["success"])


class TestUserProfile(unittest.TestCase):
    """Unit tests for the UserProfile class."""
    
    def test_user_profile_initialization(self):
        """Test UserProfile initialization."""
        profile = UserProfile("456 Oak Ave")
        self.assertEqual(profile.delivery_address, "456 Oak Ave")


class TestRestaurantMenu(unittest.TestCase):
    """Unit tests for the RestaurantMenu class."""
    
    def test_restaurant_menu_initialization(self):
        """Test RestaurantMenu initialization."""
        menu = RestaurantMenu(["Burger", "Pizza"])
        self.assertEqual(menu.available_items, ["Burger", "Pizza"])
    
    def test_is_item_available_true(self):
        """Test checking available item."""
        menu = RestaurantMenu(["Burger", "Pizza"])
        self.assertTrue(menu.is_item_available("Burger"))
    
    def test_is_item_available_false(self):
        """Test checking unavailable item."""
        menu = RestaurantMenu(["Burger", "Pizza"])
        self.assertFalse(menu.is_item_available("Pasta"))


class TestPaymentMethod(unittest.TestCase):
    """Unit tests for the PaymentMethod class."""
    
    def test_payment_method_success(self):
        """Test successful payment processing."""
        payment = PaymentMethod()
        result = payment.process_payment(100.0)
        self.assertTrue(result)
    
    def test_payment_method_zero_amount(self):
        """Test payment processing with zero amount."""
        payment = PaymentMethod()
        result = payment.process_payment(0.0)
        self.assertFalse(result)
    
    def test_payment_method_negative_amount(self):
        """Test payment processing with negative amount."""
        payment = PaymentMethod()
        result = payment.process_payment(-10.0)
        self.assertFalse(result)


# Fake Payment Method for testing
class FakePaymentMethod:
    """A fake payment method for testing purposes."""
    
    def __init__(self, should_succeed=True):
        """
        Initialize fake payment method.
        
        Args:
            should_succeed (bool): Whether payments should succeed.
        """
        self.should_succeed = should_succeed
        self.call_count = 0
        self.last_amount = None
    
    def process_payment(self, amount):
        """
        Simulate payment processing.
        
        Args:
            amount (float): Payment amount.
            
        Returns:
            bool: Whether payment succeeded.
        """
        self.call_count += 1
        self.last_amount = amount
        return self.should_succeed


class TestFakePaymentMethod(unittest.TestCase):
    """Unit tests demonstrating the use of fake payment methods."""
    
    def test_fake_payment_success(self):
        """Test fake payment method with successful payment."""
        fake_payment = FakePaymentMethod(should_succeed=True)
        result = fake_payment.process_payment(50.0)
        self.assertTrue(result)
        self.assertEqual(fake_payment.call_count, 1)
        self.assertEqual(fake_payment.last_amount, 50.0)
    
    def test_fake_payment_failure(self):
        """Test fake payment method with failed payment."""
        fake_payment = FakePaymentMethod(should_succeed=False)
        result = fake_payment.process_payment(50.0)
        self.assertFalse(result)
        self.assertEqual(fake_payment.call_count, 1)
        self.assertEqual(fake_payment.last_amount, 50.0)
    
    def test_fake_payment_integration(self):
        """Test fake payment method integration with order placement."""
        cart = Cart()
        cart.add_item("Burger", 10.0, 1)
        user_profile = UserProfile("123 Test St")
        restaurant_menu = RestaurantMenu(["Burger"])
        order = OrderPlacement(cart, user_profile, restaurant_menu)
        
        fake_payment = FakePaymentMethod(should_succeed=False)
        result = order.confirm_order(fake_payment)
        
        self.assertFalse(result["success"])
        self.assertEqual(result["message"], "Payment failed")
        self.assertEqual(fake_payment.call_count, 1)


if __name__ == "__main__":
    unittest.main()
