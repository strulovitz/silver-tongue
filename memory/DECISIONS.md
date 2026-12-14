# DECISIONS

Deviations from the Bible approved by Nir, with the reason.

None yet.

2026-12-14: Nir approved trying practical prompt or retry-instruction changes directly, without an architect hand-off, when he explicitly requests the change. The builder must explain any genuine catastrophic risk instead of silently refusing. This does not authorize autonomous prompt rewrites without Nir's direction. First requested change: when a model exceeds a word limit, retry with a safety margin (13 words for a 14-word limit) instead of merely repeating the maximum.
