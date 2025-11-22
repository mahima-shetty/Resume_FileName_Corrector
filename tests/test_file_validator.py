"""
Tests for FileValidator to verify file upload validation.

This test module provides unit tests for file validation functionality.
It verifies that the FileValidator class correctly:
    - Accepts valid file formats (PDF, DOC, DOCX)
    - Rejects invalid file formats with appropriate error messages
    - Enforces the 5MB file size limit
    - Handles edge cases like boundary sizes and missing extensions

These tests ensure that only valid files are processed by the application.
"""

import sys
import os

# Add src directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from file_validator import FileValidator


def test_validate_format_valid() -> None:
    """
    Test validation of valid file formats.
    
    Verifies that all supported formats (PDF, DOC, DOCX) are correctly
    accepted, including case-insensitive variations.
    """
    # Test PDF
    is_valid, error = FileValidator.validate_format("resume.pdf")
    assert is_valid is True
    assert error is None
    
    # Test DOC
    is_valid, error = FileValidator.validate_format("resume.doc")
    assert is_valid is True
    assert error is None
    
    # Test DOCX
    is_valid, error = FileValidator.validate_format("resume.docx")
    assert is_valid is True
    assert error is None
    
    # Test case insensitivity
    is_valid, error = FileValidator.validate_format("resume.PDF")
    assert is_valid is True
    assert error is None
    
    print("✓ Valid format tests passed!")


def test_validate_format_invalid() -> None:
    """
    Test validation of invalid file formats.
    
    Verifies that unsupported formats (TXT, JPG, etc.) and files
    without extensions are properly rejected with error messages.
    """
    # Test TXT
    is_valid, error = FileValidator.validate_format("resume.txt")
    assert is_valid is False
    assert "Unsupported file format" in error
    
    # Test JPG
    is_valid, error = FileValidator.validate_format("image.jpg")
    assert is_valid is False
    assert "Unsupported file format" in error
    
    # Test no extension
    is_valid, error = FileValidator.validate_format("resume")
    assert is_valid is False
    assert "Unsupported file format" in error
    
    print("✓ Invalid format tests passed!")


def test_validate_size_valid() -> None:
    """
    Test validation of valid file sizes.
    
    Verifies that files within the 5MB limit are accepted,
    including the boundary case of exactly 5MB.
    """
    # Test 1MB file
    is_valid, error = FileValidator.validate_size(1 * 1024 * 1024)
    assert is_valid is True
    assert error is None
    
    # Test exactly 5MB file
    is_valid, error = FileValidator.validate_size(5 * 1024 * 1024)
    assert is_valid is True
    assert error is None
    
    # Test small file
    is_valid, error = FileValidator.validate_size(1024)
    assert is_valid is True
    assert error is None
    
    print("✓ Valid size tests passed!")


def test_validate_size_invalid() -> None:
    """
    Test validation of invalid file sizes.
    
    Verifies that files exceeding the 5MB limit are rejected
    with appropriate error messages.
    """
    # Test 5MB + 1 byte
    is_valid, error = FileValidator.validate_size(5 * 1024 * 1024 + 1)
    assert is_valid is False
    assert "exceeds 5MB limit" in error
    
    # Test 10MB file
    is_valid, error = FileValidator.validate_size(10 * 1024 * 1024)
    assert is_valid is False
    assert "exceeds 5MB limit" in error
    
    print("✓ Invalid size tests passed!")


def test_validate_file_complete() -> None:
    """
    Test complete file validation.
    
    Verifies that the main validate_file method correctly combines
    format and size validation, rejecting files that fail either check.
    """
    # Test valid file
    is_valid, error = FileValidator.validate_file("resume.pdf", 1024 * 1024)
    assert is_valid is True
    assert error is None
    
    # Test invalid format
    is_valid, error = FileValidator.validate_file("resume.txt", 1024 * 1024)
    assert is_valid is False
    assert error is not None
    
    # Test invalid size
    is_valid, error = FileValidator.validate_file("resume.pdf", 10 * 1024 * 1024)
    assert is_valid is False
    assert error is not None
    
    print("✓ Complete validation tests passed!")


if __name__ == "__main__":
    test_validate_format_valid()
    test_validate_format_invalid()
    test_validate_size_valid()
    test_validate_size_invalid()
    test_validate_file_complete()
    print("\n✅ All file validator tests passed successfully!")
