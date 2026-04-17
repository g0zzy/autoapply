"""
Matcher Agent — keyword overlap scoring. No LLM used.
"""

import re

# Hardcoded candidate CV / profile
CANDIDATE_PROFILE = """
Name: Alex Rivera
Experience: 6 years in software engineering

Skills:
- Languages: Python, TypeScript, Go (basic)
- Frameworks: FastAPI, React, Node.js, GraphQL
- Databases: PostgreSQL, Redis, MongoDB
- Cloud: AWS (EC2, S3, Lambda, RDS), Docker, Kubernetes (basic)
- AI/ML: PyTorch, Hugging Face Transformers, LLM APIs (OpenAI, Gemini), RAG pipelines, vector databases (Pinecone, Chroma)
- DevOps: GitHub Actions, Terraform (basic), CI/CD pipelines
- Other: REST APIs, gRPC (basic), Kafka (basic), WebSockets

Past roles:
- Senior Software Engineer at a fintech startup (3 years): built payment processing services in Python/FastAPI on AWS
- ML Engineer at an AI startup (2 years): built RAG pipelines, fine-tuned LLMs, deployed models with FastAPI
- Freelance Full Stack Developer (1 year): React + Node.js projects

Education: BSc Computer Science
"""


def _tokenize(text: str) -> set:
    """Lowercase and split text into word tokens."""
    words = re.split(r"[\s,/\(\)\[\]]+", text.lower())
    return {w for w in words if len(w) > 2}


def match_profile(analysis: dict) -> dict:
    candidate_tokens = _tokenize(CANDIDATE_PROFILE)

    required = [s.lower() for s in analysis.get("required_skills", [])]
    preferred = [s.lower() for s in analysis.get("preferred_skills", [])]
    keywords = [k.lower() for k in analysis.get("keywords", [])]

    def skill_matched(skill: str) -> bool:
        skill_tokens = _tokenize(skill)
        # Match if any skill token appears in candidate profile
        return bool(skill_tokens & candidate_tokens)

    matched_required = [s for s in required if skill_matched(s)]
    missing_required = [s for s in required if not skill_matched(s)]
    matched_preferred = [s for s in preferred if skill_matched(s)]

    # Score: required skills are worth 70 points, preferred 30
    req_score = (len(matched_required) / len(required) * 70) if required else 70
    pref_score = (len(matched_preferred) / len(preferred) * 30) if preferred else 30
    match_score = round(req_score + pref_score)

    strengths = matched_required + matched_preferred
    gaps = missing_required + [s for s in preferred if not skill_matched(s)]

    return {
        "match_score": match_score,
        "strengths": strengths[:8],  # cap list length
        "gaps": gaps[:6],
    }
