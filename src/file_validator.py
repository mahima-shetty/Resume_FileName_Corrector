"""
File validation utilities for resume uploads.

This module provides validation functionality for uploaded resume files,
ensuring they meet format and size requirements before processing.

Validation Rules:
    - Supported formats: PDF, DOC, DOCX (case-insensitive)
    - Maximum file size: 5MB (5,242,880 bytes)
    - Single file upload only

The validator uses a static method design pattern since no instance state
is required. All validation logic is stateless and deterministic.

Example:
    >>> is_valid, error = FileValidator.validate_file("resume.pdf", 1024000)
    >>> if is_valid:
    ...     print("File is valid!")
    >>> else:
    ...     print(f"Validation error: {error}")
"""

from typing import Optional, Tuple


class FileValidator:
    """
    Validates uploaded resume files for format and size constraints.
    
    This class provides static methods for validating file uploads against
    the application's requirements. It checks both file format (extension)
    and file size, returning user-friendly error messages for invalid files.
    
    All methods are static as no instance state is needed for validation.
    
    Class Attributes:
        SUPPORTED_FORMATS (list): List of allowed file extensions
        MAX_FILE_SIZE (int): Maximum file size in bytes (5MB)
    
    Example:
        >>> # Validate a complete file
        >>> is_valid, error = FileValidator.validate_file("resume.pdf", 2048000)
        >>> print(is_valid)
        True
        
        >>> # Validate just the format
        >>> is_valid, error = FileValidator.validate_format("document.txt")
        >>> print(error)
        'Unsupported file format. Please upload PDF, DOC, or DOCX files.'
    """
    
    # Supported file formats
    SUPPORTED_FORMATS = ['pdf', 'doc', 'docx']
    
    # Maximum file size in bytes (5MB)
    MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB
    
    @staticmethod
    def validate_file(filename: str, file_size: int) -> Tuple[bool, Optional[str]]:
        """
        Validates a file for both format and size constraints.
        
        This is the main validation entry point that performs comprehensive
        validation by checking both format and size. It short-circuits on the
        first validation failure to provide immediate feedback.
        
        Args:
            filename (str): The name of the uploaded file (must include extension)
            file_size (int): The size of the file in bytes
            
        Returns:
            Tuple[bool, Optional[str]]: A tuple containing:
                - is_valid (bool): True if file passes all validation, False otherwise
                - error_message (Optional[str]): None if valid, descriptive error message if invalid
        
        Example:
            >>> # Valid file
            >>> is_valid, error = FileValidator.validate_file("resume.pdf", 1024000)
            >>> print(is_valid, error)
            (True, None)
            
            >>> # Invalid format
            >>> is_valid, error = FileValidator.validate_file("resume.txt", 1024000)
            >>> print(is_valid, error)
            (False, 'Unsupported file format. Please upload PDF, DOC, or DOCX files.')
            
            >>> # File too large
            >>> is_valid, error = FileValidator.validate_file("resume.pdf", 10485760)
            >>> print(is_valid, error)
            (False, 'File size exceeds 5MB limit. Please upload a smaller file.')
        """
        # Validate file format first (fail fast if format is wrong)
        format_valid, format_error = FileValidator.validate_format(filename)
        if not format_valid:
            return False, format_error
        
        # Validate file size
        size_valid, size_error = FileValidator.validate_size(file_size)
        if not size_valid:
            return False, size_error
        
        # All validations passed
        return True, None
    
    @staticmethod
    def validate_format(filename: str) -> Tuple[bool, Optional[str]]:
        """
        Validates that the file format is supported.
        
        Checks if the file extension is one of the supported formats (PDF, DOC, DOCX).
        The validation is case-insensitive, so 'PDF', 'pdf', and 'Pdf' are all valid.
        
        Args:
            filename (str): The name of the uploaded file (must include extension)
            
        Returns:
            Tuple[bool, Optional[str]]: A tuple containing:
                - is_valid (bool): True if format is supported, False otherwise
                - error_message (Optional[str]): None if valid, error message if invalid
        
        Example:
            >>> FileValidator.validate_format("resume.pdf")
            (True, None)
            >>> FileValidator.validate_format("resume.PDF")
            (True, None)
            >>> FileValidator.validate_format("resume.txt")
            (False, 'Unsupported file format. Please upload PDF, DOC, or DOCX files.')
            >>> FileValidator.validate_format("noextension")
            (False, 'Unsupported file format. Please upload PDF, DOC, or DOCX files.')
        """
        # Check if filename has an extension
        if not filename or '.' not in filename:
            return False, "Unsupported file format. Please upload PDF, DOC, or DOCX files."
        
        # Extract extension (case-insensitive) using rsplit to handle multiple dots
        extension = filename.rsplit('.', 1)[1].lower()
        
        # Check if extension is in the supported formats list
        if extension not in FileValidator.SUPPORTED_FORMATS:
            return False, "Unsupported file format. Please upload PDF, DOC, or DOCX files."
        
        return True, None
    
    @staticmethod
    def validate_size(file_size: int) -> Tuple[bool, Optional[str]]:
        """
        Validates that the file size is within the maximum limit.
        
        The maximum file size is set to 5MB (5,242,880 bytes) to prevent
        memory issues and ensure reasonable processing times. Files exactly
        at the limit are considered valid.
        
        Args:
            file_size (int): The size of the file in bytes
            
        Returns:
            Tuple[bool, Optional[str]]: A tuple containing:
                - is_valid (bool): True if size is within limit, False otherwise
                - error_message (Optional[str]): None if valid, error message if too large
        
        Example:
            >>> # Valid size (1MB)
            >>> FileValidator.validate_size(1048576)
            (True, None)
            
            >>> # Valid size (exactly 5MB)
            >>> FileValidator.validate_size(5242880)
            (True, None)
            
            >>> # Invalid size (5MB + 1 byte)
            >>> FileValidator.validate_size(5242881)
            (False, 'File size exceeds 5MB limit. Please upload a smaller file.')
        """
        # Check if file size exceeds the maximum allowed size
        if file_size > FileValidator.MAX_FILE_SIZE:
            return False, "File size exceeds 5MB limit. Please upload a smaller file."
        
        return True, None
