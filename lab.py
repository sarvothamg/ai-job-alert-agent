"""Standalone fictional offline personal lab."""
from datetime import date
def job_alert(jobs, skills, *, today, max_age=2):
    """Rank supplied fictional postings; no applications or scraping."""
    today = date.fromisoformat(today)
    known = {str(s).strip().lower() for s in skills}
    result = []
    for job in jobs:
        age = (today-date.fromisoformat(job["posted"])).days
        if not 0 <= age <= max_age or job.get("eligibility") not in ("confirmed", "unknown"):
            continue
        required = {str(s).strip().lower() for s in job["skills"]}
        if not required:
            continue
        matches = known & required
        result.append({"id":job["id"], "title":job["title"], "score":round(100*len(matches)/len(required)),
            "matched":sorted(matches), "gaps":sorted(required-matches), "age_days":age,
            "next_action":"Review posting" if job["eligibility"]=="confirmed" else "Verify work authorization eligibility"})
    return sorted(result, key=lambda row:(-row["score"],row["age_days"],row["id"]))
