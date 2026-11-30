# Fountain domain tool

Candidate fit score: Estimate fit from experience, skills overlap, and interview assessment.

Endpoint: `POST /api/tools/execute` with `{"tool": "candidate_fit", "input": {"experienceYears": 3, "requiredYears": 4, "skillsMatchPct": 82, "interviewScorePct": 88}}`. Authenticated workspace token required.
