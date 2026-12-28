def calculate_ats_score(data):

    breakdown = {}


    score = 0


    # Contact

    contact = 0

    if data.get("name"):
        contact += 5

    if data.get("email"):
        contact += 5


    breakdown["Contact Information"] = contact
    score += contact



    # Education

    education = 0

    if data.get("education"):
        education = 10


    breakdown["Education"] = education
    score += education



    # Skills

    skills = len(
        data.get("skills", [])
    )


    if skills >= 15:
        skill_score = 25

    elif skills >= 10:
        skill_score = 20

    elif skills >= 5:
        skill_score = 15

    else:
        skill_score = 5


    breakdown["Technical Skills"] = skill_score
    score += skill_score



    # Projects

    projects = len(
        data.get("projects", [])
    )


    if projects >= 2:

        project_score = 20

    elif projects == 1:

        project_score = 12

    else:

        project_score = 0


    breakdown["Projects"] = project_score
    score += project_score



    # Role Match

    match = data.get(
        "match_percentage",
        "0"
    )


    try:

        match = int(
            ''.join(
                filter(
                    str.isdigit,
                    match
                )
            )
        )

    except:

        match = 0



    role_score = int(
        match * 0.20
    )


    breakdown["Role Match"] = role_score

    score += role_score



    # Resume Quality

    quality = 15


    missing = len(
        data.get(
            "missing_skills",
            []
        )
    )


    # penalty

    quality -= missing


    if quality < 0:

        quality = 0


    breakdown["Resume Quality"] = quality

    score += quality



    return {

        "total_score": min(score,100),

        "breakdown": breakdown

    }