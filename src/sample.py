"""Sample module for demonstration"""


def process_data(data):
    """
    Process input data
    
    Args:
        data: Input data to process
        
    Returns:
        Processed data
    """
    if not data:
        return None
    return [item * 2 for item in data]


def calculate_sum(numbers):
    """
    Calculate sum of numbers
    
    Args:
        numbers: List of numbers
        
    Returns:
        Sum of all numbers
    """
    return sum(numbers)
