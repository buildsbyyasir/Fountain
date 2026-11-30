import { resolveAction } from "./workflow";
describe("workflow actions", () => {
  it("maps valid actions to a status", () => { expect(resolveAction(Object.keys({"screen": "screening", "schedule_interview": "interview", "make_offer": "offer", "hire": "hired", "reject": "rejected"})[0])).toBe(Object.values({"screen": "screening", "schedule_interview": "interview", "make_offer": "offer", "hire": "hired", "reject": "rejected"})[0]); });
  it("rejects unsupported actions", () => { expect(() => resolveAction("not-a-real-action")).toThrow("Unsupported workflow action"); });
});
