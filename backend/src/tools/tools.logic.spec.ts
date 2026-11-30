import { runDomainTool } from "./tools.logic";

describe("Fountain business logic", () => {
  it("returns a valid result for the demo input", () => {
    const result = runDomainTool("candidate_fit", {experienceYears:4,requiredYears:4,skillsMatchPct:100,interviewScorePct:100});
    expect(result).toBeDefined();
  });

  it("rejects invalid input", () => {
    expect(runDomainTool("candidate_fit",{experienceYears:-1,requiredYears:4,skillsMatchPct:100,interviewScorePct:100})).toThrow();
  });

  it("rejects unknown tool keys", () => {
    expect(() => runDomainTool("unknown_tool", {})).toThrow("Unknown tool.");
  });
});
