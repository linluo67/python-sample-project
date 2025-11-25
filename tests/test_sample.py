"""
Sample test file for demonstration
"""
import pytest


def test_example():
    """Test example function"""
    assert 1 + 1 == 2


def test_string_operations():
    """Test string operations"""
    text = "Hello, World!"
    assert text.lower() == "hello, world!"
    assert len(text) == 13


class TestSampleClass:
    """Sample test class"""
    
    def test_method_one(self):
        """Test method one"""
        assert True
    
    def test_method_two(self):
        """Test method two"""
        result = [1, 2, 3, 4, 5]
        assert len(result) == 5
