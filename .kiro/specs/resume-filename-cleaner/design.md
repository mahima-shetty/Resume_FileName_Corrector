# Design Document

## Overview

The Smart Resume Filename Cleaner is a single-page web application built with Python Streamlit that processes resume files entirely in the browser. The application provides a simple upload interface, applies intelligent filename cleaning algorithms, and allows users to preview and download their files with professional filenames. The architecture emphasizes client-side processing, minimal dependencies, and a clean user experience.

## Architecture

The application follows a simple three-layer architecture:

1. **Presentation Layer (Streamlit UI)**
   - File upload widget with drag-and-drop support
   - Preview and editing interface
   - Download trigger mechanism

2. **Business Logic Layer (Python)**
   - Filename parsing and extraction
   - Cleaning and transformation rules
   - Validation logic

3. **Data Layer (In-Memory)**
   - Temporary file storage in session state
   - No persistent storage or database

The application uses Streamlit's session state to maintain file data and user preferences during the browser session. All file processing occurs server-side but files are immediately discarded after download.

## Components and Interfaces

### 1. File Upload Component

**Responsibilities:**
- Accept file uploads via Streamlit's file_uploader widget
- Validate file format (PDF, DOC, DOCX)
- Validate file size (max 5MB)
- Display error messages for invalid uploads

**Interface:**
```python
def handle_file_upload() -> Optional[UploadedFile]:
    """
    Handles file upload and validation.
    Returns the uploaded file object or None if validation fails.
    """
    pass
```

### 2. Filename Cleaning Engine

**Responsibilities:**
- Parse original filename
- Extract candidate name using pattern matching
- Remove special characters and noise terms
- Apply formatting rules (Title Case, underscores)
- Generate clean filename

**Interface:**
```python
class FilenameCleaner:
    def clean_filename(self, original_filename: str) -> str:
        """
        Main entry point for filename cleaning.
        Returns the cleaned filename.
        """
        pass
    
    def extract_candidate_name(self, filename: str) -> Optional[Tuple[str, str]]:
        """
        Attempts to extract first and last name from filename.
        Returns (first_name, last_name) or None if extraction fails.
        """
        pass
    
    def remove_special_characters(self, text: str) -> str:
        """
        Removes special characters from text.
        """
        pass
    
    def remove_noise_terms(self, text: str) -> str:
        """
        Removes common noise terms like 'final', 'updated', etc.
        """
        pass
    
    def format_clean_filename(self, first_name: str, last_name: str, extension: str) -> str:
        """
        Formats the final clean filename.
        """
        pass
```

### 3. Preview and Edit Component

**Responsibilities:**
- Display original vs cleaned filename comparison
- Provide editable text input for filename customization
- Show visual transformation feedback
- Handle custom name override

**Interface:**
```python
def display_preview(original: str, cleaned: str) -> str:
    """
    Displays filename preview and returns user-edited filename.
    """
    pass
```

### 4. Download Component

**Responsibilities:**
- Trigger file download with new filename
- Preserve original file content
- Clear session state after download

**Interface:**
```python
def trigger_download(file_data: bytes, filename: str, mime_type: str) -> None:
    """
    Triggers browser download with the cleaned filename.
    """
    pass
```

### 5. Configuration Component

**Responsibilities:**
- Manage optional settings (capitalization toggle, custom name input)
- Store user preferences in session state
- Apply preferences to cleaning logic

**Interface:**
```python
class CleaningConfig:
    preserve_capitalization: bool = False
    custom_first_name: Optional[str] = None
    custom_last_name: Optional[str] = None
    
    def apply_to_cleaner(self, cleaner: FilenameCleaner) -> None:
        """
        Applies configuration to the cleaning engine.
        """
        pass
```

## Data Models

### UploadedFile
```python
@dataclass
class UploadedFile:
    name: str
    content: bytes
    size: int
    mime_type: str
```

### CleanedFilename
```python
@dataclass
class CleanedFilename:
    original: str
    cleaned: str
    first_name: Optional[str]
    last_name: Optional[str]
    extension: str
    extraction_successful: bool
```

### FilenameHistory
```python
@dataclass
class FilenameHistoryEntry:
    timestamp: datetime
    original: str
    cleaned: str

class FilenameHistory:
    entries: List[FilenameHistoryEntry]
    
    def add_entry(self, original: str, cleaned: str) -> None:
        pass
    
    def get_recent(self, limit: int = 10) -> List[FilenameHistoryEntry]:
        pass
```

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*


### Property 1: Filename cleaning transformation completeness
*For any* filename string containing special characters, multiple spaces, or noise terms, the cleaning function should remove all special characters, replace consecutive spaces with single underscores, and remove all noise terms from the defined list.
**Validates: Requirements 2.1, 2.2, 2.3**

### Property 2: File format validation
*For any* file extension, the validation function should accept only PDF, DOC, and DOCX formats and reject all other formats with an appropriate error message.
**Validates: Requirements 1.2, 1.4**

### Property 3: Single file upload constraint
*For any* sequence of file upload attempts, the system should maintain only one active file in session state at any given time.
**Validates: Requirements 1.5**

### Property 4: Name extraction attempt universality
*For any* valid filename input, the system should attempt to extract a candidate name regardless of the filename structure.
**Validates: Requirements 2.4**

### Property 5: Clean filename format with extracted names
*For any* successfully extracted first and last name pair, the formatted clean filename should follow the pattern FirstName_LastName_Resume.extension with Title Case applied to name portions and the original extension preserved.
**Validates: Requirements 2.5, 2.7**

### Property 6: Extension preservation invariant
*For any* filename with any extension, the cleaning process should preserve the exact original file extension in the output.
**Validates: Requirements 2.7**

### Property 7: Preview display completeness
*For any* generated clean filename, the preview interface should display both the original filename and the cleaned filename to the user.
**Validates: Requirements 3.1**

### Property 8: Preview update reactivity
*For any* user modification to the editable filename field, the system should update the preview state to reflect the changes.
**Validates: Requirements 3.3**

### Property 9: Download filename correctness
*For any* clean filename (whether generated or user-edited), clicking the download button should trigger a file download with exactly that filename.
**Validates: Requirements 3.5**

### Property 10: Session data non-persistence
*For any* file processed during a session, after the session ends, no file data or filename information should remain in browser storage.
**Validates: Requirements 4.3**

### Property 11: Responsive layout adaptation
*For any* viewport width, the interface should adapt its layout appropriately, with different layouts for widths above and below 768 pixels.
**Validates: Requirements 5.1**

### Property 12: Error message display
*For any* error condition (invalid format, size exceeded, processing failure), the system should display a clear error message describing the specific issue.
**Validates: Requirements 6.2**

### Property 13: Transformation feedback visibility
*For any* filename processing operation, the system should display some form of visual feedback (animation, progress indicator, or status message) during the operation.
**Validates: Requirements 6.1**

### Property 14: Change highlighting
*For any* cleaned filename that differs from the original, the preview should indicate or highlight what changes were made.
**Validates: Requirements 6.3**

### Property 15: Capitalization toggle behavior
*For any* filename, when the capitalization preservation toggle is enabled, the output should maintain the original capitalization instead of applying Title Case.
**Validates: Requirements 7.1**

### Property 16: Custom name override precedence
*For any* filename, when a custom name is provided by the user, the system should use the custom name instead of the extracted candidate name.
**Validates: Requirements 7.2**

### Property 17: Filename history accumulation
*For any* sequence of filename cleaning operations during a session, the history should accumulate all cleaned filenames in chronological order.
**Validates: Requirements 7.3**

## Error Handling

The application implements comprehensive error handling at multiple levels:

### File Upload Errors
- **Invalid Format**: Display error message "Unsupported file format. Please upload PDF, DOC, or DOCX files."
- **File Too Large**: Display error message "File size exceeds 5MB limit. Please upload a smaller file."
- **Upload Failure**: Display error message "Failed to upload file. Please try again."

### Filename Processing Errors
- **Empty Filename**: Fallback to "Clean_Resume.extension"
- **No Extractable Name**: Fallback to "Clean_Resume.extension"
- **Invalid Characters Only**: Fallback to "Clean_Resume.extension"

### Download Errors
- **Browser Compatibility**: Provide fallback download mechanism for older browsers
- **Download Blocked**: Display message instructing user to check browser settings

### Session State Errors
- **State Corruption**: Reset session state and display message to retry
- **Memory Issues**: Clear session state and display warning about file size

All errors should be logged to browser console for debugging while displaying user-friendly messages in the UI.

## Testing Strategy

The application will employ both unit testing and property-based testing to ensure correctness and robustness.

### Unit Testing Approach

Unit tests will verify specific examples and edge cases:

- **File Upload Component**:
  - Test upload of valid PDF, DOC, DOCX files
  - Test rejection of invalid formats (txt, jpg, etc.)
  - Test file size boundary (exactly 5MB, 5MB + 1 byte)
  - Test empty file upload

- **Filename Cleaning Engine**:
  - Test specific transformation examples:
    - "mahima resume final (3)_updated!!.pdf" → "Mahima_Resume.pdf"
    - "john_doe_cv_v2.docx" → "John_Doe_Resume.docx"
    - "resume.pdf" → "Clean_Resume.pdf"
  - Test edge cases:
    - Empty filename
    - Filename with only special characters
    - Filename with no spaces
    - Single-word filename

- **Preview Component**:
  - Test display of original and cleaned filenames
  - Test editable field functionality
  - Test download button presence

- **Configuration Component**:
  - Test capitalization toggle on/off
  - Test custom name input override
  - Test history tracking

### Property-Based Testing Approach

Property-based tests will verify universal properties across many randomly generated inputs using the **Hypothesis** library for Python.

**Configuration**: Each property-based test should run a minimum of 100 iterations to ensure thorough coverage of the input space.

**Test Tagging**: Each property-based test must include a comment explicitly referencing the correctness property from this design document using the format:
```python
# Feature: resume-filename-cleaner, Property 1: Filename cleaning transformation completeness
```

**Property Test Coverage**:

- **Property 1**: Generate random filenames with various special characters, multiple spaces, and noise terms; verify all are cleaned
- **Property 2**: Generate random file extensions; verify only PDF/DOC/DOCX are accepted
- **Property 3**: Generate sequences of file uploads; verify only one file is active
- **Property 5**: Generate random name pairs; verify format matches FirstName_LastName_Resume.ext
- **Property 6**: Generate filenames with random extensions; verify extension is preserved
- **Property 8**: Generate random filename edits; verify preview updates
- **Property 9**: Generate random clean filenames; verify download uses correct name
- **Property 10**: Simulate session end; verify no data persists
- **Property 11**: Generate random viewport widths; verify layout adapts
- **Property 12**: Generate various error conditions; verify error messages appear
- **Property 15**: Generate random filenames with toggle on/off; verify capitalization handling
- **Property 16**: Generate random custom names; verify they override extraction
- **Property 17**: Generate sequences of cleanings; verify history accumulates

**Smart Generators**: Property tests should use intelligent generators that:
- Generate realistic filename patterns (names + noise terms + special chars)
- Generate edge cases (empty strings, very long names, unicode characters)
- Generate valid and invalid file extensions
- Generate realistic viewport dimensions
- Constrain inputs to valid ranges where appropriate

### Integration Testing

While the focus is on unit and property tests, basic integration tests should verify:
- End-to-end flow: upload → clean → preview → download
- Configuration changes affect cleaning behavior
- Session state management across multiple operations

## Implementation Notes

### Technology Stack
- **Framework**: Streamlit (Python)
- **File Handling**: Built-in Python file I/O
- **String Processing**: Python regex and string methods
- **Testing**: pytest for unit tests, Hypothesis for property-based tests
- **UI Styling**: Streamlit's built-in theming with custom CSS

### Streamlit-Specific Considerations

Since Streamlit reruns the entire script on each interaction, special attention is needed for:

1. **Session State Management**: Use `st.session_state` to persist:
   - Uploaded file data
   - Cleaned filename
   - User preferences (toggles, custom inputs)
   - Filename history

2. **File Download**: Use `st.download_button` which handles the download trigger and file data encoding

3. **Reactive UI**: Streamlit's reactive model naturally handles preview updates when inputs change

4. **File Upload**: Use `st.file_uploader` with appropriate parameters:
   - `type=['pdf', 'doc', 'docx']` for format validation
   - `accept_multiple_files=False` for single file constraint

### Name Extraction Algorithm

The name extraction algorithm should use the following heuristics:

1. Remove file extension
2. Remove noise terms
3. Remove special characters
4. Split on spaces/underscores
5. Look for patterns:
   - Two consecutive capitalized words (likely first and last name)
   - Words before "resume" or "cv"
   - First two words if they look like names
6. Apply validation:
   - Names should be 2-20 characters
   - Names should contain mostly letters
   - At least first and last name should be found

If extraction fails any validation, fall back to "Clean_Resume".

### Responsive Design Breakpoints

- **Desktop**: > 768px - Full width layout with side-by-side comparison
- **Mobile**: ≤ 768px - Stacked layout with vertical comparison

### Browser Compatibility

Target modern browsers with ES6+ support:
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Security Considerations

While the application processes files client-side, security considerations include:

1. **File Size Limits**: Enforce 5MB limit to prevent memory issues
2. **File Type Validation**: Validate both extension and MIME type
3. **Input Sanitization**: Sanitize user-edited filenames to prevent injection
4. **No Server Storage**: Eliminate server-side attack surface by processing in-browser
5. **Session Isolation**: Ensure session state doesn't leak between users

## Performance Considerations

1. **File Processing**: Should complete in < 100ms for typical filenames
2. **UI Responsiveness**: Preview updates should be instantaneous (< 50ms)
3. **Memory Management**: Clear large file data from session state after download
4. **History Limits**: Cap filename history at 50 entries to prevent memory bloat

## Future Enhancements

Potential future improvements not in current scope:

1. Batch processing for multiple files
2. Custom cleaning rules (user-defined noise terms)
3. Export/import of cleaning preferences
4. Support for additional file formats
5. Advanced name extraction using NLP
6. Filename templates beyond the standard format
7. Dark mode theme
