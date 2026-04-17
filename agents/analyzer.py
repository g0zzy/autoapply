"""
Analyzer Agent — uses Claude to extract structured info from a job description.
"""

import json
import os
import re

import anthropic


def _clean_json(text: str) -> str:
    text = text.strip()
    text = re.sub(r"^```(?:json)?", "", text).strip()
    text = re.sub(r"```$", "", text).strip()
    return text


def analyze_job(description: str, retries: int = 3) -> dict:
    client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

    prompt = f"""You are a job description parser. Analyze the job description below and return ONLY valid JSON — no explanation, no markdown.

JSON schema:
{{
  "required_skills": ["list of must-have skills"],
  "preferred_skills": ["list of nice-to-have skills"],
  "keywords": ["important domain keywords"],
  "seniority": "junior | mid | senior | staff | lead"
}}

Job description:
{description}

Return ONLY valid JSON."""

    for attempt in range(1, retries + 1):
        try:
            response = client.messages.create(
                model="claude-haiku-4-5-20251001",
                max_tokens=1024,
                messages=[{"role": "user", "content": prompt}],
            )
            cleaned = _clean_json(response.content[0].text)
            return json.loads(cleaned)
        except anthropic.RateLimitError:
            wait = 60 * attempt
            print(f"  [analyzer] Rate limited, waiting {wait}s (attempt {attempt})...")
            import time; time.sleep(wait)
        except json.JSONDecodeError:
            if attempt < retries:
                print(f"  [analyzer] Invalid JSON on attempt {attempt}, retrying...")
                import time; time.sleep(2)
            else:
                print("  [analyzer] Failed to get valid JSON after retries, returning empty analysis.")
                return {
                    "required_skills": [],
                    "preferred_skills": [],
                    "keywords": [],
                    "seniority": "unknown",
                }
    return {
        "required_skills": [],
        "preferred_skills": [],
        "keywords": [],
        "seniority": "unknown",
    }
