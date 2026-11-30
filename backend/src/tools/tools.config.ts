export const tools = [
  {
    "key": "candidate_fit",
    "name": "Candidate fit score",
    "description": "Estimate fit from experience, skills overlap, and interview assessment.",
    "fields": [
      {
        "key": "experienceYears",
        "label": "Candidate experience (years)",
        "type": "number",
        "default": 3
      },
      {
        "key": "requiredYears",
        "label": "Required experience (years)",
        "type": "number",
        "default": 4
      },
      {
        "key": "skillsMatchPct",
        "label": "Skills match (%)",
        "type": "number",
        "default": 82
      },
      {
        "key": "interviewScorePct",
        "label": "Interview score (%)",
        "type": "number",
        "default": 88
      }
    ]
  }
] as const;
