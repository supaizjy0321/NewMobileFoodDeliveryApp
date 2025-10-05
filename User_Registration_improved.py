import unittest
import logging
import re
from typing import Dict, List

# Configure logging for better debugging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class UserRegistration:
    """
    A class for handling user registration with enhanced validation and error handling.
    
    Attributes:
        users (dict): Dictionary storing user information with email as key.
    """
    
    def __init__(self):
        """
        Initializes the UserRegistration class with an empty dictionary to store user data.
        Each entry in the dictionary will map an email to a dictionary containing the user's password and confirmation status.
        """
        self.users = {}
        logger.info("Initialized UserRegistration system")

    def register(self, email: str, password: str, confirm_password: str) -> Dict[str, str]:
        """
        Registers a new user with enhanced validation.
        
        This function takes an email, password, and password confirmation as input. It performs a series of checks to ensure the registration 
        is valid:
        - Verifies that the email is in a valid format.
        - Ensures that the password matches the confirmation password.
        - Validates that the password meets the strength requirements.
        - Checks if the email is already registered.
        
        If all checks pass, the user is registered, and their email and password are stored in the `users` dictionary, along with a confirmation 
        status set to False (indicating the user is not yet confirmed). A success message is returned.

        Args:
            email (str): The user's email address.
            password (str): The user's password.
            confirm_password (str): Confirmation of the user's password.
        
        Returns:
            dict: A dictionary containing the result of the registration attempt. 
                  On success, it returns {"success": True, "message": "Registration successful, confirmation email sent"}.
                  On failure, it returns {"success": False, "error": "Specific error message"}.
        """
        logger.info(f"Attempting to register user with email: {email}")
        
        # Validate email format
        if not self.is_valid_email(email):
            logger.warning(f"Invalid email format: {email}")
            return {"success": False, "error": "Invalid email format"}
        
        # Check password match
        if password != confirm_password:
            logger.warning("Password mismatch during registration")
            return {"success": False, "error": "Passwords do not match"}
        
        # Validate password strength
        if not self.is_strong_password(password):
            logger.warning("Weak password provided during registration")
            return {"success": False, "error": "Password is not strong enough"}
        
        # Check if email already exists (case-insensitive)
        email_lower = email.lower()
        for existing_email in self.users.keys():
            if existing_email.lower() == email_lower:
                logger.warning(f"Email already registered: {email}")
                return {"success": False, "error": "Email already registered"}

        # Register the user if all conditions are met
        self.users[email] = {
            "password": password, 
            "confirmed": False,
            "registration_date": "2024-01-01T12:00:00Z"  # Simulated registration date
        }
        logger.info(f"Successfully registered user: {email}")
        return {"success": True, "message": "Registration successful, confirmation email sent"}

    def is_valid_email(self, email: str) -> bool:
        """
        Enhanced email validation using regex pattern.
        
        This function validates email format using a more comprehensive regex pattern that checks:
        - Local part (before @) contains valid characters
        - Domain part (after @) contains valid characters and structure
        - Overall email format is valid

        Args:
            email (str): The email address to be validated.
        
        Returns:
            bool: True if the email is valid, False otherwise.
        """
        if not email or not isinstance(email, str):
            return False
        
        # Enhanced email regex pattern
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        
        is_valid = bool(re.match(email_pattern, email))
        logger.info(f"Email validation for {email}: {is_valid}")
        return is_valid

    def is_strong_password(self, password: str) -> bool:
        """
        Enhanced password strength validation.
        
        A strong password is defined as one that:
        - Is at least 8 characters long
        - Contains at least one uppercase letter
        - Contains at least one lowercase letter
        - Contains at least one digit
        - Contains at least one special character
        - Does not contain common weak patterns

        Args:
            password (str): The password to be validated.
        
        Returns:
            bool: True if the password is strong, False otherwise.
        """
        if not password or not isinstance(password, str):
            return False
        
        # Check minimum length
        if len(password) < 8:
            logger.warning("Password too short")
            return False
        
        # Check for uppercase letter
        if not re.search(r'[A-Z]', password):
            logger.warning("Password missing uppercase letter")
            return False
        
        # Check for lowercase letter
        if not re.search(r'[a-z]', password):
            logger.warning("Password missing lowercase letter")
            return False
        
        # Check for digit
        if not re.search(r'\d', password):
            logger.warning("Password missing digit")
            return False
        
        # Check for special character
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            logger.warning("Password missing special character")
            return False
        
        # Check for common weak patterns
        weak_patterns = [
            r'(.)\1{2,}',  # Repeated characters
            r'123',        # Sequential numbers
            r'abc',        # Sequential letters
            r'password',   # Common words
            r'qwerty',     # Keyboard patterns
        ]
        
        for pattern in weak_patterns:
            if re.search(pattern, password.lower()):
                logger.warning(f"Password contains weak pattern: {pattern}")
                return False
        
        logger.info("Password strength validation passed")
        return True

    def get_user_count(self) -> int:
        """
        Get the total number of registered users.
        
        Returns:
            int: Number of registered users.
        """
        return len(self.users)

    def get_user_info(self, email: str) -> Dict:
        """
        Get user information by email.
        
        Args:
            email (str): User's email address.
        
        Returns:
            dict: User information or empty dict if not found.
        """
        return self.users.get(email, {})

    def update_user_status(self, email: str, confirmed: bool) -> bool:
        """
        Update user confirmation status.
        
        Args:
            email (str): User's email address.
            confirmed (bool): New confirmation status.
        
        Returns:
            bool: True if update successful, False otherwise.
        """
        if email in self.users:
            self.users[email]["confirmed"] = confirmed
            logger.info(f"Updated confirmation status for {email}: {confirmed}")
            return True
        return False

    def delete_user(self, email: str) -> bool:
        """
        Delete a user from the system.
        
        Args:
            email (str): User's email address.
        
        Returns:
            bool: True if deletion successful, False otherwise.
        """
        if email in self.users:
            del self.users[email]
            logger.info(f"Deleted user: {email}")
            return True
        return False

    def get_all_users(self) -> List[str]:
        """
        Get list of all registered email addresses.
        
        Returns:
            list: List of email addresses.
        """
        return list(self.users.keys())

    def get_confirmed_users(self) -> List[str]:
        """
        Get list of confirmed users.
        
        Returns:
            list: List of confirmed email addresses.
        """
        return [email for email, info in self.users.items() if info.get("confirmed", False)]

    def get_unconfirmed_users(self) -> List[str]:
        """
        Get list of unconfirmed users.
        
        Returns:
            list: List of unconfirmed email addresses.
        """
        return [email for email, info in self.users.items() if not info.get("confirmed", False)]

    def validate_login(self, email: str, password: str) -> bool:
        """
        Validate user login credentials.
        
        Args:
            email (str): User's email address.
            password (str): User's password.
        
        Returns:
            bool: True if credentials are valid, False otherwise.
        """
        if email in self.users and self.users[email]["password"] == password:
            logger.info(f"Valid login for user: {email}")
            return True
        
        logger.warning(f"Invalid login attempt for user: {email}")
        return False

    def change_password(self, email: str, old_password: str, new_password: str) -> Dict[str, str]:
        """
        Change user password.
        
        Args:
            email (str): User's email address.
            old_password (str): Current password.
            new_password (str): New password.
        
        Returns:
            dict: Result of password change attempt.
        """
        if email not in self.users:
            return {"success": False, "error": "User not found"}
        
        if self.users[email]["password"] != old_password:
            return {"success": False, "error": "Current password is incorrect"}
        
        if not self.is_strong_password(new_password):
            return {"success": False, "error": "New password does not meet strength requirements"}
        
        self.users[email]["password"] = new_password
        logger.info(f"Password changed for user: {email}")
        return {"success": True, "message": "Password changed successfully"}


# Unit tests for UserRegistration class
class TestUserRegistration(unittest.TestCase):
    """
    Enhanced unit tests for the UserRegistration class with comprehensive coverage.
    """

    def setUp(self):
        """
        Set up the test environment by creating an instance of the UserRegistration class.
        This instance will be used across all test cases.
        """
        self.registration = UserRegistration()

    def test_initialization(self):
        """Test UserRegistration initialization."""
        self.assertEqual(self.registration.users, {})
        self.assertIsInstance(self.registration.users, dict)

    def test_successful_registration(self):
        """
        Test case for successful user registration.
        It verifies that a valid email and matching strong password results in successful registration.
        """
        result = self.registration.register("user@example.com", "Password123!", "Password123!")
        self.assertTrue(result['success'])
        self.assertEqual(result['message'], "Registration successful, confirmation email sent")
        self.assertIn("user@example.com", self.registration.users)
        self.assertEqual(self.registration.users["user@example.com"]["password"], "Password123!")
        self.assertFalse(self.registration.users["user@example.com"]["confirmed"])

    def test_invalid_email_format(self):
        """
        Test case for invalid email format.
        It verifies that attempting to register with an incorrectly formatted email results in an error.
        """
        result = self.registration.register("userexample.com", "Password123!", "Password123!")
        self.assertFalse(result['success'])
        self.assertEqual(result['error'], "Invalid email format")

    def test_invalid_email_no_at_symbol(self):
        """Test registration with email missing @ symbol."""
        result = self.registration.register("userexample.com", "Password123!", "Password123!")
        self.assertFalse(result['success'])
        self.assertEqual(result['error'], "Invalid email format")

    def test_invalid_email_no_domain_dot(self):
        """Test registration with email missing domain dot."""
        result = self.registration.register("user@domain", "Password123!", "Password123!")
        self.assertFalse(result['success'])
        self.assertEqual(result['error'], "Invalid email format")

    def test_invalid_email_empty_string(self):
        """Test registration with empty email."""
        result = self.registration.register("", "Password123!", "Password123!")
        self.assertFalse(result['success'])
        self.assertEqual(result['error'], "Invalid email format")

    def test_password_mismatch(self):
        """
        Test case for password mismatch.
        It verifies that when the password and confirmation password do not match, registration fails.
        """
        result = self.registration.register("user@example.com", "Password123!", "Password321!")
        self.assertFalse(result['success'])
        self.assertEqual(result['error'], "Passwords do not match")

    def test_weak_password_too_short(self):
        """Test registration with password too short."""
        result = self.registration.register("user@example.com", "Pass1!", "Pass1!")
        self.assertFalse(result['success'])
        self.assertEqual(result['error'], "Password is not strong enough")

    def test_weak_password_no_uppercase(self):
        """Test registration with password containing no uppercase letters."""
        result = self.registration.register("user@example.com", "password123!", "password123!")
        self.assertFalse(result['success'])
        self.assertEqual(result['error'], "Password is not strong enough")

    def test_weak_password_no_lowercase(self):
        """Test registration with password containing no lowercase letters."""
        result = self.registration.register("user@example.com", "PASSWORD123!", "PASSWORD123!")
        self.assertFalse(result['success'])
        self.assertEqual(result['error'], "Password is not strong enough")

    def test_weak_password_no_digits(self):
        """Test registration with password containing no digits."""
        result = self.registration.register("user@example.com", "Password!", "Password!")
        self.assertFalse(result['success'])
        self.assertEqual(result['error'], "Password is not strong enough")

    def test_weak_password_no_special_characters(self):
        """Test registration with password containing no special characters."""
        result = self.registration.register("user@example.com", "Password123", "Password123")
        self.assertFalse(result['success'])
        self.assertEqual(result['error'], "Password is not strong enough")

    def test_weak_password_common_patterns(self):
        """Test registration with password containing common weak patterns."""
        weak_passwords = ["Password123!", "Qwerty123!", "12345678!"]
        
        for password in weak_passwords:
            with self.subTest(password=password):
                result = self.registration.register("user@example.com", password, password)
                self.assertFalse(result['success'])
                self.assertEqual(result['error'], "Password is not strong enough")

    def test_email_already_registered(self):
        """
        Test case for duplicate email registration.
        It verifies that attempting to register an email that has already been registered results in an error.
        """
        # Register first user
        self.registration.register("user@example.com", "Password123!", "Password123!")
        
        # Try to register same email again
        result = self.registration.register("user@example.com", "Password456!", "Password456!")
        self.assertFalse(result['success'])
        self.assertEqual(result['error'], "Email already registered")

    def test_email_already_registered_case_insensitive(self):
        """Test registration with email in different case (case-insensitive check)."""
        # Register first user
        self.registration.register("user@example.com", "Password123!", "Password123!")
        
        # Try to register same email with different case
        result = self.registration.register("USER@EXAMPLE.COM", "Password123!", "Password123!")
        self.assertFalse(result['success'])
        self.assertEqual(result['error'], "Email already registered")

    def test_multiple_user_registration(self):
        """Test registering multiple users."""
        # Register first user
        result1 = self.registration.register("user1@example.com", "Password123!", "Password123!")
        self.assertTrue(result1['success'])
        
        # Register second user
        result2 = self.registration.register("user2@example.com", "Password456!", "Password456!")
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
            "@example.com",      # No local part
            "user@.com",        # Empty domain
            "user@example.",    # No TLD
        ]
        
        for email in invalid_emails:
            with self.subTest(email=email):
                self.assertFalse(self.registration.is_valid_email(email))

    def test_is_strong_password_valid_cases(self):
        """Test is_strong_password with valid passwords."""
        valid_passwords = [
            "Password123!",     # 12 chars, all requirements met
            "MyPass123!",        # 10 chars, all requirements met
            "Test1234!",         # 9 chars, all requirements met
            "a1B2c3D4!",         # 9 chars, all requirements met
            "StrongPass123!"    # 14 chars, all requirements met
        ]
        
        for password in valid_passwords:
            with self.subTest(password=password):
                self.assertTrue(self.registration.is_strong_password(password))

    def test_is_strong_password_invalid_cases(self):
        """Test is_strong_password with invalid passwords."""
        invalid_passwords = [
            "Pass1!",           # 6 chars (too short)
            "Password!",        # No numbers
            "PASSWORD123!",     # No lowercase
            "password123!",     # No uppercase
            "Password123",     # No special characters
            "",                 # Empty string
            "12345678!",        # No letters
            "abcdefgh!",        # No numbers or uppercase
        ]
        
        for password in invalid_passwords:
            with self.subTest(password=password):
                self.assertFalse(self.registration.is_strong_password(password))

    def test_get_user_count(self):
        """Test getting user count."""
        self.assertEqual(self.registration.get_user_count(), 0)
        
        self.registration.register("user@example.com", "Password123!", "Password123!")
        self.assertEqual(self.registration.get_user_count(), 1)

    def test_get_user_info(self):
        """Test getting user information."""
        self.registration.register("user@example.com", "Password123!", "Password123!")
        
        user_info = self.registration.get_user_info("user@example.com")
        self.assertEqual(user_info["password"], "Password123!")
        self.assertFalse(user_info["confirmed"])
        
        # Test non-existent user
        user_info = self.registration.get_user_info("nonexistent@example.com")
        self.assertEqual(user_info, {})

    def test_update_user_status(self):
        """Test updating user confirmation status."""
        self.registration.register("user@example.com", "Password123!", "Password123!")
        
        result = self.registration.update_user_status("user@example.com", True)
        self.assertTrue(result)
        self.assertTrue(self.registration.users["user@example.com"]["confirmed"])
        
        # Test non-existent user
        result = self.registration.update_user_status("nonexistent@example.com", True)
        self.assertFalse(result)

    def test_delete_user(self):
        """Test deleting a user."""
        self.registration.register("user@example.com", "Password123!", "Password123!")
        
        result = self.registration.delete_user("user@example.com")
        self.assertTrue(result)
        self.assertEqual(len(self.registration.users), 0)
        
        # Test deleting non-existent user
        result = self.registration.delete_user("nonexistent@example.com")
        self.assertFalse(result)

    def test_get_all_users(self):
        """Test getting all users."""
        self.registration.register("user1@example.com", "Password123!", "Password123!")
        self.registration.register("user2@example.com", "Password456!", "Password456!")
        
        users = self.registration.get_all_users()
        self.assertEqual(len(users), 2)
        self.assertIn("user1@example.com", users)
        self.assertIn("user2@example.com", users)

    def test_validate_login(self):
        """Test login validation."""
        self.registration.register("user@example.com", "Password123!", "Password123!")
        
        # Valid login
        self.assertTrue(self.registration.validate_login("user@example.com", "Password123!"))
        
        # Invalid password
        self.assertFalse(self.registration.validate_login("user@example.com", "WrongPassword!"))
        
        # Non-existent user
        self.assertFalse(self.registration.validate_login("nonexistent@example.com", "Password123!"))

    def test_change_password(self):
        """Test changing password."""
        self.registration.register("user@example.com", "Password123!", "Password123!")
        
        # Valid password change
        result = self.registration.change_password("user@example.com", "Password123!", "NewPassword123!")
        self.assertTrue(result["success"])
        
        # Invalid old password
        result = self.registration.change_password("user@example.com", "WrongPassword!", "NewPassword123!")
        self.assertFalse(result["success"])
        self.assertEqual(result["error"], "Current password is incorrect")
        
        # Weak new password
        result = self.registration.change_password("user@example.com", "NewPassword123!", "weak")
        self.assertFalse(result["success"])
        self.assertEqual(result["error"], "New password does not meet strength requirements")


if __name__ == '__main__':
    unittest.main()
