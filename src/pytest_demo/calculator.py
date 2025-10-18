"""
Calculator class for basic mathematical operations
"""


class Calculator:
    """A simple calculator class that provides basic mathematical operations."""
    
    def __init__(self):
        """Initialize the calculator."""
        pass
    
    def add(self, a: int, b: int) -> int:
        """
        Add two numbers.
        
        Args:
            a (int): First number
            b (int): Second number
            
        Returns:
            int: Sum of a and b
        """
        return a + b
    
    def subtract(self, a: int, b: int) -> int:
        """
        Subtract two numbers.
        
        Args:
            a (int): First number
            b (int): Second number
            
        Returns:
            int: Difference of a and b
        """
        return a - b
    
    def multiply(self, a: int, b: int) -> int:
        """
        Multiply two numbers.
        
        Args:
            a (int): First number
            b (int): Second number
            
        Returns:
            int: Product of a and b
        """
        return a * b
    
    def divide(self, a: int, b: int) -> float:
        """
        Divide two numbers.
        
        Args:
            a (int): Dividend
            b (int): Divisor
            
        Returns:
            float: Quotient of a and b
            
        Raises:
            ZeroDivisionError: If b is zero
        """
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b
    
    def power(self, a: int, b: int) -> int:
        """
        Calculate a to the power of b.
        
        Args:
            a (int): Base number
            b (int): Exponent
            
        Returns:
            int: a raised to the power of b
        """
        return a ** b
    
    def square_root(self, a: float) -> float:
        """
        Calculate the square root of a number.
        
        Args:
            a (float): Number to calculate square root of
            
        Returns:
            float: Square root of a
            
        Raises:
            ValueError: If a is negative
        """
        if a < 0:
            raise ValueError("Cannot calculate square root of negative number")
        return a ** 0.5
    
    def percentage(self, value: float, percentage: float) -> float:
        """
        Calculate percentage of a value.
        
        Args:
            value (float): The base value
            percentage (float): The percentage to calculate
            
        Returns:
            float: The percentage of the value
        """
        return (value * percentage) / 100