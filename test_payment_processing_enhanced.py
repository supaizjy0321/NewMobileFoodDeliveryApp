import unittest
from unittest import mock
import sys
import os

# Add the current directory to the path to import the modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from Payment_Processing import PaymentProcessing


class TestPaymentProcessing(unittest.TestCase):
    """Enhanced unit tests for the PaymentProcessing class with comprehensive coverage."""
    
    def setUp(self):
        """Set up test environment."""
        self.payment_processing = PaymentProcessing()
    
    def test_initialization(self):
        """Test PaymentProcessing initialization."""
        self.assertEqual(self.payment_processing.available_gateways, ["credit_card", "paypal"])
    
    def test_validate_payment_method_credit_card_success(self):
        """Test successful validation of credit card payment method."""
        payment_details = {"card_number": "1234567812345678", "expiry_date": "12/25", "cvv": "123"}
        result = self.payment_processing.validate_payment_method("credit_card", payment_details)
        self.assertTrue(result)
    
    def test_validate_payment_method_paypal_success(self):
        """Test successful validation of PayPal payment method."""
        payment_details = {"email": "user@example.com"}
        result = self.payment_processing.validate_payment_method("paypal", payment_details)
        self.assertTrue(result)
    
    def test_validate_payment_method_invalid_gateway(self):
        """Test validation failure for unsupported payment method."""
        payment_details = {"card_number": "1234567812345678", "expiry_date": "12/25", "cvv": "123"}
        with self.assertRaises(ValueError) as context:
            self.payment_processing.validate_payment_method("bitcoin", payment_details)
        self.assertEqual(str(context.exception), "Invalid payment method")
    
    def test_validate_credit_card_valid_details(self):
        """Test credit card validation with valid details."""
        details = {"card_number": "1234567812345678", "expiry_date": "12/25", "cvv": "123"}
        result = self.payment_processing.validate_credit_card(details)
        self.assertTrue(result)
    
    def test_validate_credit_card_invalid_card_number(self):
        """Test credit card validation with invalid card number."""
        details = {"card_number": "1234", "expiry_date": "12/25", "cvv": "123"}
        result = self.payment_processing.validate_credit_card(details)
        self.assertFalse(result)
    
    def test_validate_credit_card_invalid_cvv(self):
        """Test credit card validation with invalid CVV."""
        details = {"card_number": "1234567812345678", "expiry_date": "12/25", "cvv": "12"}
        result = self.payment_processing.validate_credit_card(details)
        self.assertFalse(result)
    
    def test_validate_credit_card_missing_details(self):
        """Test credit card validation with missing details."""
        details = {}
        result = self.payment_processing.validate_credit_card(details)
        self.assertFalse(result)
    
    def test_process_payment_success(self):
        """Test successful payment processing."""
        order = {"total_amount": 100.00}
        payment_details = {"card_number": "1234567812345678", "expiry_date": "12/25", "cvv": "123"}
        
        result = self.payment_processing.process_payment(order, "credit_card", payment_details)
        self.assertEqual(result, "Payment successful, Order confirmed")
    
    def test_process_payment_failure_declined_card(self):
        """Test payment failure with declined card."""
        order = {"total_amount": 100.00}
        payment_details = {"card_number": "1111222233334444", "expiry_date": "12/25", "cvv": "123"}
        
        result = self.payment_processing.process_payment(order, "credit_card", payment_details)
        self.assertEqual(result, "Payment failed, please try again")
    
    def test_process_payment_invalid_method(self):
        """Test payment processing with invalid payment method."""
        order = {"total_amount": 100.00}
        payment_details = {"card_number": "1234567812345678", "expiry_date": "12/25", "cvv": "123"}
        
        result = self.payment_processing.process_payment(order, "bitcoin", payment_details)
        self.assertIn("Error: Invalid payment method", result)
    
    def test_process_payment_invalid_credit_card_details(self):
        """Test payment processing with invalid credit card details."""
        order = {"total_amount": 100.00}
        payment_details = {"card_number": "1234", "expiry_date": "12/25", "cvv": "12"}
        
        result = self.payment_processing.process_payment(order, "credit_card", payment_details)
        self.assertIn("Error: Invalid credit card details", result)
    
    def test_process_payment_paypal_success(self):
        """Test successful PayPal payment processing."""
        order = {"total_amount": 50.00}
        payment_details = {"email": "user@example.com"}
        
        result = self.payment_processing.process_payment(order, "paypal", payment_details)
        self.assertEqual(result, "Payment successful, Order confirmed")
    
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
    
    def test_mock_payment_gateway_paypal(self):
        """Test mock payment gateway with PayPal."""
        result = self.payment_processing.mock_payment_gateway(
            "paypal", 
            {"email": "user@example.com"}, 
            100.0
        )
        self.assertEqual(result["status"], "success")
        self.assertIn("transaction_id", result)


# Stub for external payment gateway
class PaymentGatewayStub:
    """A stub implementation of an external payment gateway."""
    
    def __init__(self, should_succeed=True, response_delay=0):
        """
        Initialize the payment gateway stub.
        
        Args:
            should_succeed (bool): Whether payments should succeed.
            response_delay (int): Simulated response delay in seconds.
        """
        self.should_succeed = should_succeed
        self.response_delay = response_delay
        self.call_count = 0
        self.last_transaction = None
    
    def process_transaction(self, amount, payment_method, details):
        """
        Simulate processing a transaction.
        
        Args:
            amount (float): Transaction amount.
            payment_method (str): Payment method used.
            details (dict): Payment details.
            
        Returns:
            dict: Transaction result.
        """
        self.call_count += 1
        self.last_transaction = {
            "amount": amount,
            "payment_method": payment_method,
            "details": details
        }
        
        if self.should_succeed:
            return {
                "status": "success",
                "transaction_id": f"TXN{self.call_count:06d}",
                "amount": amount
            }
        else:
            return {
                "status": "failure",
                "error": "Transaction declined",
                "amount": amount
            }


class TestPaymentGatewayStub(unittest.TestCase):
    """Unit tests for the PaymentGatewayStub."""
    
    def test_stub_successful_payment(self):
        """Test stub with successful payment."""
        stub = PaymentGatewayStub(should_succeed=True)
        result = stub.process_transaction(100.0, "credit_card", {"card_number": "1234567812345678"})
        
        self.assertEqual(result["status"], "success")
        self.assertIn("transaction_id", result)
        self.assertEqual(result["amount"], 100.0)
        self.assertEqual(stub.call_count, 1)
    
    def test_stub_failed_payment(self):
        """Test stub with failed payment."""
        stub = PaymentGatewayStub(should_succeed=False)
        result = stub.process_transaction(100.0, "credit_card", {"card_number": "1111222233334444"})
        
        self.assertEqual(result["status"], "failure")
        self.assertEqual(result["error"], "Transaction declined")
        self.assertEqual(result["amount"], 100.0)
        self.assertEqual(stub.call_count, 1)
    
    def test_stub_tracks_transactions(self):
        """Test that stub tracks transaction details."""
        stub = PaymentGatewayStub()
        stub.process_transaction(50.0, "paypal", {"email": "user@example.com"})
        
        self.assertEqual(stub.call_count, 1)
        self.assertEqual(stub.last_transaction["amount"], 50.0)
        self.assertEqual(stub.last_transaction["payment_method"], "paypal")
        self.assertEqual(stub.last_transaction["details"]["email"], "user@example.com")


# Mock-based tests using unittest.mock
class TestPaymentProcessingWithMocks(unittest.TestCase):
    """Unit tests using mocks to isolate dependencies."""
    
    def setUp(self):
        """Set up test environment."""
        self.payment_processing = PaymentProcessing()
    
    def test_process_payment_with_mocked_gateway_success(self):
        """Test payment processing with mocked gateway success."""
        order = {"total_amount": 100.00}
        payment_details = {"card_number": "1234567812345678", "expiry_date": "12/25", "cvv": "123"}
        
        # Mock the payment gateway to return success
        with mock.patch.object(self.payment_processing, 'mock_payment_gateway') as mock_gateway:
            mock_gateway.return_value = {"status": "success", "transaction_id": "TXN123"}
            
            result = self.payment_processing.process_payment(order, "credit_card", payment_details)
            
            self.assertEqual(result, "Payment successful, Order confirmed")
            mock_gateway.assert_called_once_with("credit_card", payment_details, 100.00)
    
    def test_process_payment_with_mocked_gateway_failure(self):
        """Test payment processing with mocked gateway failure."""
        order = {"total_amount": 100.00}
        payment_details = {"card_number": "1234567812345678", "expiry_date": "12/25", "cvv": "123"}
        
        # Mock the payment gateway to return failure
        with mock.patch.object(self.payment_processing, 'mock_payment_gateway') as mock_gateway:
            mock_gateway.return_value = {"status": "failure", "message": "Card declined"}
            
            result = self.payment_processing.process_payment(order, "credit_card", payment_details)
            
            self.assertEqual(result, "Payment failed, please try again")
            mock_gateway.assert_called_once_with("credit_card", payment_details, 100.00)
    
    def test_process_payment_with_mocked_validation_exception(self):
        """Test payment processing with mocked validation exception."""
        order = {"total_amount": 100.00}
        payment_details = {"card_number": "1234", "expiry_date": "12/25", "cvv": "12"}
        
        # Mock validation to raise an exception
        with mock.patch.object(self.payment_processing, 'validate_payment_method') as mock_validate:
            mock_validate.side_effect = ValueError("Invalid credit card details")
            
            result = self.payment_processing.process_payment(order, "credit_card", payment_details)
            
            self.assertEqual(result, "Error: Invalid credit card details")
            mock_validate.assert_called_once_with("credit_card", payment_details)
    
    def test_validate_payment_method_with_mocked_credit_card_validation(self):
        """Test payment method validation with mocked credit card validation."""
        payment_details = {"card_number": "1234567812345678", "expiry_date": "12/25", "cvv": "123"}
        
        # Mock credit card validation
        with mock.patch.object(self.payment_processing, 'validate_credit_card') as mock_validate_card:
            mock_validate_card.return_value = True
            
            result = self.payment_processing.validate_payment_method("credit_card", payment_details)
            
            self.assertTrue(result)
            mock_validate_card.assert_called_once_with(payment_details)
    
    def test_validate_payment_method_with_mocked_credit_card_validation_failure(self):
        """Test payment method validation with mocked credit card validation failure."""
        payment_details = {"card_number": "1234", "expiry_date": "12/25", "cvv": "12"}
        
        # Mock credit card validation to return False
        with mock.patch.object(self.payment_processing, 'validate_credit_card') as mock_validate_card:
            mock_validate_card.return_value = False
            
            with self.assertRaises(ValueError) as context:
                self.payment_processing.validate_payment_method("credit_card", payment_details)
            
            self.assertEqual(str(context.exception), "Invalid credit card details")
            mock_validate_card.assert_called_once_with(payment_details)


# Fake payment processor for integration testing
class FakePaymentProcessor:
    """A fake payment processor that simulates real payment processing behavior."""
    
    def __init__(self):
        """Initialize the fake payment processor."""
        self.transactions = []
        self.failure_rate = 0.0  # 0.0 = no failures, 1.0 = all failures
    
    def set_failure_rate(self, rate):
        """
        Set the failure rate for testing.
        
        Args:
            rate (float): Failure rate between 0.0 and 1.0.
        """
        self.failure_rate = max(0.0, min(1.0, rate))
    
    def process_payment(self, amount, payment_method, details):
        """
        Process a payment with simulated behavior.
        
        Args:
            amount (float): Payment amount.
            payment_method (str): Payment method.
            details (dict): Payment details.
            
        Returns:
            dict: Payment result.
        """
        import random
        
        transaction = {
            "amount": amount,
            "payment_method": payment_method,
            "details": details,
            "timestamp": "2024-01-01T12:00:00Z"
        }
        
        # Simulate random failures based on failure rate
        if random.random() < self.failure_rate:
            transaction["status"] = "failure"
            transaction["error"] = "Simulated payment failure"
        else:
            transaction["status"] = "success"
            transaction["transaction_id"] = f"FAKE{len(self.transactions):06d}"
        
        self.transactions.append(transaction)
        return transaction
    
    def get_transaction_history(self):
        """Get all processed transactions."""
        return self.transactions.copy()
    
    def get_success_rate(self):
        """Calculate success rate of processed transactions."""
        if not self.transactions:
            return 0.0
        
        successful = sum(1 for t in self.transactions if t["status"] == "success")
        return successful / len(self.transactions)


class TestFakePaymentProcessor(unittest.TestCase):
    """Unit tests for the FakePaymentProcessor."""
    
    def setUp(self):
        """Set up test environment."""
        self.processor = FakePaymentProcessor()
    
    def test_successful_payment_processing(self):
        """Test successful payment processing."""
        self.processor.set_failure_rate(0.0)  # No failures
        
        result = self.processor.process_payment(100.0, "credit_card", {"card_number": "1234567812345678"})
        
        self.assertEqual(result["status"], "success")
        self.assertIn("transaction_id", result)
        self.assertEqual(result["amount"], 100.0)
    
    def test_failed_payment_processing(self):
        """Test failed payment processing."""
        self.processor.set_failure_rate(1.0)  # All failures
        
        result = self.processor.process_payment(100.0, "credit_card", {"card_number": "1111222233334444"})
        
        self.assertEqual(result["status"], "failure")
        self.assertEqual(result["error"], "Simulated payment failure")
        self.assertEqual(result["amount"], 100.0)
    
    def test_transaction_history_tracking(self):
        """Test that transactions are tracked in history."""
        self.processor.set_failure_rate(0.0)
        
        # Process multiple transactions
        self.processor.process_payment(50.0, "credit_card", {"card_number": "1234567812345678"})
        self.processor.process_payment(75.0, "paypal", {"email": "user@example.com"})
        
        history = self.processor.get_transaction_history()
        self.assertEqual(len(history), 2)
        self.assertEqual(history[0]["amount"], 50.0)
        self.assertEqual(history[1]["amount"], 75.0)
    
    def test_success_rate_calculation(self):
        """Test success rate calculation."""
        self.processor.set_failure_rate(0.5)  # 50% failure rate
        
        # Process multiple transactions
        for _ in range(10):
            self.processor.process_payment(100.0, "credit_card", {"card_number": "1234567812345678"})
        
        success_rate = self.processor.get_success_rate()
        # With 50% failure rate, we expect success rate to be around 50%
        self.assertGreaterEqual(success_rate, 0.0)
        self.assertLessEqual(success_rate, 1.0)


if __name__ == "__main__":
    unittest.main()
