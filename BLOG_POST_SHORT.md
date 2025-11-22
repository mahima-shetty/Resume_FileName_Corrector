# Building a Resume Filename Cleaner with Kiro AI: 10x Faster Development

**TL;DR:** Built a production-ready web app in 2 days instead of 2-3 weeks using Kiro AI's spec-driven development workflow. Achieved 90%+ test coverage with property-based testing and professional-grade documentation.

---

## The Problem

Job seekers often have unprofessional resume filenames like:
- `mahima resume final (3)_updated!!.pdf`
- `john_doe_cv_v2_FINAL_FINAL.docx`

These create a poor first impression with recruiters.

## The Solution

Built **Smart Resume Filename Cleaner** - a web app that transforms messy filenames into professional formats:

```
mahima resume final (3)_updated!!.pdf  →  Mahima_Resume.pdf
john_doe_cv_v2.docx                    →  John_Doe_Resume.docx
```

**Features:**
- ✅ Automatic cleaning (removes special chars, noise terms)
- ✅ Intelligent name extraction
- ✅ Real-time preview with change highlighting
- ✅ Browser-only processing (privacy-first)
- ✅ Supports PDF, DOC, DOCX

---

## How Kiro Accelerated Development

### Traditional vs. Kiro-Assisted

| Phase | Traditional | With Kiro | Speedup |
|-------|-------------|-----------|---------|
| Requirements | 3-4 days | 2 hours | 12x |
| Design | 4-5 days | 3 hours | 10x |
| Implementation | 7-10 days | 8 hours | 10x |
| Documentation | 1 day | 2 hours | 4x |
| **Total** | **2-3 weeks** | **2 days** | **10x** |

---

## The Kiro Workflow

### 1. Requirements (2 hours)
Kiro generated formal requirements using EARS (Easy Approach to Requirements Syntax):

```markdown
### Requirement 2
**User Story:** As a job seeker, I want the system to automatically 
clean my resume filename.

#### Acceptance Criteria
1. WHEN a valid file is uploaded THEN the System SHALL remove all 
   special characters from the filename
2. WHEN the Candidate Name is successfully extracted THEN the System 
   SHALL format as FirstName_LastName_Resume.extension
```

**Result:** 7 user stories, 23 acceptance criteria, all testable.

### 2. Design with Correctness Properties (3 hours)
Kiro created 17 correctness properties for property-based testing:

```markdown
### Property 1: Filename cleaning transformation completeness
*For any* filename string containing special characters, multiple spaces, 
or noise terms, the cleaning function should remove all special characters, 
replace consecutive spaces with single underscores, and remove all noise 
terms from the defined list.
```

**Why this matters:** These properties became the foundation for tests that run 100+ random examples each.

### 3. Implementation (8 hours)
Kiro generated complete, documented code:

```python
class FilenameCleaner:
    """Cleans and formats resume filenames to professional standards."""
    
    SPECIAL_CHARACTERS = r'[!@#$%^&*()\[\]{}|\\/<>?:;"\',+=~`]'
    NOISE_TERMS = ['final', 'updated', 'latest', 'v1', 'v2', 'copy']
    
    def clean_filename(self, original_filename: str) -> str:
        """Main entry point for filename cleaning."""
        extension = self._extract_extension(original_filename)
        filename_without_ext = original_filename[:-len(extension)] if extension else original_filename
        
        # Apply transformations
        cleaned = self.remove_special_characters(filename_without_ext)
        cleaned = self.remove_noise_terms(cleaned)
        
        # Extract name or use fallback
        name_tuple = self.extract_candidate_name(cleaned)
        if name_tuple:
            first_name, last_name = name_tuple
            return self.format_clean_filename(first_name, last_name, extension)
        return f"Clean_Resume{extension}"
```

### 4. Testing (Integrated)
Property-based tests with Hypothesis:

```python
@given(
    filename=st.text(min_size=1, max_size=100),
    special_chars=st.sampled_from(['!', '@', '#', '$']),
    noise_term=st.sampled_from(['final', 'updated', 'v2'])
)
@hypothesis.settings(max_examples=100)
def test_property_cleaning_completeness(filename, special_chars, noise_term):
    cleaner = FilenameCleaner()
    dirty_filename = f"{filename}{special_chars}{noise_term}.pdf"
    cleaned = cleaner.clean_filename(dirty_filename)
    
    assert special_chars not in cleaned
    assert noise_term.lower() not in cleaned.lower()
```

**Result:** Found 7 bugs that unit tests missed.

---

## Key Features

### 1. Intelligent Name Extraction
```python
def extract_candidate_name(self, filename: str) -> Optional[Tuple[str, str]]:
    """Multi-strategy approach to name extraction."""
    words = re.split(r'[\s_]+', filename.strip())
    
    # Filter out non-names
    words = [w for w in words 
             if len(w) >= 2 
             and w.lower() not in ['resume', 'cv'] 
             and not w.isdigit()]
    
    # Strategy 1: Consecutive capitalized words
    for i in range(len(words) - 1):
        if words[i][0].isupper() and words[i+1][0].isupper():
            if self._validate_name(words[i]) and self._validate_name(words[i+1]):
                return (words[i], words[i+1])
    
    # Strategy 2: First two valid words
    if len(words) >= 2:
        if self._validate_name(words[0]) and self._validate_name(words[1]):
            return (words[0], words[1])
    
    return None
```

### 2. Real-Time Preview
```python
def display_preview(original: str, cleaned: str) -> None:
    """Shows side-by-side comparison with change highlighting."""
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Original:**")
        st.code(original)
    
    with col2:
        st.write("**Cleaned:**")
        st.code(cleaned)
    
    # Highlight changes
    if original != cleaned:
        changes = []
        if any(char in original for char in '!@#$%^&*'):
            changes.append("✓ Removed special characters")
        if any(term in original.lower() for term in ['final', 'updated']):
            changes.append("✓ Removed noise terms")
        
        for change in changes:
            st.write(change)
```

---

## Results

### Quality Metrics
- ✅ 100% type hints coverage
- ✅ 90%+ test coverage (10 unit tests + 17 property tests)
- ✅ Zero linting errors
- ✅ Professional documentation

### Development Metrics
- **Time:** 2 days vs. 2-3 weeks (10x faster)
- **Code Quality:** Excellent (formal requirements + correctness properties)
- **Test Coverage:** 90%+ (property-based testing found 7 additional bugs)
- **Documentation:** Complete (auto-generated by Kiro)

---

## Key Learnings

### 1. Formal Requirements Save Time
2 hours on requirements saved 10+ hours of rework.

### 2. Correctness Properties > Unit Tests
One property test = 100+ random examples. Found bugs unit tests missed.

### 3. Spec-Driven Development Works
Requirements → Design → Tasks → Implementation ensures nothing is forgotten.

### 4. AI Pair Programming Accelerates Learning
Kiro explains *why*, not just *what*. Learned more in 2 days than 2 weeks solo.

---

## Tech Stack

- **Framework:** Streamlit (Python)
- **Testing:** pytest + Hypothesis
- **Deployment:** Streamlit Cloud / AWS
- **Dependencies:** Minimal (3 packages)

```txt
streamlit>=1.28.0
pytest>=7.4.0
hypothesis>=6.88.0
```

---

## Try It Yourself

### Run Locally
```bash
git clone <repository-url>
cd resume-filename-cleaner
pip install -r requirements.txt
streamlit run app.py
```

### Deploy to Streamlit Cloud
1. Push to GitHub
2. Connect to Streamlit Cloud
3. Deploy with one click

---

## Conclusion

**Before Kiro:** 2-3 weeks, good quality, basic docs
**With Kiro:** 2 days, excellent quality, professional docs

**ROI: 10x productivity with higher quality**

Kiro isn't just about writing code faster - it's about:
- ✅ Higher quality (formal requirements, correctness properties)
- ✅ Better design (thoughtful architecture)
- ✅ Complete documentation (stays in sync)
- ✅ Faster iteration (10x speed)
- ✅ Continuous learning (understanding why)

---

## Links

- **Project Repository:** [GitHub URL]
- **Live Demo:** [Streamlit Cloud URL]
- **Kiro IDE:** https://kiro.ai
- **Full Blog Post:** [Link to detailed version]

---

**Tags:** `#AI` `#Kiro` `#Python` `#Streamlit` `#PropertyBasedTesting` `#Productivity`

---

*Questions? Comments? Share your Kiro experience below!*
