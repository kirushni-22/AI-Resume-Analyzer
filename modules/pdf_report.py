import os

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from reportlab.lib import colors
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.platypus import PageBreak

from datetime import datetime
from reportlab.platypus import Image


from modules.skill_analysis import categorize_skills
from modules.skill_chart import create_category_chart


styles = getSampleStyleSheet()

PRIMARY = HexColor("#2563EB")
SECONDARY = HexColor("#EFF6FF")
SUCCESS = HexColor("#16A34A")
WARNING = HexColor("#F59E0B")
DANGER = HexColor("#DC2626")
TEXT = HexColor("#1F2937")


title_style = styles["Title"]
title_style.alignment = TA_CENTER
title_style.textColor = colors.white


heading = styles["Heading2"]
heading.textColor = HexColor("#0F62FE")


normal = styles["BodyText"]

def add_page_number(canvas, doc):

    canvas.saveState()

    canvas.setFont(
        "Helvetica",
        9
    )

    canvas.setFillColor(
        colors.grey
    )

    canvas.drawString(
        40,
        25,
        "AI Resume Analyzer | Generated using AI"
    )

    canvas.drawRightString(
        550,
        25,
        f"Page {doc.page}"
    )

    canvas.restoreState()


def section_title(text):

    return Table(

        [

        [

        Paragraph(
            f"<b>{text}</b>",
            heading
        )

        ]

        ],

        colWidths=[7.2*inch],

        style=TableStyle(

            [

            (
            "BACKGROUND",
            (0,0),
            (-1,-1),
            SECONDARY
            ),

            (
            "TEXTCOLOR",
            (0,0),
            (-1,-1),
            PRIMARY
            ),

            (
            "LINEBELOW",
            (0,-1),
            (-1,-1),
            2,
            PRIMARY
            ),

            (
            "LEFTPADDING",
            (0,0),
            (-1,-1),
            10
            ),

            (
            "TOPPADDING",
            (0,0),
            (-1,-1),
            8
            ),

            (
            "BOTTOMPADDING",
            (0,0),
            (-1,-1),
            8
            )

            ]

        )

    )


def generate_report(data, ats_score, ats_breakdown):
    filename = "Resume_Analysis_Report.pdf"

    doc = SimpleDocTemplate(
        filename,
        rightMargin=30,
        leftMargin=30,
        topMargin=30,
        bottomMargin=30
    )

    story = []

    # -------------------------------------------------
    # Header
    # -------------------------------------------------

    header = Table(

    [[

        Paragraph(
            """
            <font size=24>
            <b>AI Resume Analyzer</b>
            </font>
            <br/>
            <font size=14>
            Professional Resume Intelligence Report
            </font>
            """,
            title_style
        )

    ]],

    colWidths=[7.2*inch]

)

    header.setStyle(

    TableStyle(

        [

            (
             "BACKGROUND",
             (0,0),
             (-1,-1),
             PRIMARY
            ),

            (
             "ALIGN",
             (0,0),
             (-1,-1),
             "CENTER"
            ),

            (
             "TOPPADDING",
             (0,0),
             (-1,-1),
             25
            ),

            (
             "BOTTOMPADDING",
             (0,0),
             (-1,-1),
             25
            )

        ]

    )

)

    story.append(header)

    story.append(
        Spacer(
            1,
            25
        )
    )

    story.append(
        Paragraph(
            """
            <b>AI-powered resume evaluation with ATS optimization,
            skill gap detection, and career recommendations.</b>
            """,
            normal
        )
    )

    story.append(Spacer(1,25))

    story.append(Spacer(1,15))

    story.append(
        Paragraph(
            f"<b>Generated:</b> {datetime.now().strftime('%d %B %Y %I:%M %p')}",
            normal
        )
    )

    story.append(Spacer(1,20))

    # -------------------------------------------------
    # Candidate Information
    # -------------------------------------------------

    story.append(section_title("👤 Candidate Information"))

    story.append(Spacer(1,10))

    info = [

        ["Name", data.get("name","")],

        ["Email", data.get("email","")],

        ["Phone", data.get("phone","")],

        ["Target Role", data.get("target_role","")],

    ]

    table = Table(
        info,
        colWidths=[2*inch,5*inch]
    )

    table.setStyle(
        TableStyle(
            [

                ("GRID",(0,0),(-1,-1),0.5,colors.grey),

                ("BACKGROUND",(0,0),(0,-1),HexColor("#F5F7FA")),

                ("FONTNAME",(0,0),(0,-1),"Helvetica-Bold"),

                ("BOTTOMPADDING",(0,0),(-1,-1),8),

            ]
        )
    )

    story.append(table)

    story.append(Spacer(1,20))

    # -------------------------------------------------
    # ATS SCORE CARD
    # -------------------------------------------------

    story.append(section_title("📊 ATS Score"))

    story.append(Spacer(1,10))

    score = Table(

[

[
Paragraph(
f"""
<font size=26 color="#16A34A">
<b>{ats_score}/100</b>
</font>
<br/>
ATS SCORE
""",
normal
)

],

[
Paragraph(
f"""
Target Role Match:
<b>
{data.get("match_percentage","N/A")}
</b>
""",
normal
)

]

],

colWidths=[7*inch]

)

    score.setStyle(

TableStyle(

[

(
"BACKGROUND",
(0,0),
(-1,-1),
SECONDARY
),

(
"ALIGN",
(0,0),
(-1,-1),
"CENTER"
),

(
"BOX",
(0,0),
(-1,-1),
1,
PRIMARY
),

(
"TOPPADDING",
(0,0),
(-1,-1),
15
),

(
"BOTTOMPADDING",
(0,0),
(-1,-1),
15
)

]

)

)

    story.append(score)

    story.append(Spacer(1,25))

    # -------------------------------------------------
    # ATS Breakdown
    # -------------------------------------------------

    story.append(section_title("📈 ATS Breakdown"))

    story.append(Spacer(1, 10))

    breakdown_data = [
        ["Category", "Score", "Status"]
    ]

    for category, score in ats_breakdown.items():

        if score >= 18:
            status = "Excellent"
            status_color = colors.green

        elif score >= 10:
            status = "Good"
            status_color = colors.orange

        else:
            status = "Needs Improvement"
            status_color = colors.red

        breakdown_data.append(
            [
                category,
                str(score),
                Paragraph(
                    f'<font color="{status_color.hexval()}"><b>{status}</b></font>',
                    normal
                )
            ]
        )

    breakdown_table = Table(
        breakdown_data,
        colWidths=[3.5*inch, 1*inch, 2.2*inch]
    )

    breakdown_table.setStyle(
        TableStyle(
            [

                ("BACKGROUND", (0,0), (-1,0), HexColor("#0F62FE")),
                ("TEXTCOLOR", (0,0), (-1,0), colors.white),
                ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
                ("ALIGN", (1,1), (-1,-1), "CENTER"),

                ("GRID", (0,0), (-1,-1), 0.5, colors.grey),

                ("BACKGROUND", (0,1), (-1,-1), HexColor("#F8FAFD")),

                ("BOTTOMPADDING", (0,0), (-1,-1), 8),
                ("TOPPADDING", (0,0), (-1,-1), 8),

            ]
        )
    )

    story.append(breakdown_table)

    story.append(Spacer(1,20))

    # -------------------------------------------------
    # Skill Distribution Chart
    # -------------------------------------------------

    skills = data.get("skills", [])

    skill_categories = categorize_skills(skills)

    fig = create_category_chart(skill_categories)

    chart_path = "skill_chart.png"

    fig.savefig(chart_path, dpi=200, bbox_inches="tight")

    story.append(section_title("📈 Skill Distribution"))

    story.append(Spacer(1, 10))

    story.append(
        Image(
            chart_path,
            width=6.5*inch,
            height=3.8*inch
        )
    )

    story.append(Spacer(1, 20))

    # -------------------------------------------------
    # Technical Skills
    # -------------------------------------------------

    story.append(section_title("🛠 Technical Skills"))

    story.append(Spacer(1, 10))

    for category, items in skill_categories.items():

        if not items:
            continue

        story.append(
            Paragraph(
                f"<b>{category}</b>",
                heading
            )
        )

        bullet = "<br/>".join(
            [f"• {skill}" for skill in items]
        )

        story.append(
            Paragraph(
                bullet,
                normal
            )
        )

        story.append(
            Spacer(1, 8)
        )

    # -------------------------------------------------
    # Projects
    # -------------------------------------------------

    story.append(section_title("🚀 Projects"))

    story.append(Spacer(1, 10))

    projects = data.get("projects", [])

    if projects:

        for project in projects:

            story.append(
                Paragraph(
                    f"<b>{project.get('name','Project')}</b>",
                    heading
                )
            )

            tech = ", ".join(
                project.get(
                    "technologies",
                    []
                )
            )

            story.append(
                Paragraph(
                    f"<b>Technologies:</b> {tech}",
                    normal
                )
            )

            story.append(
                Paragraph(
                    project.get(
                        "description",
                        ""
                    ),
                    normal
                )
            )

            story.append(
                Spacer(1, 15)
            )

    else:

        story.append(
            Paragraph(
                "No projects available.",
                normal
            )
        )

    # -------------------------------------------------
    # Missing Skills
    # -------------------------------------------------

    story.append(
        section_title("⚠ Missing Skills")
    )

    story.append(
        Spacer(1,10)
    )

    missing_skills = data.get(
        "missing_skills",
        []
    )

    if missing_skills:

        missing_text = "<br/>".join(
            [
                f"• {skill}"
                for skill in missing_skills
            ]
        )

        story.append(
            Paragraph(
                missing_text,
                normal
            )
        )

    else:

        story.append(
            Paragraph(
                "No major skill gaps detected.",
                normal
            )
        )

    story.append(
        Spacer(1,20)
    )

    # -------------------------------------------------
    # AI Improvement Suggestions
    # -------------------------------------------------

    story.append(
        section_title("💡 AI Improvement Suggestions")
    )

    story.append(
        Spacer(1,10)
    )

    suggestions = data.get(
        "improvement_suggestions",
        []
    )

    if suggestions:

        suggestion_text = "<br/>".join(
            [
                f"✓ {item}"
                for item in suggestions
            ]
        )

        story.append(
            Paragraph(
                suggestion_text,
                normal
            )
        )

    else:

        story.append(
            Paragraph(
                "No suggestions available.",
                normal
            )
        )

    story.append(
        Spacer(1,20)
    )

    # -------------------------------------------------
    # AI Summary
    # -------------------------------------------------

    story.append(
        section_title("📝 AI Summary")
    )

    story.append(
        Spacer(1,10)
    )

    summary = data.get(
        "summary",
        ""
    )

    story.append(
        Paragraph(
            summary,
            normal
        )
    )

    story.append(
        Spacer(1,30)
    )

    # -------------------------------------------------

    doc.build(
        story,
        onFirstPage=add_page_number,
        onLaterPages=add_page_number
    )

    if os.path.exists(chart_path):
        os.remove(chart_path)

    return filename
