"""
Generator Agent — uses Claude to produce a tailored cover letter and CV suggestions.
"""

import json
import os
import re

import anthropic

from agents.matcher import CANDIDATE_PROFILE


def _clean_json(text: str) -> str:
    text = text.strip()
    text = re.sub(r"^```(?:json)?", "", text).strip()
    text = re.sub(r"```$", "", text).strip()
    return text


def generate_application(job: dict, analysis: dict, match: dict, retries: int = 3) -> dict:
    client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

    strengths = ", ".join(match.get("strengths", [])) or "N/A"
    gaps = ", ".join(match.get("gaps", [])) or "None"

    prompt = f"""You are a professional career coach writing job application materials for a candidate.

Candidate profile:
{CANDIDATE_PROFILE}

Job they are applying for:
- Title: {job['title']}
- Company: {job['company']}
- Location: {job['location']}
- Description: {job['description']}

Analysis of the job:
- Required skills: {', '.join(analysis.get('required_skills', []))}
- Preferred skills: {', '.join(analysis.get('preferred_skills', []))}
- Seniority: {analysis.get('seniority', 'N/A')}

Candidate match:
- Match score: {match['match_score']}/100
- Strengths: {strengths}
- Gaps: {gaps}

Tasks:
1. Write a concise, tailored cover letter (3 short paragraphs). Be specific, not generic. Reference the company and role directly.
2. Provide 3–5 concrete CV improvement suggestions to better target this role.

Return ONLY valid JSON in this exact format — no explanation, no markdown:
{{
  "cover_letter": "full cover letter text here",
  "cv_suggestions": [
    "suggestion 1",
    "suggestion 2",
    "suggestion 3"
  ]
}}"""

    for attempt in range(1, retries + 1):
        try:
            response = client.messages.create(
                model="claude-haiku-4-5-20251001",
                max_tokens=2048,
                messages=[{"role": "user", "content": prompt}],
            )
            cleaned = _clean_json(response.content[0].text)
            return json.loads(cleaned)
        except anthropic.RateLimitError:
            import time
            wait = 60 * attempt
            print(f"  [generator] Rate limited, waiting {wait}s (attempt {attempt})...")
            time.sleep(wait)
        except json.JSONDecodeError:
            if attempt < retries:
                import time
                print(f"  [generator] Invalid JSON on attempt {attempt}, retrying...")
                time.sleep(2)
            else:
                print("  [generator] Failed to get valid JSON, returning placeholder.")
                return {
                    "cover_letter": "Cover letter generation failed. Please retry.",
                    "cv_suggestions": ["Retry generation with a valid API key."],
                }
    return {
        "cover_letter": "Cover letter generation failed. Please retry.",
        "cv_suggestions": ["Retry generation with a valid API key."],
    }
