# src/domain/exceptions/user_exceptions.py

class PasswordNotMatchingError(Exception):
    """To check if the password and confirm password are same"""
    pass

class UserNotFound(Exception):
    """User not found"""
    pass

class UserAlreadyExist(Exception):
    """Username already exists"""
    pass

class UserInvalidCredentials(Exception):
    """Invalid username or password for login"""
    pass

class UserInvalidToken(Exception):
    """Invalid jwt token from the user"""
    pass

class UserCreationError(Exception):
    """Error creating User or DB failed to generate ID to User"""
    pass
