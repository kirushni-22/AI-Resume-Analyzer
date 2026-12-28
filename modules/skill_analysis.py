def categorize_skills(skills):

    categories = {

        "Programming Languages": [],

        "Frontend": [],

        "Backend": [],

        "Database": [],

        "AI / ML": [],

        "Tools": []

    }


    programming = [
        "Python",
        "Java",
        "C++",
        "C",
        "JavaScript"
    ]


    frontend = [
        "HTML",
        "CSS",
        "React",
        "React.js",
        "Angular",
        "Vue"
    ]


    backend = [
        "Node.js",
        "Express",
        "REST APIs",
        "FastAPI",
        "Django",
        "Flask"
    ]


    database = [
        "SQL",
        "MongoDB",
        "PostgreSQL",
        "MySQL"
    ]


    ai_ml = [
        "OpenAI API",
        "Machine Learning",
        "Deep Learning",
        "RAG",
        "LLM",
        "LangChain"
    ]


    tools = [
        "GitHub",
        "Git",
        "Postman",
        "Docker",
        "AWS"
    ]


    for skill in skills:

        skill_lower = skill.lower()


        if skill in programming:
            categories["Programming Languages"].append(skill)


        elif skill in frontend:
            categories["Frontend"].append(skill)


        elif skill in backend:
            categories["Backend"].append(skill)


        elif skill in database:
            categories["Database"].append(skill)


        elif skill in ai_ml:
            categories["AI / ML"].append(skill)


        elif skill in tools:
            categories["Tools"].append(skill)


    return categories