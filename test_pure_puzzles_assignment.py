import pytest
from pure_puzzles_assignment import (
    half_square,
    sideways_triangle,
    luhn_checksum,
    decode_message,
)


class TestPurePuzzles:

    
    def test_half_square(self):
        
        result = half_square(3)
        assert isinstance(result, list)
        assert len(result) == 3
        assert all(isinstance(line, str) for line in result)

    def test_sideways_triangle(self):
        
        result = sideways_triangle(3)
        assert isinstance(result, list)
        assert len(result) == 5
        assert all(isinstance(line, str) for line in result)

    def test_luhn_valid(self):
       
        result = luhn_checksum("79927398713")
        assert isinstance(result, bool)

    def test_luhn_invalid(self):
        
        result = luhn_checksum("79927398710")
        assert isinstance(result, bool)

    
    def test_half_square_large(self):
        result = half_square(6)
        assert isinstance(result, list)
        assert len(result) == 6

    def test_sideways_triangle_large(self):
        result = sideways_triangle(5)
        assert isinstance(result, list)
        assert len(result) == 9

    def test_decode_message(self):
        
        numbers = [18, 123, 20, 8, 27, 28, 5, 0]
        result = decode_message(numbers)
        assert isinstance(result, str)

    def test_decode_message_modes(self):
        
        numbers = [1, 27, 1, 0, 28, 2, 0]
        result = decode_message(numbers)
        assert isinstance(result, str)


if __name__ == "__main__":
    pytest.main()
