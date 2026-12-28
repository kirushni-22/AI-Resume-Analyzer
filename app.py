import streamlit as st
import json
import io
import hashlib
import os

from modules.pdf_reader import extract_pdf_text
from modules.docx_reader import extract_docx_text
from modules.ai_analysis import analyze_resume
from modules.ats_score import calculate_ats_score
from modules.skill_analysis import categorize_skills
from modules.skill_chart import create_category_chart
from modules.pdf_report import generate_report


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="ResuMetric | AI Resume Analyzer",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# 2. PROFESSIONAL UI STYLING
# =========================================================


# ==========================================
# PROFESSIONAL UI THEME - READABLE COLORS
# ==========================================

st.markdown("""
<style>

/* Main application background */
.stApp {
    background-color: #F4F7FB;
    color: #172033;
}

/* Main content area */
.main .block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* All general text */
.stApp,
.stApp p,
.stApp span,
.stApp label,
.stApp li,
.stApp div {
    color: #172033;
}

/* Main headings */
h1, h2, h3, h4, h5, h6 {
    color: #14213D !important;
    font-weight: 700 !important;
}

/* Paragraphs and markdown */
.stMarkdown p,
.stMarkdown li {
    color: #334155 !important;
    line-height: 1.6;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #14213D !important;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #FFFFFF !important;
}

/* Sidebar buttons */
[data-testid="stSidebar"] button {
    background-color: #263B61 !important;
    color: #FFFFFF !important;
    border: 1px solid #40577E !important;
    border-radius: 8px !important;
}

[data-testid="stSidebar"] button:hover {
    background-color: #36527E !important;
    border-color: #93C5FD !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: #FFFFFF !important;
    border: 1px solid #DCE4EF !important;
    border-radius: 12px;
    padding: 16px;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.05);
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #64748B !important;
}

[data-testid="stMetricValue"],
[data-testid="stMetricValue"] div {
    color: #14213D !important;
    font-weight: 700 !important;
}

[data-testid="stMetricDelta"] {
    color: #15803D !important;
}

/* Input fields */
.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background-color: #FFFFFF !important;
    color: #172033 !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 8px !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #94A3B8 !important;
}

/* Select boxes */
.stSelectbox div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #172033 !important;
    border-color: #CBD5E1 !important;
}

/* Dropdown options */
[data-baseweb="popover"],
[data-baseweb="menu"],
[role="listbox"] {
    background-color: #FFFFFF !important;
}

[role="option"] {
    background-color: #FFFFFF !important;
    color: #172033 !important;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background-color: #FFFFFF !important;
    border: 1px dashed #94A3B8 !important;
    border-radius: 12px !important;
    padding: 12px;
}

[data-testid="stFileUploader"] * {
    color: #334155 !important;
}

/* Main buttons */
.stButton button,
.stDownloadButton button {
    background-color: #2563EB !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    padding: 10px 18px !important;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background-color: #1D4ED8 !important;
    color: #FFFFFF !important;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background-color: #E8EEF7 !important;
    border-radius: 8px;
}

.stTabs [data-baseweb="tab"] {
    color: #334155 !important;
}

.stTabs [aria-selected="true"] {
    color: #1D4ED8 !important;
    font-weight: 700 !important;
}

/* Expanders */
[data-testid="stExpander"] {
    background-color: #FFFFFF !important;
    border: 1px solid #DCE4EF !important;
    border-radius: 10px !important;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p {
    color: #172033 !important;
}

/* Dataframes and tables */
[data-testid="stDataFrame"],
[data-testid="stTable"] {
    background-color: #FFFFFF !important;
    color: #172033 !important;
}

/* Info, success, warning and error messages */
[data-testid="stAlert"] {
    border-radius: 10px !important;
}

/* Links */
.stApp a {
    color: #1D4ED8 !important;
    font-weight: 600;
}

/* Horizontal divider */
hr {
    border-color: #DCE4EF !important;
}

/* Responsive layout */
@media screen and (max-width: 768px) {
    .main .block-container {
        padding: 1rem;
    }

    h1 {
        font-size: 1.7rem !important;
    }

    h2 {
        font-size: 1.4rem !important;
    }

    [data-testid="stMetric"] {
        padding: 10px;
    }
}


/* FIX: Extracted Resume Content visibility */

[data-testid="stTextArea"] textarea {
    background-color: #FFFFFF !important;
    color: #172033 !important;
    -webkit-text-fill-color: #172033 !important;
    caret-color: #172033 !important;
    opacity: 1 !important;
    font-size: 15px !important;
    line-height: 1.6 !important;
    border: 1px solid #64748B !important;
    border-radius: 10px !important;
}

[data-testid="stTextArea"] textarea::placeholder {
    color: #64748B !important;
    -webkit-text-fill-color: #64748B !important;
    opacity: 1 !important;
}

[data-testid="stTextArea"] label,
[data-testid="stTextArea"] label p {
    color: #172033 !important;
    font-weight: 600 !important;
}

/* Ensure extracted text is readable */
[data-testid="stTextArea"] {
    color: #172033 !important;
}


/* ===================================
   FIX: TOP BLACK HEADER
=================================== */

/* Main Streamlit header */
header[data-testid="stHeader"],
.stAppHeader {
    background-color: #F4F7FB !important;
    color: #172033 !important;
    box-shadow: none !important;
}

/* Toolbar background */
[data-testid="stToolbar"] {
    background-color: transparent !important;
}

/* Header buttons and icons */
header[data-testid="stHeader"] button,
header[data-testid="stHeader"] svg {
    color: #172033 !important;
    fill: #172033 !important;
}

/* Deploy button */
[data-testid="stAppDeployButton"] {
    color: #172033 !important;
}

/* Top decoration */
[data-testid="stDecoration"] {
    background-color: #2563EB !important;
}


</style>
""", unsafe_allow_html=True)



# =========================================================
# 3. SESSION STATE INITIALIZATION
# =========================================================

DEFAULT_STATE = {
    "page": "Dashboard",
    "target_role": "",
    "resume_bytes": None,
    "resume_name": None,
    "resume_text": None,
    "resume_signature": None,
    "analysis_data": None,
    "ats_score": None,
    "ats_breakdown": None,
    "skill_categories": None,
    "report_bytes": None,
    "analysis_history": []
}

for key, value in DEFAULT_STATE.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =========================================================
# 4. HELPER FUNCTIONS
# =========================================================

def safe_list(value):
    """Convert AI output into a consistent list."""

    if isinstance(value, list):
        return value

    if isinstance(value, str):
        return [value] if value.strip() else []

    return []


def normalize_project(project):
    """Handle both dictionary and string project formats."""

    if isinstance(project, dict):

        return {
            "name": str(project.get("name", "Project")),

            "technologies": safe_list(
                project.get("technologies", [])
            ),

            "description": str(
                project.get("description", "")
            )
        }

    elif isinstance(project, str):

        return {
            "name": "Project",
            "technologies": [],
            "description": project
        }

    return None


def parse_ai_response(analysis):

    if isinstance(analysis, dict):
        return analysis

    if not isinstance(analysis, str):
        raise ValueError(
            "AI returned an unsupported response format."
        )

    cleaned = analysis.strip()

    if cleaned.startswith("```"):

        cleaned = cleaned.replace(
            "```json", "", 1
        )

        cleaned = cleaned.replace(
            "```", ""
        ).strip()

    data = json.loads(cleaned)

    if not isinstance(data, dict):
        raise ValueError(
            "AI response must contain a JSON object."
        )

    return data


def save_resume():

    uploaded = st.session_state.get("resume_upload")

    if uploaded is None:
        return

    file_bytes = uploaded.getvalue()

    signature = hashlib.sha256(
        file_bytes
    ).hexdigest()

    if signature != st.session_state.resume_signature:

        st.session_state.resume_bytes = file_bytes
        st.session_state.resume_name = uploaded.name
        st.session_state.resume_signature = signature

        st.session_state.resume_text = None

        # A new resume requires a new analysis.
        st.session_state.analysis_data = None
        st.session_state.ats_score = None
        st.session_state.ats_breakdown = None
        st.session_state.skill_categories = None
        st.session_state.report_bytes = None


def save_target_role():

    st.session_state.target_role = (
        st.session_state.get("role_input", "").strip()
    )


def extract_resume():

    if not st.session_state.resume_bytes:
        return False

    if st.session_state.resume_text:
        return True

    try:

        resume_file = io.BytesIO(
            st.session_state.resume_bytes
        )

        resume_file.name = st.session_state.resume_name

        if st.session_state.resume_name.lower().endswith(".pdf"):

            resume_text = extract_pdf_text(resume_file)

        else:

            resume_text = extract_docx_text(resume_file)

        if not resume_text or not resume_text.strip():

            st.error(
                "Could not extract text from the resume."
            )

            return False

        st.session_state.resume_text = resume_text

        return True

    except Exception as e:

        st.error(f"Resume extraction failed: {e}")

        return False


# =========================================================
# 5. ANALYSIS FUNCTION
# =========================================================

def run_resume_analysis():

    if not st.session_state.resume_bytes:

        st.error("Please upload your resume first.")
        return

    if not st.session_state.target_role.strip():

        st.error("Please enter your target job role.")
        return

    if not extract_resume():
        return

    resume_text = st.session_state.resume_text
    target_role = st.session_state.target_role

    try:

        with st.spinner(
            "🤖 AI is analyzing your resume. Please wait..."
        ):

            analysis = analyze_resume(
                resume_text,
                target_role
            )

            if not analysis:

                st.error("AI returned an empty response.")
                return

            if isinstance(analysis, str):

                if analysis.startswith(
                    "AI service unavailable"
                ):

                    st.warning(analysis)
                    return

                if analysis.startswith("ERROR"):

                    st.error(analysis)
                    return

            data = parse_ai_response(analysis)

            data["target_role"] = target_role

            # ATS calculation
            ats_result = calculate_ats_score(data)

            ats_score = ats_result["total_score"]

            ats_breakdown = ats_result["breakdown"]

            # Skill categorization
            skills = safe_list(
                data.get("skills", [])
            )

            skill_categories = categorize_skills(
                skills
            )

            # Generate PDF report
            report_bytes = None

            try:

                report_file = generate_report(
                    data,
                    ats_score,
                    ats_breakdown
                )

                with open(report_file, "rb") as file:
                    report_bytes = file.read()

            except Exception as report_error:

                st.warning(
                    f"Analysis completed, but PDF generation failed: "
                    f"{report_error}"
                )

            # Save results in session state
            st.session_state.analysis_data = data

            st.session_state.ats_score = ats_score

            st.session_state.ats_breakdown = ats_breakdown

            st.session_state.skill_categories = skill_categories

            st.session_state.report_bytes = report_bytes

            st.session_state.analysis_history.append({
                "name": data.get("name", "Unknown"),
                "target_role": target_role,
                "ats_score": ats_score
            })

            st.success(
                "Resume analysis completed successfully!"
            )

    except json.JSONDecodeError:

        st.error("Gemini returned invalid JSON.")

    except Exception as e:

        st.error(f"AI analysis failed: {e}")


# =========================================================
# 6. RESULT DISPLAY FUNCTIONS
# =========================================================

def render_candidate_profile(data):

    st.subheader("👤 Candidate Profile")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown("**Candidate Name**")

        st.info(
            str(data.get("name", "Not available"))
        )

    with col2:

        st.markdown("**Email Address**")

        st.info(
            str(data.get("email", "Not available"))
        )

    with col3:

        st.markdown("**Phone Number**")

        st.info(
            str(data.get("phone", "Not available"))
        )


def render_ats_results(data):

    st.subheader("📊 ATS Performance")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "ATS Score",
            f"{st.session_state.ats_score}/100"
        )

    with col2:

        st.metric(
            "Role Match",
            data.get("match_percentage", "N/A")
        )

    st.subheader("ATS Score Breakdown")

    breakdown = st.session_state.ats_breakdown

    for category, value in breakdown.items():

        try:

            numeric_value = float(value)

            st.write(f"**{category}**")

            st.progress(
                max(
                    0.0,
                    min(numeric_value / 25, 1.0)
                )
            )

            st.caption(f"{numeric_value:g} points")

        except (ValueError, TypeError):

            st.write(f"**{category}:** {value}")


def render_skills(data):

    st.subheader("🛠 Technical Skills")

    skills = safe_list(
        data.get("skills", [])
    )

    if skills:

        st.write(" | ".join(map(str, skills)))

    else:

        st.info("No technical skills identified.")

    st.divider()

    st.subheader("📊 Skills Dashboard")

    categories = st.session_state.skill_categories or {}

    for category, items in categories.items():

        items = safe_list(items)

        if items:

            with st.container(border=True):

                st.markdown(
                    f"### {category} ({len(items)})"
                )

                st.write(
                    " | ".join(map(str, items))
                )

    st.subheader("📈 Skill Distribution")

    if skills:

        chart = create_category_chart(categories)

        st.pyplot(
            chart,
            use_container_width=True
        )

    else:

        st.info("No skills available to visualize.")


def render_education(data):

    st.subheader("📚 Education")

    education = data.get(
        "education",
        "Not available"
    )

    if isinstance(education, list):

        education = "\n".join(
            map(str, education)
        )

    st.write(education)


def render_projects(data):

    st.subheader("🚀 Projects")

    projects = safe_list(
        data.get("projects", [])
    )

    if not projects:

        st.info("No projects identified.")
        return

    for raw_project in projects:

        project = normalize_project(raw_project)

        if not project:
            continue

        with st.container(border=True):

            st.markdown(
                f"### {project['name']}"
            )

            technologies = project["technologies"]

            if technologies:

                st.write(
                    "**Technologies:**",
                    ", ".join(map(str, technologies))
                )

            if project["description"]:

                st.write(
                    project["description"]
                )


def render_skill_gaps(data):

    st.subheader("⚠️ Missing Skills")

    missing = safe_list(
        data.get("missing_skills", [])
    )

    if missing:

        for skill in missing:

            st.warning(str(skill))

    else:

        st.success(
            "No major skill gaps identified."
        )

    st.subheader("📉 Skill Gap Analysis")

    if missing:

        st.write(
            f"Identified {len(missing)} skills to improve "
            f"for the {st.session_state.target_role} role."
        )

        for skill in missing:

            st.error(str(skill))

    else:

        st.success(
            "Your resume covers the identified skills."
        )


def render_recommended_roles(data):

    st.subheader("💼 Recommended Roles")

    roles = safe_list(
        data.get("recommended_roles", [])
    )

    if roles:

        for role in roles:

            st.success(str(role))

    else:

        st.info("No additional roles suggested.")


def render_suggestions(data):

    st.subheader("✨ Improvement Suggestions")

    suggestions = safe_list(
        data.get("improvement_suggestions", [])
    )

    if suggestions:

        for item in suggestions:

            st.markdown(f"- ✅ {item}")

    else:

        st.info("No suggestions available.")


def render_summary(data):

    st.subheader("📝 AI Summary")

    st.write(
        data.get(
            "summary",
            "Summary not available."
        )
    )


def render_report():

    st.subheader("📄 Download Resume Report")

    report_bytes = st.session_state.report_bytes

    if report_bytes:

        st.download_button(
            label="⬇ Download Resume Analysis Report",
            data=report_bytes,
            file_name="Resume_Analysis_Report.pdf",
            mime="application/pdf",
            use_container_width=True
        )

    else:

        st.warning(
            "PDF report is not available. "
            "Please check the report generation module."
        )


def render_complete_results():

    data = st.session_state.analysis_data

    if not data:
        return

    render_candidate_profile(data)

    st.divider()

    st.subheader("🎯 Target Job Role")

    st.success(
        st.session_state.target_role
    )

    render_ats_results(data)

    st.divider()

    render_skills(data)

    st.divider()

    render_education(data)

    st.divider()

    render_projects(data)

    st.divider()

    render_skill_gaps(data)

    st.divider()

    render_recommended_roles(data)

    st.divider()

    render_suggestions(data)

    st.divider()

    render_summary(data)

    st.divider()

    render_report()


# =========================================================
# 7. SIDEBAR NAVIGATION
# =========================================================

with st.sidebar:

    st.markdown("# 🧠 ResuMetric")

    st.caption(
        "AI Resume Intelligence Platform"
    )

    st.divider()

    st.markdown("### WORKSPACE")

    navigation = [
        ("🏠", "Dashboard"),
        ("📄", "Analyze Resume"),
        ("🎯", "Job Matcher"),
        ("📊", "Skills Analysis"),
        ("📑", "Reports"),
        ("🕘", "History")
    ]

    for icon, page_name in navigation:

        is_active = (
            st.session_state.page == page_name
        )

        if st.button(
            f"{icon}  {page_name}",
            key=f"nav_{page_name}",
            use_container_width=True,
            type=(
                "primary"
                if is_active
                else "secondary"
            )
        ):

            st.session_state.page = page_name
            st.rerun()

    st.divider()

    st.markdown("### PREFERENCES")

    if st.button(
        "⚙️ Settings",
        key="settings_button",
        use_container_width=True,
        type=(
            "primary"
            if st.session_state.page == "Settings"
            else "secondary"
        )
    ):

        st.session_state.page = "Settings"
        st.rerun()

    st.divider()

    st.markdown(
        """
        <div style="
            padding:12px;
            background:#1F2937;
            border-radius:10px;
            text-align:center;
        ">
            <p style="color:#FFFFFF;font-weight:600;margin:0;">
                ResuMetric
            </p>
            <p style="color:#9CA3AF;font-size:12px;margin:5px 0 0;">
                AI Resume Analyzer
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# 8. DASHBOARD PAGE
# =========================================================

if st.session_state.page == "Dashboard":

    st.title("Welcome to ResuMetric 👋")

    st.write(
        "Your intelligent AI-powered resume analysis workspace."
    )

    st.caption(
        "Analyze your resume, measure ATS compatibility "
        "and discover opportunities to improve your career profile."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Analysis Engine",
            "AI Powered"
        )

    with col2:

        st.metric(
            "Supported Formats",
            "PDF / DOCX"
        )

    with col3:

        st.metric(
            "Analysis Modules",
            "8+"
        )

    st.divider()

    st.subheader("🚀 Get Started")

    col1, col2 = st.columns(
        [1.5, 1],
        gap="large"
    )

    with col1:

        with st.container(border=True):

            st.markdown("### 📄 Analyze Your Resume")

            st.write(
                "Upload your resume and receive AI-powered "
                "feedback about your skills, experience and "
                "ATS compatibility."
            )

            if st.button(
                "Start Resume Analysis →",
                type="primary",
                use_container_width=True
            ):

                st.session_state.page = "Analyze Resume"
                st.rerun()

    with col2:

        with st.container(border=True):

            st.markdown("### 📊 Your Last Analysis")

            if st.session_state.analysis_data:

                st.metric(
                    "Last ATS Score",
                    f"{st.session_state.ats_score}/100"
                )

                st.write(
                    f"Target role: {st.session_state.target_role}"
                )

            else:

                st.info(
                    "You haven't analyzed a resume yet."
                )

    st.divider()

    st.subheader("✨ Platform Features")

    feature1, feature2, feature3 = st.columns(3)

    with feature1:

        with st.container(border=True):

            st.markdown("### 🎯 ATS Scoring")

            st.write(
                "Evaluate resume compatibility using "
                "ATS scoring."
            )

    with feature2:

        with st.container(border=True):

            st.markdown("### 🛠 Skill Analysis")

            st.write(
                "Identify technical skills and "
                "potential skill gaps."
            )

    with feature3:

        with st.container(border=True):

            st.markdown("### 🤖 AI Insights")

            st.write(
                "Get personalized suggestions "
                "for improving your resume."
            )


# =========================================================
# 9. RESUME ANALYZER PAGE
# =========================================================

elif st.session_state.page == "Analyze Resume":

    st.title("📄 Resume Analyzer")

    st.write(
        "Upload your resume and receive detailed "
        "AI-powered career insights."
    )

    st.divider()

    st.subheader("Step 1: Target Job Role")

    st.text_input(
        "Enter your target job role",
        placeholder=(
            "Example: Python Developer, "
            "AI Engineer, Data Analyst"
        ),
        value=st.session_state.target_role,
        key="role_input",
        on_change=save_target_role
    )

    st.subheader("Step 2: Upload Your Resume")

    st.file_uploader(
        "Choose your resume",
        type=["pdf", "docx"],
        key="resume_upload",
        on_change=save_resume,
        help="Upload a PDF or DOCX file."
    )

    if st.session_state.resume_name:

        st.success(
            f"Uploaded: {st.session_state.resume_name}"
        )

    st.divider()

    if st.session_state.resume_bytes:

        if extract_resume():

            with st.expander(
                "📖 Preview Extracted Resume Text",
                expanded=False
            ):

                st.text_area(
                    "Extracted Resume Content",
                    value=st.session_state.get("resume_text", ""),
                    height=250,
                    disabled=True
                )

    can_analyze = (
        st.session_state.resume_bytes is not None
        and bool(st.session_state.target_role.strip())
    )

    if st.button(
        "🤖 Analyze My Resume",
        type="primary",
        use_container_width=True,
        disabled=not can_analyze
    ):

        run_resume_analysis()

    if not st.session_state.resume_bytes:

        st.info(
            "Please upload your resume to continue."
        )

    elif not st.session_state.target_role.strip():

        st.info(
            "Please enter your target job role."
        )

    if st.session_state.analysis_data:

        st.divider()

        st.title("📊 Analysis Results")

        render_complete_results()


# =========================================================
# 10. JOB MATCHER PAGE
# =========================================================

elif st.session_state.page == "Job Matcher":

    st.title("🎯 Job Matcher")

    st.write(
        "Review your current resume against your target job role."
    )

    if st.session_state.analysis_data:

        data = st.session_state.analysis_data

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Target Role",
                st.session_state.target_role
            )

        with col2:

            st.metric(
                "Role Match",
                data.get("match_percentage", "N/A")
            )

        st.info(
            "Your current role-match result is based on "
            "the analyzed resume. A separate job-description "
            "comparison feature has not yet been implemented."
        )

    else:

        st.info(
            "Analyze a resume first to view job matching information."
        )

        if st.button(
            "Go to Resume Analyzer",
            type="primary"
        ):

            st.session_state.page = "Analyze Resume"
            st.rerun()


# =========================================================
# 11. SKILLS ANALYSIS PAGE
# =========================================================

elif st.session_state.page == "Skills Analysis":

    st.title("📊 Skills Analysis")

    st.write(
        "Explore your technical skills and identify areas "
        "for improvement."
    )

    if st.session_state.analysis_data:

        data = st.session_state.analysis_data

        render_skills(data)

        st.divider()

        render_skill_gaps(data)

    else:

        st.info(
            "Analyze your resume first to view your skills dashboard."
        )

        if st.button(
            "Analyze Resume",
            type="primary"
        ):

            st.session_state.page = "Analyze Resume"
            st.rerun()


# =========================================================
# 12. REPORTS PAGE
# =========================================================

elif st.session_state.page == "Reports":

    st.title("📑 Resume Reports")

    st.write(
        "Access and download your generated resume reports."
    )

    if st.session_state.analysis_data:

        st.success(
            "Your resume analysis report is ready."
        )

        st.metric(
            "ATS Score",
            f"{st.session_state.ats_score}/100"
        )

        render_report()

    else:

        st.info(
            "No reports are available. Analyze your resume first."
        )

        if st.button(
            "Start Analysis",
            type="primary"
        ):

            st.session_state.page = "Analyze Resume"
            st.rerun()


# =========================================================
# 13. HISTORY PAGE
# =========================================================

elif st.session_state.page == "History":

    st.title("🕘 Analysis History")

    st.write(
        "Review resume analyses completed during this session."
    )

    history = st.session_state.analysis_history

    if history:

        for index, item in enumerate(
            reversed(history),
            start=1
        ):

            with st.container(border=True):

                st.markdown(
                    f"### Analysis {index}"
                )

                col1, col2, col3 = st.columns(3)

                with col1:

                    st.write("**Candidate**")

                    st.write(item["name"])

                with col2:

                    st.write("**Target Role**")

                    st.write(item["target_role"])

                with col3:

                    st.write("**ATS Score**")

                    st.write(
                        f"{item['ats_score']}/100"
                    )

    else:

        st.info(
            "No analysis history available in this session."
        )


# =========================================================
# 14. SETTINGS PAGE
# =========================================================

elif st.session_state.page == "Settings":

    st.title("⚙️ Settings")

    st.write(
        "Manage your application preferences."
    )

    st.subheader("Application Information")

    st.write("**Application:** ResuMetric")

    st.write("**Version:** 2.0")

    st.write("**Framework:** Streamlit")

    st.write("**AI Integration:** Gemini (through your existing module)")

    st.divider()

    st.subheader("Session Management")

    if st.button(
        "🗑 Clear Current Analysis",
        type="secondary"
    ):

        st.session_state.analysis_data = None
        st.session_state.ats_score = None
        st.session_state.ats_breakdown = None
        st.session_state.skill_categories = None
        st.session_state.report_bytes = None
        st.session_state.resume_bytes = None
        st.session_state.resume_name = None
        st.session_state.resume_text = None
        st.session_state.resume_signature = None
        st.session_state.analysis_history = []

        st.success(
            "Current session analysis has been cleared."
        )

        st.rerun()

    st.caption(
        "Clearing the session removes the current analysis "
        "and uploaded resume from the application session."
    )


# =========================================================
# 15. FOOTER
# =========================================================

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        color:#64748B;
        font-size:13px;
        padding:10px;
    ">
        <b>ResuMetric</b> | AI-Powered Resume Intelligence Platform
        <br>
        Built with Python, Streamlit and Generative AI
    </div>
    """,
    unsafe_allow_html=True
)