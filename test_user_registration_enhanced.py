import unittest
from unittest import mock
import sys
import os

# Add the current directory to the path to import the modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from User_Registration import UserRegistration


class TestUserRegistration(unittest.TestCase):
    """Enhanced unit tests for the UserRegistration class with comprehensive coverage."""
    
    def setUp(self):
        """Set up test environment."""
        self.registration = UserRegistration()
    
    def test_initialization(self):
        """Test UserRegistration initialization."""
        self.assertEqual(self.registration.users, {})
        self.assertIsInstance(self.registration.users, dict)
    
    def test_successful_registration(self):
        """Test successful user registration."""
        result = self.registration.register("user@example.com", "Password123", "Password123")
        self.assertTrue(result['success'])
        self.assertEqual(result['message'], "Registration successful, confirmation email sent")
        self.assertIn("user@example.com", self.registration.users)
        self.assertEqual(self.registration.users["user@example.com"]["password"], "Password123")
        self.assertFalse(self.registration.users["user@example.com"]["confirmed"])
    
    def test_invalid_email_format(self):
        """Test registration with invalid email format."""
        result = self.registration.register("userexample.com", "Password123", "Password123")
        self.assertFalse(result['success'])
        self.assertEqual(result['error'], "Invalid email format")
        self.assertNotIn("userexample.com", self.registration.users)
    
    def test_invalid_email_no_at_symbol(self):
        """Test registration with email missing @ symbol."""
        result = self.registration.register("userexample.com", "Password123", "Password123")
        self.assertFalse(result['success'])
        self.assertEqual(result['error'], "Invalid email format")
    
    def test_invalid_email_no_domain_dot(self):
        """Test registration with email missing domain dot."""
        result = self.registration.register("user@domain", "Password123", "Password123")
        self.assertFalse(result['success'])
        self.assertEqual(result['error'], "Invalid email format")
    
    def test_invalid_email_empty_string(self):
        """Test registration with empty email."""
        result = self.registration.register("", "Password123", "Password123")
        self.assertFalse(result['success'])
        self.assertEqual(result['error'], "Invalid email format")
    
    def test_password_mismatch(self):
        """Test registration with password mismatch."""
        result = self.registration.register("user@example.com", "Password123", "Password321")
        self.assertFalse(result['success'])
        self.assertEqual(result['error'], "Passwords do not match")
        self.assertNotIn("user@example.com", self.registration.users)
    
    def test_weak_password_too_short(self):
        """Test registration with password too short."""
        result = self.registration.register("user@example.com", "Pass123", "Pass123")
        self.assertFalse(result['success'])
        self.assertEqual(result['error'], "Password is not strong enough")
    
    def test_weak_password_no_numbers(self):
        """Test registration with password containing no numbers."""
        result = self.registration.register("user@example.com", "Password", "Password")
        self.assertFalse(result['success'])
        self.assertEqual(result['error'], "Password is not strong enough")
    
    def test_weak_password_no_letters(self):
        """Test registration with password containing no letters."""
        result = self.registration.register("user@example.com", "12345678", "12345678")
        self.assertFalse(result['success'])
        self.assertEqual(result['error'], "Password is not strong enough")
    
    def test_weak_password_empty_string(self):
        """Test registration with empty password."""
        result = self.registration.register("user@example.com", "", "")
        self.assertFalse(result['success'])
        self.assertEqual(result['error'], "Password is not strong enough")
    
    def test_email_already_registered(self):
        """Test registration with already registered email."""
        # Register first user
        self.registration.register("user@example.com", "Password123", "Password123")
        
        # Try to register same email again
        result = self.registration.register("user@example.com", "Password456", "Password456")
        self.assertFalse(result['success'])
        self.assertEqual(result['error'], "Email already registered")
    
    def test_email_already_registered_different_case(self):
        """Test registration with email in different case."""
        # Register first user
        self.registration.register("user@example.com", "Password123", "Password123")
        
        # Try to register same email with different case
        result = self.registration.register("USER@EXAMPLE.COM", "Password123", "Password123")
        # The current implementation is case-sensitive, so this should succeed
        self.assertTrue(result['success'])
        self.assertEqual(result['message'], "Registration successful, confirmation email sent")
    
    def test_multiple_user_registration(self):
        """Test registering multiple users."""
        # Register first user
        result1 = self.registration.register("user1@example.com", "Password123", "Password123")
        self.assertTrue(result1['success'])
        
        # Register second user
        result2 = self.registration.register("user2@example.com", "Password456", "Password456")
        self.assertTrue(result2['success'])
        
        # Verify both users are registered
        self.assertEqual(len(self.registration.users), 2)
        self.assertIn("user1@example.com", self.registration.users)
        self.assertIn("user2@example.com", self.registration.users)
    
    def test_is_valid_email_valid_cases(self):
        """Test is_valid_email with valid email addresses."""
        valid_emails = [
            "user@example.com",
            "user.name@example.com",
            "user+tag@example.com",
            "user@sub.example.com",
            "user@example.co.uk",
            "user123@example123.com"
        ]
        
        for email in valid_emails:
            with self.subTest(email=email):
                self.assertTrue(self.registration.is_valid_email(email))
    
    def test_is_valid_email_invalid_cases(self):
        """Test is_valid_email with invalid email addresses."""
        invalid_emails = [
            "userexample.com",  # No @ symbol
            "user@domain",      # No dot in domain
            "user@",            # No domain
            "",                 # Empty string
            "user@example@com", # Multiple @ symbols
        ]
        
        for email in invalid_emails:
            with self.subTest(email=email):
                self.assertFalse(self.registration.is_valid_email(email))
    
    def test_is_strong_password_valid_cases(self):
        """Test is_strong_password with valid passwords."""
        valid_passwords = [
            "Password123",     # 11 chars, letters and numbers
            "MyPass123",        # 9 chars, letters and numbers
            "Test1234",         # 8 chars, letters and numbers
            "a1b2c3d4",         # 8 chars, letters and numbers
            "StrongPass123"     # 13 chars, letters and numbers
        ]
        
        for password in valid_passwords:
            with self.subTest(password=password):
                self.assertTrue(self.registration.is_strong_password(password))
    
    def test_is_strong_password_invalid_cases(self):
        """Test is_strong_password with invalid passwords."""
        invalid_passwords = [
            "Pass123",          # 7 chars (too short)
            "Password",         # No numbers
            "12345678",         # No letters
            "Pass1",            # 5 chars (too short)
            "P1",               # 2 chars (too short)
            "",                 # Empty string
            "1234567",          # 7 chars, no letters
            "abcdefgh"          # 8 chars, no numbers
        ]
        
        for password in invalid_passwords:
            with self.subTest(password=password):
                self.assertFalse(self.registration.is_strong_password(password))
    
    def test_registration_edge_case_boundary_password(self):
        """Test registration with password exactly at boundary (8 chars)."""
        result = self.registration.register("user@example.com", "Pass1234", "Pass1234")
        self.assertTrue(result['success'])
        self.assertEqual(result['message'], "Registration successful, confirmation email sent")
    
    def test_registration_edge_case_boundary_password_fail(self):
        """Test registration with password just below boundary (7 chars)."""
        result = self.registration.register("user@example.com", "Pass123", "Pass123")
        self.assertFalse(result['success'])
        self.assertEqual(result['error'], "Password is not strong enough")


# Stub for external email service
class EmailServiceStub:
    """A stub implementation of an external email service."""
    
    def __init__(self, should_succeed=True):
        """
        Initialize the email service stub.
        
        Args:
            should_succeed (bool): Whether email sending should succeed.
        """
        self.should_succeed = should_succeed
        self.sent_emails = []
        self.call_count = 0
    
    def send_email(self, to_address, subject, body):
        """
        Simulate sending an email.
        
        Args:
            to_address (str): Recipient email address.
            subject (str): Email subject.
            body (str): Email body.
            
        Returns:
            bool: Whether email was sent successfully.
        """
        self.call_count += 1
        email_record = {
            "to": to_address,
            "subject": subject,
            "body": body,
            "timestamp": "2024-01-01T12:00:00Z"
        }
        self.sent_emails.append(email_record)
        
        return self.should_succeed
    
    def get_sent_emails(self):
        """Get all sent emails."""
        return self.sent_emails.copy()
    
    def get_email_count(self):
        """Get total number of emails sent."""
        return len(self.sent_emails)
    
    def clear_emails(self):
        """Clear all sent emails."""
        self.sent_emails.clear()


class TestEmailServiceStub(unittest.TestCase):
    """Unit tests for the EmailServiceStub."""
    
    def setUp(self):
        """Set up test environment."""
        self.email_stub = EmailServiceStub(should_succeed=True)
    
    def test_send_email_success(self):
        """Test successful email sending."""
        result = self.email_stub.send_email(
            "user@example.com",
            "Welcome!",
            "Thank you for registering."
        )
        
        self.assertTrue(result)
        self.assertEqual(self.email_stub.get_email_count(), 1)
        self.assertEqual(len(self.email_stub.get_sent_emails()), 1)
    
    def test_send_email_failure(self):
        """Test failed email sending."""
        self.email_stub.should_succeed = False
        
        result = self.email_stub.send_email(
            "user@example.com",
            "Welcome!",
            "Thank you for registering."
        )
        
        self.assertFalse(result)
        self.assertEqual(self.email_stub.get_email_count(), 1)
    
    def test_email_tracking(self):
        """Test that emails are tracked properly."""
        self.email_stub.send_email("user1@example.com", "Subject 1", "Body 1")
        self.email_stub.send_email("user2@example.com", "Subject 2", "Body 2")
        
        emails = self.email_stub.get_sent_emails()
        self.assertEqual(len(emails), 2)
        self.assertEqual(emails[0]["to"], "user1@example.com")
        self.assertEqual(emails[1]["to"], "user2@example.com")
    
    def test_clear_emails(self):
        """Test clearing email history."""
        self.email_stub.send_email("user@example.com", "Subject", "Body")
        self.assertEqual(self.email_stub.get_email_count(), 1)
        
        self.email_stub.clear_emails()
        self.assertEqual(self.email_stub.get_email_count(), 0)


# Mock-based tests using unittest.mock
class TestUserRegistrationWithMocks(unittest.TestCase):
    """Unit tests using mocks to isolate dependencies."""
    
    def setUp(self):
        """Set up test environment."""
        self.registration = UserRegistration()
    
    def test_register_with_mocked_email_validation(self):
        """Test registration with mocked email validation."""
        with mock.patch.object(self.registration, 'is_valid_email') as mock_validate_email:
            mock_validate_email.return_value = True
            
            result = self.registration.register("user@example.com", "Password123", "Password123")
            
            mock_validate_email.assert_called_once_with("user@example.com")
            self.assertTrue(result['success'])
    
    def test_register_with_mocked_password_validation(self):
        """Test registration with mocked password validation."""
        with mock.patch.object(self.registration, 'is_strong_password') as mock_validate_password:
            mock_validate_password.return_value = True
            
            result = self.registration.register("user@example.com", "Password123", "Password123")
            
            mock_validate_password.assert_called_once_with("Password123")
            self.assertTrue(result['success'])
    
    def test_register_with_mocked_email_validation_failure(self):
        """Test registration with mocked email validation failure."""
        with mock.patch.object(self.registration, 'is_valid_email') as mock_validate_email:
            mock_validate_email.return_value = False
            
            result = self.registration.register("user@example.com", "Password123", "Password123")
            
            mock_validate_email.assert_called_once_with("user@example.com")
            self.assertFalse(result['success'])
            self.assertEqual(result['error'], "Invalid email format")
    
    def test_register_with_mocked_password_validation_failure(self):
        """Test registration with mocked password validation failure."""
        with mock.patch.object(self.registration, 'is_strong_password') as mock_validate_password:
            mock_validate_password.return_value = False
            
            result = self.registration.register("user@example.com", "Password123", "Password123")
            
            mock_validate_password.assert_called_once_with("Password123")
            self.assertFalse(result['success'])
            self.assertEqual(result['error'], "Password is not strong enough")


# Fake user database for integration testing
class FakeUserDatabase:
    """A fake user database that simulates real database behavior."""
    
    def __init__(self):
        """Initialize the fake user database."""
        self.users = {}
        self.operation_count = 0
        self.last_operation = None
    
    def create_user(self, email, password, confirmed=False):
        """
        Create a new user in the fake database.
        
        Args:
            email (str): User email.
            password (str): User password.
            confirmed (bool): Whether user is confirmed.
            
        Returns:
            bool: Whether user was created successfully.
        """
        self.operation_count += 1
        self.last_operation = "create_user"
        
        if email in self.users:
            return False  # User already exists
        
        self.users[email] = {
            "password": password,
            "confirmed": confirmed,
            "created_at": "2024-01-01T12:00:00Z"
        }
        return True
    
    def get_user(self, email):
        """
        Get user by email.
        
        Args:
            email (str): User email.
            
        Returns:
            dict or None: User data or None if not found.
        """
        self.operation_count += 1
        self.last_operation = "get_user"
        
        return self.users.get(email)
    
    def update_user(self, email, **kwargs):
        """
        Update user data.
        
        Args:
            email (str): User email.
            **kwargs: Fields to update.
            
        Returns:
            bool: Whether user was updated successfully.
        """
        self.operation_count += 1
        self.last_operation = "update_user"
        
        if email not in self.users:
            return False
        
        self.users[email].update(kwargs)
        return True
    
    def delete_user(self, email):
        """
        Delete user by email.
        
        Args:
            email (str): User email.
            
        Returns:
            bool: Whether user was deleted successfully.
        """
        self.operation_count += 1
        self.last_operation = "delete_user"
        
        if email not in self.users:
            return False
        
        del self.users[email]
        return True
    
    def get_user_count(self):
        """Get total number of users."""
        return len(self.users)
    
    def get_operation_statistics(self):
        """Get operation statistics."""
        return {
            "total_operations": self.operation_count,
            "last_operation": self.last_operation,
            "total_users": len(self.users)
        }


class TestFakeUserDatabase(unittest.TestCase):
    """Unit tests for the FakeUserDatabase."""
    
    def setUp(self):
        """Set up test environment."""
        self.db = FakeUserDatabase()
    
    def test_create_user_success(self):
        """Test successful user creation."""
        result = self.db.create_user("user@example.com", "Password123", confirmed=False)
        
        self.assertTrue(result)
        self.assertEqual(self.db.get_user_count(), 1)
        user = self.db.get_user("user@example.com")
        self.assertEqual(user["password"], "Password123")
        self.assertFalse(user["confirmed"])
    
    def test_create_user_duplicate(self):
        """Test creating duplicate user."""
        self.db.create_user("user@example.com", "Password123")
        
        result = self.db.create_user("user@example.com", "Password456")
        
        self.assertFalse(result)
        self.assertEqual(self.db.get_user_count(), 1)
    
    def test_get_user_existing(self):
        """Test getting existing user."""
        self.db.create_user("user@example.com", "Password123", confirmed=True)
        
        user = self.db.get_user("user@example.com")
        
        self.assertIsNotNone(user)
        self.assertEqual(user["password"], "Password123")
        self.assertTrue(user["confirmed"])
    
    def test_get_user_nonexistent(self):
        """Test getting non-existent user."""
        user = self.db.get_user("nonexistent@example.com")
        self.assertIsNone(user)
    
    def test_update_user_success(self):
        """Test successful user update."""
        self.db.create_user("user@example.com", "Password123", confirmed=False)
        
        result = self.db.update_user("user@example.com", confirmed=True, password="NewPassword123")
        
        self.assertTrue(result)
        user = self.db.get_user("user@example.com")
        self.assertTrue(user["confirmed"])
        self.assertEqual(user["password"], "NewPassword123")
    
    def test_update_user_nonexistent(self):
        """Test updating non-existent user."""
        result = self.db.update_user("nonexistent@example.com", confirmed=True)
        self.assertFalse(result)
    
    def test_delete_user_success(self):
        """Test successful user deletion."""
        self.db.create_user("user@example.com", "Password123")
        
        result = self.db.delete_user("user@example.com")
        
        self.assertTrue(result)
        self.assertEqual(self.db.get_user_count(), 0)
        self.assertIsNone(self.db.get_user("user@example.com"))
    
    def test_delete_user_nonexistent(self):
        """Test deleting non-existent user."""
        result = self.db.delete_user("nonexistent@example.com")
        self.assertFalse(result)
    
    def test_operation_statistics(self):
        """Test operation statistics tracking."""
        self.db.create_user("user1@example.com", "Password123")
        self.db.get_user("user1@example.com")
        self.db.update_user("user1@example.com", confirmed=True)
        
        stats = self.db.get_operation_statistics()
        self.assertEqual(stats["total_operations"], 3)
        self.assertEqual(stats["last_operation"], "update_user")
        self.assertEqual(stats["total_users"], 1)


if __name__ == "__main__":
    unittest.main()
