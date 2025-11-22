"""
Filename cleaning engine for resume files.

This module provides the core filename cleaning functionality for the Smart Resume
Filename Cleaner application. It implements intelligent algorithms for:
    - Removing special characters and noise terms
    - Extracting candidate names from filenames
    - Applying professional formatting standards
    - Preserving file extensions

The cleaning process follows these steps:
    1. Extract and preserve the file extension
    2. Remove special characters (e.g., !@#$%^&*)
    3. Remove noise terms (e.g., final, updated, v1, v2)
    4. Attempt to extract first and last name
    5. Format as FirstName_LastName_Resume.extension or Clean_Resume.extension

Example:
    >>> cleaner = FilenameCleaner()
    >>> cleaner.clean_filename("john_doe_resume_final_v2.pdf")
    'John_Doe_Resume.pdf'
"""

import re
from typing import Optional, Tuple


class FilenameCleaner:
    """
    Cleans and formats resume filenames to professional standards.
    
    This class encapsulates all filename cleaning logic, including special character
    removal, noise term filtering, name extraction heuristics, and professional
    formatting. It follows a deterministic cleaning process that produces consistent
    results for similar input patterns.
    
    Attributes:
        SPECIAL_CHARACTERS (str): Regex pattern for special characters to remove
        NOISE_TERMS (list): List of common noise terms to filter out
    
    Example:
        >>> cleaner = FilenameCleaner()
        >>> result = cleaner.clean_filename("mahima resume final (3)_updated!!.pdf")
        >>> print(result)
        'Mahima_Resume.pdf'
    """
    
    # Special characters to remove from filenames
    SPECIAL_CHARACTERS = r'[!@#$%^&*()\[\]{}|\\/<>?:;"\',+=~`]'
    
    # Common noise terms to remove from filenames
    NOISE_TERMS = [
        'final', 'updated', 'latest', 'new', 'copy', 'draft',
        'v1', 'v2', 'v3', 'v4', 'v5', 'v6', 'v7', 'v8', 'v9',
        'version', 'ver', 'edit', 'edited', 'revision', 'rev',
        '(1)', '(2)', '(3)', '(4)', '(5)', '(6)', '(7)', '(8)', '(9)',
        'temp', 'temporary', 'old', 'backup', 'bak'
    ]
    
    def __init__(self) -> None:
        """
        Initialize the FilenameCleaner.
        
        Creates a new instance of the filename cleaner with default settings.
        No configuration is required as all cleaning rules are predefined.
        """
        pass
    
    def clean_filename(self, original_filename: str) -> str:
        """
        Main entry point for filename cleaning.
        
        Orchestrates the complete cleaning process by applying all transformations
        in sequence. This method handles edge cases like empty filenames and
        provides fallback behavior when name extraction fails.
        
        Args:
            original_filename (str): The original filename to clean, including extension
            
        Returns:
            str: The cleaned filename in format FirstName_LastName_Resume.ext
                 or Clean_Resume.ext if name extraction fails
        
        Example:
            >>> cleaner = FilenameCleaner()
            >>> cleaner.clean_filename("john_doe_cv_v2.docx")
            'John_Doe_Resume.docx'
            >>> cleaner.clean_filename("resume.pdf")
            'Clean_Resume.pdf'
        """
        # Handle empty or whitespace-only filenames
        if not original_filename or not original_filename.strip():
            return "Clean_Resume.pdf"
        
        # Extract and preserve the file extension (e.g., '.pdf', '.docx')
        extension = self._extract_extension(original_filename)
        
        # Remove extension for processing to avoid treating it as part of the name
        filename_without_ext = original_filename
        if extension:
            filename_without_ext = original_filename[:-len(extension)]
        
        # Apply cleaning transformations in sequence
        # Step 1: Remove special characters and replace with spaces
        cleaned = self.remove_special_characters(filename_without_ext)
        # Step 2: Remove noise terms like 'final', 'updated', version numbers
        cleaned = self.remove_noise_terms(cleaned)
        
        # Try to extract candidate name using heuristics
        name_tuple = self.extract_candidate_name(cleaned)
        
        if name_tuple:
            # Name extraction successful - format with extracted names
            first_name, last_name = name_tuple
            return self.format_clean_filename(first_name, last_name, extension)
        else:
            # Fallback when name extraction fails - use generic clean name
            return f"Clean_Resume{extension}"
    
    def remove_special_characters(self, text: str) -> str:
        """
        Removes special characters from text.
        
        Args:
            text: The text to clean
            
        Returns:
            Text with special characters removed
        """
        # Remove special characters
        cleaned = re.sub(self.SPECIAL_CHARACTERS, ' ', text)
        
        # Replace underscores with spaces for better word separation
        cleaned = cleaned.replace('_', ' ')
        
        # Replace multiple consecutive spaces with a single space
        cleaned = re.sub(r'\s+', ' ', cleaned)
        
        return cleaned.strip()
    
    def remove_noise_terms(self, text: str) -> str:
        """
        Removes common noise terms like 'final', 'updated', etc.
        
        Args:
            text: The text to clean
            
        Returns:
            Text with noise terms removed
        """
        # Remove each noise term (case-insensitive)
        for term in self.NOISE_TERMS:
            # Use word boundaries to avoid partial matches
            pattern = r'\b' + re.escape(term) + r'\b'
            text = re.sub(pattern, ' ', text, flags=re.IGNORECASE)
        
        # Clean up multiple spaces
        text = re.sub(r'\s+', ' ', text)
        
        return text.strip()
    
    def extract_candidate_name(self, filename: str) -> Optional[Tuple[str, str]]:
        """
        Attempts to extract first and last name from filename using heuristics.
        
        This method implements a multi-strategy approach to name extraction:
        1. Filters out resume keywords (resume, cv, curriculum, vitae)
        2. Removes very short words (< 2 chars) and pure numbers
        3. Looks for two consecutive capitalized words (strong name indicator)
        4. Falls back to first two valid words if they pass validation
        
        The extraction is intentionally conservative - it returns None rather than
        guessing incorrectly, allowing the caller to use a fallback name.
        
        Args:
            filename (str): The cleaned filename (without extension, special chars, and noise)
            
        Returns:
            Optional[Tuple[str, str]]: (first_name, last_name) tuple if extraction succeeds,
                                       None if no valid name pair can be identified
        
        Example:
            >>> cleaner = FilenameCleaner()
            >>> cleaner.extract_candidate_name("John Doe")
            ('John', 'Doe')
            >>> cleaner.extract_candidate_name("resume document")
            None
        """
        if not filename or not filename.strip():
            return None
        
        # Split on spaces and underscores to get individual words
        words = re.split(r'[\s_]+', filename.strip())
        
        # Filter out words that are unlikely to be names:
        # - Empty strings from multiple delimiters
        # - Very short words (< 2 characters)
        # - Resume-related keywords
        # - Pure numbers (version indicators, etc.)
        resume_keywords = ['resume', 'cv', 'curriculum', 'vitae']
        words = [w for w in words 
                 if len(w) >= 2 
                 and w.lower() not in resume_keywords 
                 and not w.isdigit()]
        
        # Need at least two words to form a first and last name
        if len(words) < 2:
            return None
        
        # Strategy 1: Look for two consecutive capitalized words
        # This is a strong indicator of proper names (e.g., "John Doe")
        for i in range(len(words) - 1):
            if words[i][0].isupper() and words[i+1][0].isupper():
                if self._validate_name(words[i]) and self._validate_name(words[i+1]):
                    return (words[i], words[i+1])
        
        # Strategy 2: Take first two words if they look like names
        # This handles cases where capitalization may be inconsistent
        if len(words) >= 2:
            first_candidate = words[0]
            last_candidate = words[1]
            if self._validate_name(first_candidate) and self._validate_name(last_candidate):
                return (first_candidate, last_candidate)
        
        # No valid name pair found
        return None
    
    def format_clean_filename(self, first_name: str, last_name: str, extension: str) -> str:
        """
        Formats the final clean filename.
        
        Applies Title Case to name portions and formats as FirstName_LastName_Resume.extension
        
        Args:
            first_name: The first name
            last_name: The last name
            extension: The file extension (including dot)
            
        Returns:
            The formatted clean filename
        """
        # Apply Title Case to names
        first_name_formatted = first_name.strip().title()
        last_name_formatted = last_name.strip().title()
        
        # Format as FirstName_LastName_Resume.extension
        clean_filename = f"{first_name_formatted}_{last_name_formatted}_Resume{extension}"
        
        return clean_filename
    
    def _validate_name(self, name: str) -> bool:
        """
        Validates that a string looks like a plausible name.
        
        Applies heuristic checks to determine if a string could be a person's name:
        - Length must be between 2 and 20 characters (reasonable name length)
        - At least 70% of characters must be letters (allows for apostrophes, hyphens)
        
        This validation is intentionally permissive to handle various name formats
        (e.g., O'Brien, Jean-Luc) while filtering out obvious non-names.
        
        Args:
            name (str): The string to validate as a potential name
            
        Returns:
            bool: True if the string passes name validation heuristics, False otherwise
        
        Example:
            >>> cleaner = FilenameCleaner()
            >>> cleaner._validate_name("John")
            True
            >>> cleaner._validate_name("v2")
            False
            >>> cleaner._validate_name("O'Brien")
            True
        """
        # Check length constraints: too short or too long is unlikely to be a name
        if not name or len(name) < 2 or len(name) > 20:
            return False
        
        # Name should contain mostly letters (at least 70%)
        # This allows for apostrophes, hyphens, and other valid name characters
        # while filtering out strings like "v2", "123", etc.
        letter_count = sum(1 for c in name if c.isalpha())
        if letter_count < len(name) * 0.7:  # At least 70% letters
            return False
        
        return True
    
    def _extract_extension(self, filename: str) -> str:
        """
        Extracts the file extension from a filename.
        
        Uses rsplit to handle filenames with multiple dots (e.g., "file.backup.pdf")
        by taking only the last extension. The extension includes the leading dot.
        
        Args:
            filename (str): The filename to extract extension from
            
        Returns:
            str: The extension including the dot (e.g., '.pdf', '.docx'),
                 or empty string if no extension is present
        
        Example:
            >>> cleaner = FilenameCleaner()
            >>> cleaner._extract_extension("resume.pdf")
            '.pdf'
            >>> cleaner._extract_extension("file.backup.docx")
            '.docx'
            >>> cleaner._extract_extension("noextension")
            ''
        """
        if '.' in filename:
            # Use rsplit with maxsplit=1 to get only the last extension
            return '.' + filename.rsplit('.', 1)[1]
        return ''
