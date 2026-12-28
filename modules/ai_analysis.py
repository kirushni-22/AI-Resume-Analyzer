import os
import time
import json

from dotenv import load_dotenv
from google import genai


# Load environment variables

load_dotenv()


# Gemini client

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)



def clean_json_response(text):

    """
    Remove markdown formatting
    and return clean JSON string
    """

    text = text.strip()


    if text.startswith("```json"):

        text = text.replace(
            "```json",
            ""
        )

        text = text.replace(
            "```",
            ""
        )


    elif text.startswith("```"):

        text = text.replace(
            "```",
            ""
        )


    return text.strip()





def analyze_resume(resume_text, target_role):


    # Limit resume size

    resume_text = resume_text[:15000]



    prompt = f"""

You are an expert technical recruiter,
ATS resume evaluator and career advisor.


Analyze the resume for this target role:

TARGET ROLE:

{target_role}



Return ONLY valid JSON.

Do not add explanations.

JSON FORMAT:


{{
"name":"",
"email":"",
"phone":"",
"target_role":"",
"match_percentage":"",
"skills":[],
"education":"",
"experience":"",
"projects":[
    {{
    "name":"",
    "technologies":[],
    "description":""
    }}
],
"summary":"",
"missing_skills":[],
"recommended_roles":[],
"improvement_suggestions":[]
}}



RESUME:

{resume_text}

"""



    for attempt in range(3):

        try:


            response = client.models.generate_content(

    model="gemini-3.5-flash-lite",

    contents=prompt,

    config={

        "temperature":0.2,

        "response_mime_type":"application/json"

    }

)


            cleaned = clean_json_response(
                response.text
            )


            # Validate JSON

            json.loads(cleaned)


            return cleaned



        except Exception as e:


            error_message = str(e)



            print(
                "Gemini Error:",
                error_message
            )



            # Temporary server overload

            if (
                "503" in error_message
                or
                "UNAVAILABLE" in error_message
            ):


                if attempt < 2:

                    time.sleep(
                        5 * (attempt + 1)
                    )

                    continue



            # Rate limit

            if "429" in error_message:


                if attempt < 2:

                    time.sleep(10)

                    continue



            return f"ERROR: {error_message}"



    return (
        "AI service unavailable. "
        "Please try again later."
    )