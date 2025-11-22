"""
Smart Resume Filename Cleaner
A Streamlit web application for cleaning resume filenames.

This application provides a user-friendly interface for transforming unprofessional
resume filenames into clean, recruiter-friendly formats. All processing happens
in the browser with no server-side storage.

Main Features:
    - Drag-and-drop file upload with validation
    - Automatic filename cleaning and name extraction
    - Real-time preview with change highlighting
    - Editable output before download
    - Support for PDF, DOC, and DOCX formats

Example:
    Run the application with:
        $ streamlit run app.py
"""

import streamlit as st
from typing import Optional
from src.file_validator import FileValidator
from src.filename_cleaner import FilenameCleaner


def handle_file_upload() -> Optional[st.runtime.uploaded_file_manager.UploadedFile]:
    """
    Handles file upload and validation.
    
    Creates a Streamlit file uploader widget with drag-and-drop support and
    validates the uploaded file for format (PDF, DOC, DOCX) and size (max 5MB).
    Stores valid files in session state for processing.
    
    Returns:
        Optional[UploadedFile]: The uploaded file object if validation succeeds,
                                None if no file is uploaded or validation fails.
    
    Side Effects:
        - Displays error messages via st.error() for invalid files
        - Updates st.session_state with 'uploaded_file' and 'original_filename'
    """
    # Create file uploader with drag-and-drop support
    uploaded_file = st.file_uploader(
        "Upload your resume file",
        type=['pdf', 'doc', 'docx'],
        accept_multiple_files=False,
        help="Drag and drop your resume file here, or click to browse. Supported formats: PDF, DOC, DOCX (max 5MB)"
    )
    
    if uploaded_file is not None:
        # Validate the uploaded file
        is_valid, error_message = FileValidator.validate_file(
            uploaded_file.name,
            uploaded_file.size
        )
        
        if not is_valid:
            st.error(error_message)
            return None
        
        # Store file in session state
        st.session_state['uploaded_file'] = uploaded_file
        st.session_state['original_filename'] = uploaded_file.name
        
        return uploaded_file
    
    return None


def display_preview(original: str, cleaned: str) -> None:
    """
    Displays filename preview with side-by-side comparison and change highlighting.
    
    Creates a visual comparison between the original and cleaned filenames,
    highlights the specific transformations applied, and provides an editable
    text field for user customization. Updates are reflected in real-time.
    
    Args:
        original (str): The original filename before cleaning
        cleaned (str): The cleaned filename after transformation
    
    Side Effects:
        - Displays preview UI elements via Streamlit
        - Updates st.session_state['edited_filename'] with user edits
        - Initializes session state if not present
    
    UI Components:
        - Side-by-side filename comparison
        - List of applied transformations
        - Editable text input field
        - Real-time preview of edited filename
    """
    st.subheader("👀 Preview")
    
    # Create two columns for side-by-side comparison
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Original Filename:**")
        st.code(original, language=None)
    
    with col2:
        st.write("**Cleaned Filename:**")
        st.code(cleaned, language=None)
    
    # Highlight changes made
    if original != cleaned:
        st.info("🔄 **Changes made:**")
        changes = []
        
        # Check for special character removal
        # Detects if any special characters were present in the original filename
        if any(char in original for char in '!@#$%^&*()[]{}|\\/<>?:;"\',+=~`'):
            changes.append("✓ Removed special characters")
        
        # Check for noise term removal
        # Common clutter words that add no professional value
        noise_terms = ['final', 'updated', 'latest', 'new', 'copy', 'draft', 
                       'v1', 'v2', 'v3', 'version', 'edit', 'revision', 'temp']
        if any(term in original.lower() for term in noise_terms):
            changes.append("✓ Removed noise terms (final, updated, etc.)")
        
        # Check for formatting changes
        # Underscores replace spaces for professional formatting
        if '_' in cleaned and ' ' in original:
            changes.append("✓ Applied underscore formatting")
        
        # Check for title case
        # Names are capitalized for professional appearance
        if cleaned != original and any(c.isupper() for c in cleaned):
            changes.append("✓ Applied Title Case formatting")
        
        # Display changes
        for change in changes:
            st.write(change)
    else:
        st.info("No changes needed - filename is already clean!")
    
    # Editable filename field
    st.write("---")
    st.write("**✏️ Edit Filename (Optional):**")
    
    # Initialize edited filename in session state if not present
    if 'edited_filename' not in st.session_state:
        st.session_state['edited_filename'] = cleaned
    
    # Create text input for editing
    edited_filename = st.text_input(
        "Customize the filename if needed:",
        value=st.session_state['edited_filename'],
        key='filename_editor',
        help="You can edit the filename before downloading. The file extension will be preserved."
    )
    
    # Update session state with edited filename (real-time update)
    st.session_state['edited_filename'] = edited_filename
    
    # Show real-time preview of edited filename if it differs from cleaned
    if edited_filename != cleaned:
        st.write("**Current filename for download:**")
        st.code(edited_filename, language=None)


def main() -> None:
    """
    Main application entry point.
    
    Orchestrates the entire application flow:
    1. Configures the Streamlit page settings
    2. Displays the application header and instructions
    3. Handles file upload and validation
    4. Processes filename cleaning
    5. Shows preview with editing capabilities
    6. Provides download functionality
    
    The application uses Streamlit's reactive model, where the entire script
    reruns on each user interaction. Session state is used to persist data
    across reruns.
    """
    st.set_page_config(
        page_title="Smart Resume Filename Cleaner",
        page_icon="📄",
        layout="centered"
    )
    
    st.title("📄 Smart Resume Filename Cleaner")
    st.write("Transform unprofessional resume filenames into recruiter-friendly formats.")
    
    # Add usage instructions
    with st.expander("ℹ️ How to use", expanded=False):
        st.markdown("""
        1. **Upload** your resume file (PDF, DOC, or DOCX)
        2. **Preview** the cleaned filename
        3. **Edit** the filename if needed (optional)
        4. **Download** your file with the new professional name
        
        **Examples of transformations:**
        - `mahima resume final (3)_updated!!.pdf` → `Mahima_Resume.pdf`
        - `john_doe_cv_v2.docx` → `John_Doe_Resume.docx`
        - `resume.pdf` → `Clean_Resume.pdf`
        """)
    
    # File upload section
    st.subheader("📤 Upload Resume")
    uploaded_file = handle_file_upload()
    
    if uploaded_file:
        st.success(f"✅ File uploaded successfully: {uploaded_file.name}")
        
        # Initialize filename cleaner
        cleaner = FilenameCleaner()
        
        # Clean the filename using the cleaning engine
        # This applies all transformations: special char removal, noise term removal,
        # name extraction, and professional formatting
        cleaned_filename = cleaner.clean_filename(uploaded_file.name)
        
        # Store cleaned filename in session state for persistence across reruns
        st.session_state['cleaned_filename'] = cleaned_filename
        
        # Display preview with change highlighting
        display_preview(uploaded_file.name, cleaned_filename)
        
        # Download section
        st.write("---")
        st.subheader("📥 Download")
        
        # Get the final filename (user-edited version takes precedence over cleaned)
        final_filename = st.session_state.get('edited_filename', cleaned_filename)
        
        # Create download button that triggers browser download with new filename
        # The file content remains unchanged; only the filename is modified
        st.download_button(
            label="Download Clean File",
            data=uploaded_file.getvalue(),
            file_name=final_filename,
            mime=uploaded_file.type,
            help=f"Download your file as: {final_filename}"
        )


if __name__ == "__main__":
    main()
