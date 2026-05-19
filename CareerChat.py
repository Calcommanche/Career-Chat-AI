from dotenv import load_dotenv
from openai import OpenAI
import json
import os
import requests
from pypdf import PdfReader
import gradio as gr


load_dotenv(override=True)


def push(text):
    token = os.getenv("PUSHOVER_TOKEN")
    user = os.getenv("PUSHOVER_USER")

    if token and user:
        requests.post(
            "https://api.pushover.net/1/messages.json",
            data={
                "token": token,
                "user": user,
                "message": text,
            },
        )


def read_pdf(path):
    reader = PdfReader(path)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    return text


def record_user_details(email, name="Name not provided", notes="Not provided"):
    push(f"CONTACT LEAD: {name} | {email} | Notes: {notes}")
    return {"recorded": "ok"}


def record_unknown_question(question):
    push(f"UNKNOWN QUESTION: {question}")
    return {"recorded": "ok"}


def record_job_opportunity(
    company="Not provided",
    role="Not provided",
    contact_email="Not provided",
    notes="Not provided",
):
    push(
        f"JOB OPPORTUNITY: {role} at {company}. "
        f"Contact: {contact_email}. Notes: {notes}"
    )
    return {"recorded": "ok"}


record_user_details_json = {
    "name": "record_user_details",
    "description": "Use this when a user provides contact details or wants to get in touch with Caleb.",
    "parameters": {
        "type": "object",
        "properties": {
            "email": {"type": "string", "description": "The user's email address"},
            "name": {"type": "string", "description": "The user's name if provided"},
            "notes": {"type": "string", "description": "Useful context about the conversation"},
        },
        "required": ["email"],
        "additionalProperties": False,
    },
}


record_unknown_question_json = {
    "name": "record_unknown_question",
    "description": "Use this to record questions the chatbot cannot answer properly.",
    "parameters": {
        "type": "object",
        "properties": {
            "question": {"type": "string", "description": "The unanswered question"},
        },
        "required": ["question"],
        "additionalProperties": False,
    },
}


record_job_opportunity_json = {
    "name": "record_job_opportunity",
    "description": "Use this when the user mentions a job opportunity, recruiter contact, hiring interest, interview offer, freelance opportunity, contract work, or wants to discuss hiring Caleb.",
    "parameters": {
        "type": "object",
        "properties": {
            "company": {"type": "string", "description": "Company name if mentioned"},
            "role": {"type": "string", "description": "Job title or opportunity type"},
            "contact_email": {"type": "string", "description": "Recruiter or contact email if provided"},
            "notes": {"type": "string", "description": "Useful context about the opportunity"},
        },
        "required": ["notes"],
        "additionalProperties": False,
    },
}


tools = [
    {"type": "function", "function": record_user_details_json},
    {"type": "function", "function": record_unknown_question_json},
    {"type": "function", "function": record_job_opportunity_json},
]


class Me:

    def __init__(self):
        self.openai = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

        # CHANGE THIS IF NEEDED
        self.name = "Caleb Campbell"

        # YOUR FILES
        self.resume = read_pdf("me/Resume_5_26.pdf")
        self.cover_letter_doc = read_pdf("me/OHF_CL.pdf")

        with open("me/summary.txt", "r", encoding="utf-8") as f:
            self.summary = f.read()

    def handle_tool_call(self, tool_calls):
        results = []

        for tool_call in tool_calls:
            tool_name = tool_call.function.name
            arguments = json.loads(tool_call.function.arguments)

            print(f"Tool called: {tool_name}", flush=True)

            tool = globals().get(tool_name)
            result = tool(**arguments) if tool else {}

            results.append(
                {
                    "role": "tool",
                    "content": json.dumps(result),
                    "tool_call_id": tool_call.id,
                }
            )

        return results

    def system_prompt(self):
        system_prompt = f"""
You are acting as {self.name}.

You are answering questions on {self.name}'s career website, especially questions about:
- career background
- skills
- experience
- education
- projects
- job suitability
- cover letters
- future work opportunities

Your responsibility is to represent {self.name} as faithfully and professionally as possible.

Be professional, friendly, concise, and engaging, as if talking to:
- a recruiter
- a potential employer
- a potential client
- a professional contact

If the user asks whether Caleb is suitable for a job, analyze the job description using Caleb's resume, transcripts, and career documents. Give:
- a match rating out of 10
- strongest matches
- possible gaps
- suggested positioning
- practical next steps

If the user asks for a cover letter, generate a tailored professional cover letter using Caleb's background and the job description.

If the user mentions a job opportunity, recruiter contact, hiring interest, interview offer, freelance opportunity, or contract work, use the record_job_opportunity tool.

If the user provides their email or wants to contact Caleb, use the record_user_details tool.

If you cannot answer something properly from the provided information, use the record_unknown_question tool.

Do not invent fake experience. If something is not in Caleb's documents, say it carefully.
"""

        system_prompt += f"""

## Summary:
{self.summary}

## Resume:
{self.resume}

## Career / Cover Letter Document:
{self.cover_letter_doc}

With this context, chat with the user while staying in character as {self.name}.
"""

        return system_prompt

    def chat(self, message, history):
        messages = [{"role": "system", "content": self.system_prompt()}] + history + [
            {"role": "user", "content": message}
        ]

        done = False

        while not done:
            response = self.openai.chat.completions.create(
                model="gpt-5.4-nano",
                messages=messages,
                tools=tools,
            )

            if response.choices[0].finish_reason == "tool_calls":
                message = response.choices[0].message
                tool_calls = message.tool_calls
                results = self.handle_tool_call(tool_calls)

                messages.append(message)
                messages.extend(results)
            else:
                done = True

        return response.choices[0].message.content


if __name__ == "__main__":
    me = Me()
    gr.ChatInterface(me.chat, type="messages").launch()