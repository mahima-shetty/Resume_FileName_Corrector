# 📄 Smart Resume Filename Cleaner

Transform unprofessional resume filenames into recruiter-friendly formats with a single click.

## Overview

The Smart Resume Filename Cleaner is a web application that automatically cleans and standardizes resume filenames. It removes special characters, noise terms, and applies professional formatting to help job seekers present their resumes with clean, professional filenames.

**Examples of transformations:**
- `mahima resume final (3)_updated!!.pdf` → `Mahima_Resume.pdf`
- `john_doe_cv_v2.docx` → `John_Doe_Resume.docx`
- `resume.pdf` → `Clean_Resume.pdf`

## Features

### Core Features
- **Automatic Filename Cleaning**: Removes special characters (!@#$%^&*), noise terms (final, updated, v1, etc.), and applies professional formatting
- **Smart Name Extraction**: Intelligently extracts candidate names from filenames using pattern matching heuristics
- **Real-time Preview**: See the cleaned filename before downloading with side-by-side comparison
- **Editable Output**: Customize the cleaned filename before downloading if needed
- **Change Highlighting**: Visual feedback showing what transformations were applied
- **Drag-and-Drop Upload**: Simple file upload interface with drag-and-drop support

### File Support
- **Supported Formats**: PDF, DOC, DOCX
- **File Size Limit**: Maximum 5MB per file
- **Single File Processing**: One file at a time for focused cleaning

### Privacy & Security
- **Browser-Only Processing**: All file processing happens in your browser
- **No Server Storage**: Files are never uploaded to a server or stored permanently
- **Session-Only Data**: File data is cleared when you close the browser

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone or download the repository**
   ```bash
   git clone <repository-url>
   cd resume-filename-cleaner
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   # On Windows
   python -m venv menv
   menv\Scripts\activate

   # On macOS/Linux
   python3 -m venv menv
   source menv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. **Start the Streamlit application**
   ```bash
   streamlit run app.py
   ```

2. **Access the application**
   - The application will automatically open in your default browser
   - If not, navigate to: `http://localhost:8501`

3. **Stop the application**
   - Press `Ctrl+C` in the terminal where the app is running

## Usage

### Basic Workflow

1. **Upload Your Resume**
   - Click the upload area or drag and drop your resume file
   - Supported formats: PDF, DOC, DOCX (max 5MB)

2. **Preview the Cleaned Filename**
   - View the original filename and cleaned filename side-by-side
   - See what changes were made (special characters removed, formatting applied, etc.)

3. **Edit if Needed (Optional)**
   - Use the text input field to customize the filename
   - The preview updates in real-time as you type

4. **Download Your File**
   - Click the "Download Clean File" button
   - Your file will download with the new professional filename

### Filename Cleaning Rules

The application applies the following transformations:

1. **Special Character Removal**: Removes `!@#$%^&*()[]{}|\/<>?:;"\',+=~\``
2. **Noise Term Removal**: Removes common clutter words like:
   - Version indicators: final, updated, latest, v1, v2, v3, etc.
   - Duplicates: copy, new, draft, temp, backup
   - Numbering: (1), (2), (3), etc.
3. **Name Extraction**: Attempts to identify first and last name from the filename
4. **Professional Formatting**: 
   - Applies Title Case to names
   - Uses underscores instead of spaces
   - Follows pattern: `FirstName_LastName_Resume.extension`
5. **Fallback**: If name extraction fails, uses `Clean_Resume.extension`

## Project Structure

```
resume-filename-cleaner/
├── app.py                          # Main Streamlit application
├── src/
│   ├── __init__.py
│   ├── filename_cleaner.py         # Core filename cleaning engine
│   └── file_validator.py           # File validation logic
├── tests/
│   ├── __init__.py
│   ├── test_filename_cleaner_basic.py
│   └── test_file_validator.py
├── .kiro/
│   └── specs/
│       └── resume-filename-cleaner/
│           ├── requirements.md     # Feature requirements
│           ├── design.md           # Design document
│           └── tasks.md            # Implementation tasks
├── requirements.txt                # Python dependencies
├── pytest.ini                      # Pytest configuration
└── README.md                       # This file
```

## Development

### Running Tests

The project includes both unit tests and property-based tests using pytest and Hypothesis.

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_filename_cleaner_basic.py

# Run with coverage
pytest --cov=src
```

### Dependencies

- **streamlit** (>=1.28.0): Web application framework
- **pytest** (>=7.4.0): Testing framework
- **hypothesis** (>=6.88.0): Property-based testing library

## Requirements

### Functional Requirements

The application satisfies the following requirements:

1. **File Upload** (Req 1): Simple upload interface with format and size validation
2. **Automatic Cleaning** (Req 2): Removes special characters, noise terms, extracts names, and applies formatting
3. **Preview & Edit** (Req 3): Side-by-side comparison with editable output
4. **Privacy** (Req 4): Browser-only processing with no server storage
5. **Responsive Design** (Req 5): Works on desktop and mobile devices
6. **Visual Feedback** (Req 6): Clear transformation feedback and error messages
7. **Optional Configuration** (Req 7): Session-based history tracking

For detailed requirements, see `.kiro/specs/resume-filename-cleaner/requirements.md`

## Troubleshooting

### Common Issues

**Issue**: Application won't start
- **Solution**: Ensure all dependencies are installed: `pip install -r requirements.txt`
- **Solution**: Check Python version: `python --version` (requires 3.8+)

**Issue**: File upload fails
- **Solution**: Verify file format is PDF, DOC, or DOCX
- **Solution**: Check file size is under 5MB
- **Solution**: Try a different browser (Chrome, Firefox, Safari, Edge recommended)

**Issue**: Name extraction doesn't work
- **Solution**: This is expected for filenames without clear name patterns
- **Solution**: Use the edit field to manually enter your name
- **Solution**: The fallback "Clean_Resume" format is still professional

**Issue**: Download button doesn't work
- **Solution**: Check browser download settings/permissions
- **Solution**: Try a different browser
- **Solution**: Ensure pop-ups are not blocked

## Browser Compatibility

Tested and supported on:
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Contributing

This project follows a spec-driven development methodology. To contribute:

1. Review the requirements in `.kiro/specs/resume-filename-cleaner/requirements.md`
2. Check the design document in `.kiro/specs/resume-filename-cleaner/design.md`
3. Follow the implementation tasks in `.kiro/specs/resume-filename-cleaner/tasks.md`
4. Write tests for new features (both unit tests and property-based tests)
5. Ensure all tests pass before submitting changes

## License

[Add your license information here]

## Support

For issues, questions, or suggestions, please [add contact information or issue tracker link].

---

**Built with ❤️ using Streamlit and Python**
