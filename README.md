# AutoApply

AI-powered job application pipeline. Finds relevant job listings, analyzes them, scores them against your profile, and generates tailored cover letters and CV suggestions — all in one script.

## Setup

### 1. Clone / open in Daytona

```bash
cd autoapply
```

### 2. Add your Gemini API key

Create a `.env` file in the project root:

```bash
echo "GEMINI_API_KEY=your_key_here" > .env
```

Get a free key at [Google AI Studio](https://aistudio.google.com/app/apikey).

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the pipeline

```bash
python run_pipeline.py
```

## Output

All results are written to the `outputs/` folder:

| File | Description |
|---|---|
| `applications.json` | Full structured results (analysis, match scores, assets) |
| `cover_letter_<n>.txt` | Plain-text cover letter for job n |
| `cv_suggestions_<n>.txt` | Plain-text CV improvement tips for job n |

### Example `applications.json` shape

```json
{
  "applications": [
    {
      "id": 1,
      "company": "Stripe",
      "role": "Senior Backend Engineer",
      "location": "Remote (US)",
      "url": "https://stripe.com/jobs/1001",
      "analysis": {
        "required_skills": ["Python", "PostgreSQL", "AWS"],
        "preferred_skills": ["Kafka", "Kubernetes"],
        "keywords": ["distributed systems", "payments"],
        "seniority": "senior"
      },
      "match": {
        "match_score": 85,
        "strengths": ["Python", "PostgreSQL", "AWS"],
        "gaps": ["Kafka"]
      },
      "application_assets": {
        "cover_letter": "...",
        "cover_letter_file": "cover_letter_1.txt",
        "cv_suggestions": ["Add Kafka project to experience section", "..."],
        "cv_suggestions_file": "cv_suggestions_1.txt"
      }
    }
  ]
}
```

## Architecture

```
run_pipeline.py
├── agents/job_finder.py   — returns mock job listings
├── agents/analyzer.py     — Gemini: extracts skills + keywords from JD
├── agents/matcher.py      — keyword overlap scoring (no LLM)
└── agents/generator.py    — Gemini: writes cover letter + CV tips
```

## Candidate Profile

The candidate profile is hardcoded in `agents/matcher.py` (`CANDIDATE_PROFILE`). Edit it to match your own background before running.
