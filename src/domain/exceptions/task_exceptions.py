# src/domain/exceptions/task_exceptions.py

class TaskAlreadyExistsError(Exception):
    """Raised when a task with the same name already exists for the user."""
    pass

class TaskNotFoundError(Exception):
    """Raised when a task is not found."""
    pass

class TaskInsufficientData(Exception):
    """Insufficient data provided"""
    pass
