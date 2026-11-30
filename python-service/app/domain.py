from typing import Any

def run_tool(tool: str, data: dict[str, Any]) -> dict[str, Any]:
    if tool != "candidate_fit": raise ValueError("Unknown tool.")
    exp = _num(data,"experienceYears"); required = max(1,_num(data,"requiredYears"))
    skills = min(100,_num(data,"skillsMatchPct")); interview = min(100,_num(data,"interviewScorePct"))
    fit = min(1,exp/required)*100
    score = round(fit*.30 + skills*.45 + interview*.25)
    return {"score":score,"recommendation":"Strong shortlist" if score>=82 else "Review with hiring team" if score>=65 else "Needs further screening","breakdown":{"experienceFit":round(fit),"skillsMatch":skills,"interviewScore":interview}}

def _num(data:dict,key:str)->float:
    try: value=float(data[key])
    except (KeyError,TypeError,ValueError): raise ValueError(f"{key} must be a valid number.")
    if value < 0: raise ValueError(f"{key} must be non-negative.")
    return value

def run_analytics(action:str,data:dict[str,Any])->dict[str,Any]:
    if action!="resume-text-analysis": raise ValueError("Unknown analytics action.")
    text=str(data.get("text") or "").strip()
    if not text: raise ValueError("Resume text is required.")
    words=text.split(); lower=text.lower()
    skills=data.get("skills") or ["python","javascript","typescript","react","sql","leadership","communication","project management"]
    found=sorted({str(s) for s in skills if str(s).lower() in lower})
    return {"wordCount":len(words),"matchedSkills":found,"matchedSkillCount":len(found),"emailDetected":bool(__import__("re").search(r"[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}",text,__import__("re").I)),"reviewNote":"Automated extraction can miss context; a recruiter must review the original resume."}
