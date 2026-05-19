---
title: Career Chat AI
app_file: CareerChat.py
sdk: gradio
sdk_version: 5.49.1
---

# Career Chat AI

Career Chat AI is a portfolio-focused conversational assistant that answers recruiter and hiring-manager questions using career materials supplied by the repository owner. It is designed to present professional experience clearly, assess role fit against a job description, generate tailored cover letters, and capture follow-up opportunities through lightweight notification tooling.

The project is built as a Gradio application for local use or deployment to Hugging Face Spaces. It is structured to keep private documents and secrets out of version control while still making the app easy to run and review.

## Features

- Conversational career chatbot grounded in resume and summary content
- Job-fit analysis with strengths, gaps, and positioning suggestions
- Tailored cover letter generation from candidate materials and a role description
- Lead capture for contact details and hiring opportunities
- Unknown-question logging for content gaps and future improvement
- Hugging Face Spaces-compatible project layout

## Tech Stack

- Python 3.10+
- Gradio for the chat UI
- OpenAI Python SDK for model access and tool calling
- `python-dotenv` for local environment configuration
- `pypdf` for reading private resume and supporting PDFs
- `requests` for optional Pushover notifications

## Project Structure

```text
1_foundations/
├── CareerChat.py        # Main Gradio app
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variable template
├── SECURITY.md          # Security and disclosure guidance
└── me/
    ├── summary.txt      # Public text summary used by the chatbot
    └── *.pdf            # Private source documents, kept out of git
```

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Copy the example environment file and add your own values:

```bash
cp .env.example .env
```

4. Place your private source documents in `me/`:
- `Resume_5_26.pdf`
- `OHF_CL.pdf`
- `summary.txt`

## Environment Variables

The application reads configuration from `.env`.

Required:

- `OPENAI_API_KEY`: API key used for chat completions

Optional:

- `PUSHOVER_TOKEN`: Pushover app token for notifications
- `PUSHOVER_USER`: Pushover user key for notifications

Only placeholder values belong in `.env.example`. Never commit real secrets.

## Run Locally

Start the Gradio app:

```bash
python CareerChat.py
```

Gradio will print a local URL in the terminal. Open that URL in your browser to test the chatbot.

## Privacy And Security Notes

- Do not commit `.env`, `*.env`, API keys, or personal PDFs.
- Private documents in `me/*.pdf` are intentionally ignored by git.
- Keep files such as `Resume_5_26.pdf`, `OHF_CL.pdf`, and `Academic_Transcript_OCR.pdf` local only.
- Review logs and notifications before sharing screenshots or demos, because they may contain recruiter contact details.

## Deployment Notes For Hugging Face Spaces

- This repository layout is compatible with Gradio Spaces because the README front matter points to `CareerChat.py`.
- Add `OPENAI_API_KEY` and any optional notification secrets in the Space settings, not in the repository.
- Upload only non-sensitive files. Private PDFs should be provided securely in the deployment environment and should not be stored in the public Space repository.
- Confirm the app can start without optional notification variables if you deploy a public demo.

## Future Improvements

- Add automated tests around prompt assembly and tool-call flows
- Support a safer document-ingestion path for deployment environments
- Add structured evaluation examples for recruiter and hiring scenarios
