"""Test every configured Engine role with llm_ping (test T1)."""

from .common import llm_ping, load_settings, usage_snapshot


def main():
    settings = load_settings()
    jobs = [("DIRECTOR", None), ("STAGE", None), ("AVATAR", None), ("COACH", None)]
    jobs.extend(("CAST", model.strip()) for model in settings.get("MODELS_CAST", "").split(",") if model.strip())
    failed = False
    for role, model in jobs:
        result = llm_ping(role, settings, explicit_model=model)
        failed = failed or not result["works"]
        print(
            f"{role}: model={result['model']}, seconds={result['seconds']}, "
            f"works={result['works']}, thinking={result['thinking']}, "
            f"reasoning_text={result['reasoning_text']}"
            + (f", error={result.get('error')}" if result.get("error") else ""),
            flush=True,
        )
    totals = usage_snapshot()
    print(f"TOTALS: calls={totals['calls']}, prompt_tokens={totals['prompt_tokens']}, "
          f"completion_tokens={totals['completion_tokens']}")
    raise SystemExit(1 if failed or not jobs else 0)


if __name__ == "__main__":
    main()
