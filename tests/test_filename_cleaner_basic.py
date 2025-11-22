"""
Basic tests for FilenameCleaner to verify implementation.

This test module provides unit tests for the core filename cleaning functionality.
It verifies that the FilenameCleaner class correctly:
    - Cleans complete filenames end-to-end
    - Removes special characters
    - Removes noise terms
    - Extracts candidate names
    - Formats clean filenames with proper Title Case

These tests use specific examples to validate expected behavior and catch
regressions in the cleaning logic.
"""

import sys
import os

# Add src directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from filename_cleaner import FilenameCleaner


def test_basic_cleaning() -> None:
    """
    Test basic filename cleaning functionality with common examples.
    
    Verifies that the cleaner correctly handles:
    - Names with underscores and version numbers
    - Generic resume filenames without names
    - Names with spaces and noise terms
    """
    cleaner = FilenameCleaner()
    
    # Test case: "john_doe_cv_v2.docx" → "John_Doe_Resume.docx"
    result = cleaner.clean_filename("john_doe_cv_v2.docx")
    assert result == "John_Doe_Resume.docx", f"Expected 'John_Doe_Resume.docx', got '{result}'"
    
    # Test case: "resume.pdf" → "Clean_Resume.pdf"
    result = cleaner.clean_filename("resume.pdf")
    assert result == "Clean_Resume.pdf", f"Expected 'Clean_Resume.pdf', got '{result}'"
    
    # Test case with clear first and last name
    result = cleaner.clean_filename("Jane Smith Resume Final.pdf")
    assert result == "Jane_Smith_Resume.pdf", f"Expected 'Jane_Smith_Resume.pdf', got '{result}'"
    
    print("✓ All basic tests passed!")


def test_special_characters_removal() -> None:
    """
    Test special character removal.
    
    Verifies that common special characters (!@#$%^&*) are properly
    removed from filenames during the cleaning process.
    """
    cleaner = FilenameCleaner()
    
    text = "test!@#$%file"
    result = cleaner.remove_special_characters(text)
    assert "!" not in result
    assert "@" not in result
    assert "#" not in result
    
    print("✓ Special characters removal test passed!")


def test_noise_terms_removal() -> None:
    """
    Test noise terms removal.
    
    Verifies that common noise terms (final, updated, v2, etc.) are
    properly filtered out while preserving actual name components.
    """
    cleaner = FilenameCleaner()
    
    text = "john doe resume final updated v2"
    result = cleaner.remove_noise_terms(text)
    assert "final" not in result.lower()
    assert "updated" not in result.lower()
    assert "v2" not in result.lower()
    assert "john" in result.lower()
    assert "doe" in result.lower()
    
    print("✓ Noise terms removal test passed!")


def test_name_extraction() -> None:
    """
    Test name extraction heuristics.
    
    Verifies that the cleaner can correctly identify and extract
    first and last names from various filename patterns.
    """
    cleaner = FilenameCleaner()
    
    # Test with clear names
    result = cleaner.extract_candidate_name("John Doe")
    assert result == ("John", "Doe"), f"Expected ('John', 'Doe'), got {result}"
    
    # Test with resume keyword
    result = cleaner.extract_candidate_name("jane smith resume")
    assert result == ("jane", "smith"), f"Expected ('jane', 'smith'), got {result}"
    
    print("✓ Name extraction test passed!")


def test_format_clean_filename() -> None:
    """
    Test clean filename formatting.
    
    Verifies that the formatter correctly applies Title Case and
    creates properly formatted FirstName_LastName_Resume.ext filenames.
    """
    cleaner = FilenameCleaner()
    
    result = cleaner.format_clean_filename("john", "doe", ".pdf")
    assert result == "John_Doe_Resume.pdf", f"Expected 'John_Doe_Resume.pdf', got '{result}'"
    
    result = cleaner.format_clean_filename("MARY", "JANE", ".docx")
    assert result == "Mary_Jane_Resume.docx", f"Expected 'Mary_Jane_Resume.docx', got '{result}'"
    
    print("✓ Format clean filename test passed!")


if __name__ == "__main__":
    test_basic_cleaning()
    test_special_characters_removal()
    test_noise_terms_removal()
    test_name_extraction()
    test_format_clean_filename()
    print("\n✅ All tests passed successfully!")
