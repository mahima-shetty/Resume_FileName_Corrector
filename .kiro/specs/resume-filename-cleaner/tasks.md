# Implementation Plan

- [x] 1. Set up project structure and dependencies





  - Create project directory structure (src/, tests/, config/)
  - Set up requirements.txt with Streamlit, pytest, and Hypothesis
  - Create main app.py entry point
  - Initialize pytest configuration
  - _Requirements: All_

- [x] 2. Implement core filename cleaning engine





  - _Requirements: 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7_

- [x] 2.1 Create FilenameCleaner class with basic structure


  - Implement class with methods for removing special characters, noise terms, and formatting
  - Define constants for special characters and noise terms lists
  - _Requirements: 2.1, 2.2, 2.3_

- [ ]* 2.2 Write property test for filename cleaning transformation
  - **Feature: resume-filename-cleaner, Property 1: Filename cleaning transformation completeness**
  - **Validates: Requirements 2.1, 2.2, 2.3**

- [x] 2.3 Implement name extraction algorithm


  - Write extract_candidate_name method with heuristics for finding first and last names
  - Implement validation logic for extracted names
  - Handle fallback to "Clean_Resume" when extraction fails
  - _Requirements: 2.4, 2.6_

- [ ]* 2.4 Write property test for name extraction
  - **Feature: resume-filename-cleaner, Property 4: Name extraction attempt universality**
  - **Validates: Requirements 2.4**

- [x] 2.5 Implement clean filename formatting


  - Write format_clean_filename method that applies Title Case and underscore formatting
  - Ensure extension preservation logic
  - _Requirements: 2.5, 2.7_

- [ ]* 2.6 Write property test for clean filename format
  - **Feature: resume-filename-cleaner, Property 5: Clean filename format with extracted names**
  - **Validates: Requirements 2.5, 2.7**

- [ ]* 2.7 Write property test for extension preservation
  - **Feature: resume-filename-cleaner, Property 6: Extension preservation invariant**
  - **Validates: Requirements 2.7**

- [ ]* 2.8 Write unit tests for specific cleaning examples
  - Test "mahima resume final (3)_updated!!.pdf" → "Mahima_Resume.pdf"
  - Test "john_doe_cv_v2.docx" → "John_Doe_Resume.docx"
  - Test "resume.pdf" → "Clean_Resume.pdf"
  - Test edge cases (empty filename, only special characters)
  - _Requirements: 2.1, 2.2, 2.3, 2.5, 2.6_

- [x] 3. Implement file upload and validation component





  - _Requirements: 1.1, 1.2, 1.3, 1.4, 1.5_

- [x] 3.1 Create file upload interface with Streamlit


  - Implement st.file_uploader with drag-and-drop support
  - Configure accepted file types (PDF, DOC, DOCX)
  - Set single file upload constraint
  - _Requirements: 1.1, 1.5_

- [x] 3.2 Implement file validation logic

  - Write validate_file function to check format and size
  - Implement error message display for invalid uploads
  - Handle 5MB size limit validation
  - _Requirements: 1.2, 1.3, 1.4_

- [ ]* 3.3 Write property test for file format validation
  - **Feature: resume-filename-cleaner, Property 2: File format validation**
  - **Validates: Requirements 1.2, 1.4**

- [ ]* 3.4 Write property test for single file upload constraint
  - **Feature: resume-filename-cleaner, Property 3: Single file upload constraint**
  - **Validates: Requirements 1.5**

- [ ]* 3.5 Write unit tests for file upload edge cases
  - Test file size boundary (exactly 5MB, 5MB + 1 byte)
  - Test empty file upload
  - Test various invalid formats
  - _Requirements: 1.2, 1.3, 1.4_

- [x] 4. Implement preview and edit interface





  - _Requirements: 3.1, 3.2, 3.3, 3.4, 3.5_

- [x] 4.1 Create preview display component


  - Display original filename and cleaned filename side-by-side
  - Implement visual comparison with highlighting of changes
  - _Requirements: 3.1, 6.3_

- [ ]* 4.2 Write property test for preview display completeness
  - **Feature: resume-filename-cleaner, Property 7: Preview display completeness**
  - **Validates: Requirements 3.1**

- [ ]* 4.3 Write property test for change highlighting
  - **Feature: resume-filename-cleaner, Property 14: Change highlighting**
  - **Validates: Requirements 6.3**

- [x] 4.4 Implement editable filename field


  - Create st.text_input for user to edit cleaned filename
  - Store edited filename in session state
  - _Requirements: 3.2_

- [x] 4.5 Implement real-time preview updates


  - Connect text input changes to preview display
  - Update session state on each edit
  - _Requirements: 3.3_

- [ ]* 4.6 Write property test for preview update reactivity
  - **Feature: resume-filename-cleaner, Property 8: Preview update reactivity**
  - **Validates: Requirements 3.3**

- [x] 4.6 Create download button


  - Implement st.download_button with "Download Clean File" label
  - Wire button to trigger file download with cleaned filename
  - _Requirements: 3.4, 3.5_

- [ ]* 4.7 Write property test for download filename correctness
  - **Feature: resume-filename-cleaner, Property 9: Download filename correctness**
  - **Validates: Requirements 3.5**

- [ ] 5. Implement session state management
  - _Requirements: 4.3, 7.3_

- [ ] 5.1 Set up Streamlit session state structure
  - Initialize session state variables for file data, cleaned filename, and preferences
  - Implement session state reset functionality
  - _Requirements: 4.3_

- [ ] 5.2 Implement filename history tracking
  - Create FilenameHistory class to store cleaning operations
  - Add entries to history on each successful cleaning
  - Display history in collapsible section
  - Limit history to 50 entries
  - _Requirements: 7.3_

- [ ]* 5.3 Write property test for session data non-persistence
  - **Feature: resume-filename-cleaner, Property 10: Session data non-persistence**
  - **Validates: Requirements 4.3**

- [ ]* 5.4 Write property test for filename history accumulation
  - **Feature: resume-filename-cleaner, Property 17: Filename history accumulation**
  - **Validates: Requirements 7.3**

- [ ] 6. Implement optional configuration features
  - _Requirements: 7.1, 7.2_

- [ ] 6.1 Create CleaningConfig class
  - Implement configuration data structure
  - Store configuration in session state
  - _Requirements: 7.1, 7.2_

- [ ] 6.2 Implement capitalization toggle
  - Add st.checkbox for "Preserve original capitalization"
  - Modify cleaning logic to respect toggle setting
  - _Requirements: 7.1_

- [ ]* 6.3 Write property test for capitalization toggle behavior
  - **Feature: resume-filename-cleaner, Property 15: Capitalization toggle behavior**
  - **Validates: Requirements 7.1**

- [ ] 6.4 Implement custom name input override
  - Add st.text_input fields for custom first and last name
  - Modify cleaning logic to use custom names when provided
  - _Requirements: 7.2_

- [ ]* 6.5 Write property test for custom name override precedence
  - **Feature: resume-filename-cleaner, Property 16: Custom name override precedence**
  - **Validates: Requirements 7.2**

- [ ] 7. Implement error handling and user feedback
  - _Requirements: 6.1, 6.2_

- [ ] 7.1 Create error message display system
  - Implement st.error for displaying error messages
  - Define error message templates for each error type
  - _Requirements: 6.2_

- [ ]* 7.2 Write property test for error message display
  - **Feature: resume-filename-cleaner, Property 12: Error message display**
  - **Validates: Requirements 6.2**

- [ ] 7.3 Implement processing feedback indicators
  - Add st.spinner or progress indicator during filename processing
  - Display success message after successful cleaning
  - _Requirements: 6.1_

- [ ]* 7.4 Write property test for transformation feedback visibility
  - **Feature: resume-filename-cleaner, Property 13: Transformation feedback visibility**
  - **Validates: Requirements 6.1**

- [ ] 8. Implement responsive design
  - _Requirements: 5.1, 5.3_

- [ ] 8.1 Add custom CSS for responsive layout
  - Create CSS for desktop (>768px) and mobile (≤768px) layouts
  - Inject CSS using st.markdown with unsafe_allow_html
  - Implement side-by-side comparison for desktop, stacked for mobile
  - _Requirements: 5.1, 5.3_

- [ ]* 8.2 Write property test for responsive layout adaptation
  - **Feature: resume-filename-cleaner, Property 11: Responsive layout adaptation**
  - **Validates: Requirements 5.1**

- [ ] 9. Integrate all components into main application
  - _Requirements: All_

- [ ] 9.1 Wire up main application flow
  - Connect file upload → cleaning → preview → download flow
  - Integrate configuration options into cleaning process
  - Add filename history display
  - _Requirements: All_

- [ ] 9.2 Add application header and instructions
  - Create title and description
  - Add usage instructions
  - Include examples of transformations
  - _Requirements: 1.1_

- [ ] 9.3 Implement application styling
  - Apply Streamlit theme configuration
  - Add custom CSS for professional appearance
  - Ensure consistent spacing and alignment
  - _Requirements: 5.1_

- [ ] 10. Checkpoint - Ensure all tests pass
  - Ensure all tests pass, ask the user if questions arise.

- [x] 11. Create documentation




  - _Requirements: All_

- [x] 11.1 Write README.md






  - Document installation instructions
  - Explain how to run the application
  - Provide usage examples
  - List features and requirements
  - _Requirements: All_

- [x] 11.2 Add inline code documentation


  - Add docstrings to all classes and functions
  - Include type hints throughout codebase
  - Add comments explaining complex logic
  - _Requirements: All_

- [ ] 12. Final checkpoint - Ensure all tests pass
  - Ensure all tests pass, ask the user if questions arise.
