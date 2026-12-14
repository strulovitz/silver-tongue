# DECISIONS

Deviations from the Bible approved by Nir, with the reason.

None yet.

2026-12-14: Nir approved trying practical prompt or retry-instruction changes directly, without an architect hand-off, when he explicitly requests the change. The builder must explain any genuine catastrophic risk instead of silently refusing. This does not authorize autonomous prompt rewrites without Nir's direction. First requested change: when a model exceeds a word limit, retry with a safety margin (13 words for a 14-word limit) instead of merely repeating the maximum.

2026-12-14: Nir accepted Claude Fable's CHEAP HAND-OFFS amendment and instructed the builder to apply it always. His complete answer is saved verbatim in memory/handoffs/2026-12-14-cheap-handoffs-answer.md. The oversized day-one Engine hand-off was discarded without being sent. Comic hand-offs are capped at 12,000 characters, side-dish follow-ups at 5,000, and architect hand-offs at 30,000. No hand-off may contain the Bible or a whole Part of it.

2026-12-14: Nir instructed the builder to report back to Fable about the tuned Engine run. This is an approved architect use. Because all round-two transcripts exceed Fable's own 30,000-character cap, the report-back contains the untrimmed worst round-two run (r2_v3), its lessons and Coach report, 10 moments, all per-speaker results, and the whole ghost prompt. It does not claim to contain every round-two transcript.

2026-12-14 night: Nir decided to work tomorrow with GPT-6.3 Astra as architect instead of Claude Fable, and DeepSeek V4.1 Flash as builder instead of Kimi K3.1 Pro. This is a workflow decision only; the Engine's chosen models and settings do not change. Nir wants affordable hand-offs and no oversized prompts.
