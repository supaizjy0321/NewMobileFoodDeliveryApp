import unittest
from unittest import mock
import logging
import re

# Configure logging for better debugging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# PaymentProcessing Class
class PaymentProcessing:
    """
    The PaymentProcessing class handles validation and processing of payments using different payment methods.
    
    Attributes:
        available_gateways (list): A list of supported payment gateways such as 'credit_card' and 'paypal'.
    """
    def __init__(self):
        """
        Initializes the PaymentProcessing class with available payment gateways.
        """
        self.available_gateways = ["credit_card", "paypal"]
        logger.info("Initialized PaymentProcessing with gateways: " + ", ".join(self.available_gateways))

    def validate_payment_method(self, payment_method, payment_details):
        """
        Validates the selected payment method and its associated details.
        
        Args:
            payment_method (str): The selected payment method (e.g., 'credit_card', 'paypal').
            payment_details (dict): The details required for the payment method (e.g., card number, expiry date).
        
        Returns:
            bool: True if the payment method and details are valid, otherwise raises ValueError.
        
        Raises:
            ValueError: If the payment method is not supported or if the payment details are invalid.
        """
        logger.info(f"Validating payment method: {payment_method}")
        
        # Check if the payment method is supported.
        if payment_method not in self.available_gateways:
            logger.warning(f"Invalid payment method: {payment_method}")
            raise ValueError("Invalid payment method")

        # Validate credit card details if the selected method is 'credit_card'.
        if payment_method == "credit_card":
            if not self.validate_credit_card(payment_details):
                logger.warning("Invalid credit card details provided")
                raise ValueError("Invalid credit card details")

        # Validation passed.
        logger.info(f"Payment method validation successful: {payment_method}")
        return True

    def validate_credit_card(self, details):
        """
        Validates the credit card details (e.g., card number, expiry date, CVV).
        
        Args:
            details (dict): A dictionary containing 'card_number', 'expiry_date', and 'cvv'.
        
        Returns:
            bool: True if the card details are valid, False otherwise.
        """
        card_number = details.get("card_number", "")
        expiry_date = details.get("expiry_date", "")
        cvv = details.get("cvv", "")

        logger.info(f"Validating credit card: {card_number[:4]}****{card_number[-4:] if len(card_number) >= 4 else '****'}")

        # Basic validation: Check if the card number is 16 digits and CVV is 3 digits.
        if len(card_number) != 16 or len(cvv) != 3:
            logger.warning(f"Invalid card number length: {len(card_number)} or CVV length: {len(cvv)}")
            return False

        # Validate card number contains only digits
        if not card_number.isdigit():
            logger.warning("Card number contains non-digit characters")
            return False

        # Validate CVV contains only digits
        if not cvv.isdigit():
            logger.warning("CVV contains non-digit characters")
            return False

        # Validate expiry date format (MM/YY)
        if not re.match(r'^\d{2}/\d{2}$', expiry_date):
            logger.warning(f"Invalid expiry date format: {expiry_date}")
            return False

        # More advanced validations like the Luhn Algorithm for card number can be added here.
        if not self._luhn_algorithm(card_number):
            logger.warning("Card number failed Luhn algorithm validation")
            return False

        logger.info("Credit card validation successful")
        return True

    def _luhn_algorithm(self, card_number):
        """
        Validates credit card number using Luhn algorithm.
        
        Args:
            card_number (str): The credit card number to validate.
            
        Returns:
            bool: True if the card number is valid according to Luhn algorithm.
        """
        def luhn_checksum(card_num):
            def digits_of(n):
                return [int(d) for d in str(n)]
            digits = digits_of(card_num)
            odd_digits = digits[-1::-2]
            even_digits = digits[-2::-2]
            checksum = sum(odd_digits)
            for d in even_digits:
                checksum += sum(digits_of(d*2))
            return checksum % 10

        return luhn_checksum(card_number) == 0

    def process_payment(self, order, payment_method, payment_details):
        """
        Processes the payment for an order, validating the payment method and interacting with the payment gateway.
        
        Args:
            order (dict): The order details, including total amount.
            payment_method (str): The selected payment method.
            payment_details (dict): The details required for the payment method.
        
        Returns:
            str: A message indicating whether the payment was successful or failed.
        """
        logger.info(f"Processing payment for order with amount: {order.get('total_amount', 0)}")
        
        try:
            # Validate the payment method and details.
            self.validate_payment_method(payment_method, payment_details)
            
            # Simulate interaction with the payment gateway.
            payment_response = self.mock_payment_gateway(payment_method, payment_details, order["total_amount"])

            # Return the appropriate message based on the payment gateway's response.
            if payment_response["status"] == "success":
                logger.info("Payment processed successfully")
                return "Payment successful, Order confirmed"
            else:
                logger.warning(f"Payment failed: {payment_response.get('message', 'Unknown error')}")
                return "Payment failed, please try again"

        except Exception as e:
            # Catch and return any validation or processing errors.
            logger.error(f"Payment processing error: {str(e)}")
            return f"Error: {str(e)}"

    def mock_payment_gateway(self, method, details, amount):
        """
        Simulates the interaction with a payment gateway for processing payments.
        
        Args:
            method (str): The payment method (e.g., 'credit_card').
            details (dict): The payment details (e.g., card number).
            amount (float): The amount to be charged.
        
        Returns:
            dict: A mock response from the payment gateway, indicating success or failure.
        """
        logger.info(f"Mock payment gateway called for method: {method}, amount: {amount}")
        
        # Simulate card decline for a specific card number.
        if method == "credit_card" and details["card_number"] == "1111222233334444":
            logger.warning("Simulating card decline for test card number")
            return {"status": "failure", "message": "Card declined"}

        # Simulate insufficient funds for very high amounts
        if amount > 10000:
            logger.warning("Simulating insufficient funds for high amount")
            return {"status": "failure", "message": "Insufficient funds"}

        # Mock a successful transaction.
        transaction_id = f"TXN{hash(str(details) + str(amount)) % 1000000:06d}"
        logger.info(f"Mock payment successful with transaction ID: {transaction_id}")
        return {"status": "success", "transaction_id": transaction_id}

    def get_supported_payment_methods(self):
        """
        Returns the list of supported payment methods.
        
        Returns:
            list: List of supported payment methods.
        """
        return self.available_gateways.copy()

    def add_payment_method(self, method):
        """
        Adds a new payment method to the supported list.
        
        Args:
            method (str): The payment method to add.
        """
        if method not in self.available_gateways:
            self.available_gateways.append(method)
            logger.info(f"Added new payment method: {method}")
        else:
            logger.warning(f"Payment method {method} already exists")


# Unit tests for PaymentProcessing class
class TestPaymentProcessing(unittest.TestCase):
    """
    Unit tests for the PaymentProcessing class to ensure payment validation and processing work correctly.
    """
    def setUp(self):
        """
        Sets up the test environment by creating an instance of PaymentProcessing.
        """
        self.payment_processing = PaymentProcessing()

    def test_initialization(self):
        """Test PaymentProcessing initialization."""
        self.assertEqual(self.payment_processing.available_gateways, ["credit_card", "paypal"])

    def test_validate_payment_method_success(self):
        """
        Test case for successful validation of a valid payment method ('credit_card') with valid details.
        """
        payment_details = {"card_number": "1234567812345678", "expiry_date": "12/25", "cvv": "123"}
        result = self.payment_processing.validate_payment_method("credit_card", payment_details)
        self.assertTrue(result)

    def test_validate_payment_method_paypal_success(self):
        """Test successful validation of PayPal payment method."""
        payment_details = {"email": "user@example.com"}
        result = self.payment_processing.validate_payment_method("paypal", payment_details)
        self.assertTrue(result)

    def test_validate_payment_method_invalid_gateway(self):
        """
        Test case for validation failure due to an unsupported payment method ('bitcoin').
        """
        payment_details = {"card_number": "1234567812345678", "expiry_date": "12/25", "cvv": "123"}
        with self.assertRaises(ValueError) as context:
            self.payment_processing.validate_payment_method("bitcoin", payment_details)
        self.assertEqual(str(context.exception), "Invalid payment method")

    def test_validate_credit_card_invalid_details(self):
        """
        Test case for validation failure due to invalid credit card details (invalid card number and CVV).
        """
        payment_details = {"card_number": "1234", "expiry_date": "12/25", "cvv": "12"}  # Invalid card number and CVV.
        result = self.payment_processing.validate_credit_card(payment_details)
        self.assertFalse(result)

    def test_validate_credit_card_invalid_expiry(self):
        """Test credit card validation with invalid expiry date format."""
        payment_details = {"card_number": "1234567812345678", "expiry_date": "12-25", "cvv": "123"}
        result = self.payment_processing.validate_credit_card(payment_details)
        self.assertFalse(result)

    def test_validate_credit_card_non_digit_card_number(self):
        """Test credit card validation with non-digit card number."""
        payment_details = {"card_number": "123456781234567a", "expiry_date": "12/25", "cvv": "123"}
        result = self.payment_processing.validate_credit_card(payment_details)
        self.assertFalse(result)

    def test_validate_credit_card_non_digit_cvv(self):
        """Test credit card validation with non-digit CVV."""
        payment_details = {"card_number": "1234567812345678", "expiry_date": "12/25", "cvv": "12a"}
        result = self.payment_processing.validate_credit_card(payment_details)
        self.assertFalse(result)

    def test_process_payment_success(self):
        """
        Test case for successful payment processing using the 'credit_card' method with valid details.
        """
        order = {"total_amount": 100.00}
        payment_details = {"card_number": "1234567812345678", "expiry_date": "12/25", "cvv": "123"}

        # Use mock to simulate a successful payment response from the gateway.
        with mock.patch.object(self.payment_processing, 'mock_payment_gateway', return_value={"status": "success"}):
            result = self.payment_processing.process_payment(order, "credit_card", payment_details)
            self.assertEqual(result, "Payment successful, Order confirmed")

    def test_process_payment_failure(self):
        """
        Test case for payment failure due to a declined credit card.
        """
        order = {"total_amount": 100.00}
        payment_details = {"card_number": "1111222233334444", "expiry_date": "12/25", "cvv": "123"}  # Simulate a declined card.

        # Use mock to simulate a failed payment response from the gateway.
        with mock.patch.object(self.payment_processing, 'mock_payment_gateway', return_value={"status": "failure"}):
            result = self.payment_processing.process_payment(order, "credit_card", payment_details)
            self.assertEqual(result, "Payment failed, please try again")

    def test_process_payment_invalid_method(self):
        """
        Test case for payment processing failure due to an invalid payment method ('bitcoin').
        """
        order = {"total_amount": 100.00}
        payment_details = {"card_number": "1234567812345678", "expiry_date": "12/25", "cvv": "123"}

        # No need for mocking, the method will raise an error directly.
        result = self.payment_processing.process_payment(order, "bitcoin", payment_details)
        self.assertIn("Error: Invalid payment method", result)

    def test_mock_payment_gateway_success(self):
        """Test mock payment gateway with successful transaction."""
        result = self.payment_processing.mock_payment_gateway(
            "credit_card", 
            {"card_number": "1234567812345678"}, 
            100.0
        )
        self.assertEqual(result["status"], "success")
        self.assertIn("transaction_id", result)

    def test_mock_payment_gateway_declined_card(self):
        """Test mock payment gateway with declined card."""
        result = self.payment_processing.mock_payment_gateway(
            "credit_card", 
            {"card_number": "1111222233334444"}, 
            100.0
        )
        self.assertEqual(result["status"], "failure")
        self.assertEqual(result["message"], "Card declined")

    def test_mock_payment_gateway_high_amount(self):
        """Test mock payment gateway with high amount (insufficient funds)."""
        result = self.payment_processing.mock_payment_gateway(
            "credit_card", 
            {"card_number": "1234567812345678"}, 
            15000.0
        )
        self.assertEqual(result["status"], "failure")
        self.assertEqual(result["message"], "Insufficient funds")

    def test_get_supported_payment_methods(self):
        """Test getting supported payment methods."""
        methods = self.payment_processing.get_supported_payment_methods()
        self.assertEqual(methods, ["credit_card", "paypal"])

    def test_add_payment_method(self):
        """Test adding a new payment method."""
        self.payment_processing.add_payment_method("apple_pay")
        self.assertIn("apple_pay", self.payment_processing.available_gateways)

    def test_add_existing_payment_method(self):
        """Test adding an existing payment method."""
        initial_count = len(self.payment_processing.available_gateways)
        self.payment_processing.add_payment_method("credit_card")
        self.assertEqual(len(self.payment_processing.available_gateways), initial_count)


if __name__ == "__main__":
    unittest.main()
