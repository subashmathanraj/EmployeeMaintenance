# This module defines custom exceptions for the application

class DatabaseError(Exception):
    """Custom exception for database errors."""
    pass

class InvalidInputError(Exception):
    """Custom exception for invalid user input."""
    pass
