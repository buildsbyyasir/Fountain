import pytest
from app.domain import run_tool, run_analytics


def test_fountain_primary_tool():
    result = run_tool("candidate_fit", {"experienceYears":4,"requiredYears":4,"skillsMatchPct":90,"interviewScorePct":85})
    assert isinstance(result, dict)
    assert result


def test_unknown_tool_is_rejected():
    with pytest.raises(ValueError):
        run_tool("unknown-tool", {})


def test_unknown_analytics_is_rejected():
    with pytest.raises(ValueError):
        run_analytics("unknown-action", {})


def test_project_analytics():
    result = run_analytics("resume-text-analysis", {"text":"Python developer with React, SQL and project management experience.","skills":["Python","React","SQL","AWS"]})
    assert result["matchedSkillCount"] >= 2


def test_resume_parser_txt_upload():
    from fastapi.testclient import TestClient
    from app.main import app
    response = TestClient(app).post("/api/v1/resumes/parse", files={"file": ("resume.txt", b"Python developer with React and SQL", "text/plain")})
    assert response.status_code == 200
    assert response.json()["analysis"]["matchedSkillCount"] >= 2
