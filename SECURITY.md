# Security Policy

## Supported Use

This repository is intended as a portfolio project and reference implementation for a career-focused AI chatbot. It processes personal career materials locally and may send limited notification data when optional integrations are enabled.

## Responsible Disclosure

If you discover a security issue, do not open a public issue containing exploit details, secrets, or personal data.

Report the issue privately to the repository owner with:

- a clear description of the problem
- reproduction steps
- impact assessment
- any suggested remediation

The maintainer should acknowledge receipt, investigate the report, and remediate or rotate affected credentials as needed before public disclosure.

## Secret Handling

- Never commit `.env` files, `*.env` files, API keys, tokens, or personal credentials.
- Never commit private PDFs or personal source documents stored under `me/`.
- Use `.env.example` for placeholders only.
- Store production or demo secrets in the deployment platform's secret manager, such as Hugging Face Spaces repository secrets.
- Rotate any credential immediately if it is exposed in git history, logs, screenshots, or a public Space.

## Personal Data Handling

- Resume files, transcripts, cover letters, recruiter emails, and contact details should be treated as sensitive personal information.
- Review notification integrations carefully, because they may transmit candidate or recruiter data to third-party services.
- Remove or redact personal data before sharing logs, screenshots, traces, or demo recordings.

## Hardening Recommendations

- Restrict the app to the minimum required environment variables.
- Validate all deployment secrets after configuration changes.
- Review repository status before every commit to ensure private files are not staged.
- Prefer private storage and access controls for any deployment that requires personal documents.
