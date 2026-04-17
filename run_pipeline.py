"""
AutoApply — main pipeline.

Runs: Job Finder → Analyzer → Matcher → Generator
Saves:
  outputs/applications.json         — full structured results
  outputs/cover_letter_<n>.txt      — plain-text cover letter per job
  outputs/cv_suggestions_<n>.txt    — plain-text CV suggestions per job
"""

import json
import os

from dotenv import load_dotenv

from agents.job_finder import find_jobs
from agents.analyzer import analyze_job
from agents.matcher import match_profile
from agents.generator import generate_application

load_dotenv()

OUTPUTS_DIR = os.path.join(os.path.dirname(__file__), "outputs")


def save_text_file(filename: str, content: str) -> None:
    path = os.path.join(OUTPUTS_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"  Saved: outputs/{filename}")


def main():
    os.makedirs(OUTPUTS_DIR, exist_ok=True)
    applications = []

    # ── Step 1: Find jobs ──────────────────────────────────────────────────────
    print("\nRunning Job Finder...")
    jobs = find_jobs()
    print(f"  Found {len(jobs)} jobs.")

    for i, job in enumerate(jobs, start=1):
        print(f"\n{'─' * 60}")
        print(f"  Job {i}/{len(jobs)}: {job['title']} @ {job['company']}")

        # ── Step 2: Analyze ────────────────────────────────────────────────────
        print("  Analyzing job...")
        analysis = analyze_job(job["description"])

        # ── Step 3: Match ──────────────────────────────────────────────────────
        print("  Matching profile...")
        match = match_profile(analysis)
        print(f"    Match score: {match['match_score']}/100")

        # ── Step 4: Generate ───────────────────────────────────────────────────
        print("  Generating application...")
        assets = generate_application(job, analysis, match)

        # ── Persist text files ─────────────────────────────────────────────────
        cover_letter_file = f"cover_letter_{i}.txt"
        cv_suggestions_file = f"cv_suggestions_{i}.txt"

        save_text_file(cover_letter_file, assets["cover_letter"])

        cv_text = "\n".join(
            f"{idx}. {tip}"
            for idx, tip in enumerate(assets["cv_suggestions"], start=1)
        )
        save_text_file(cv_suggestions_file, cv_text)

        # ── Collect structured result ──────────────────────────────────────────
        applications.append(
            {
                "id": i,
                "company": job["company"],
                "role": job["title"],
                "location": job["location"],
                "url": job["url"],
                "analysis": analysis,
                "match": match,
                "application_assets": {
                    "cover_letter": assets["cover_letter"],
                    "cover_letter_file": cover_letter_file,
                    "cv_suggestions": assets["cv_suggestions"],
                    "cv_suggestions_file": cv_suggestions_file,
                },
            }
        )

    # ── Save master JSON ───────────────────────────────────────────────────────
    output_path = os.path.join(OUTPUTS_DIR, "applications.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump({"applications": applications}, f, indent=2, ensure_ascii=False)

    print(f"\n{'═' * 60}")
    print("Pipeline complete!")
    print(f"  Full results : outputs/applications.json")
    print(f"  Cover letters: outputs/cover_letter_<n>.txt")
    print(f"  CV tips      : outputs/cv_suggestions_<n>.txt")
    print(f"{'═' * 60}\n")


if __name__ == "__main__":
    main()
