export const transitions: Record<string, string> = {
  "screen": "screening",
  "schedule_interview": "interview",
  "make_offer": "offer",
  "hire": "hired",
  "reject": "rejected"
};
export function resolveAction(action: string): string {
  const next = transitions[action];
  if (!next) throw new Error(`Unsupported workflow action: ${action}`);
  return next;
}
