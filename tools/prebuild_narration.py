"""Refresh shipped public prompts with python -m tools.prebuild_narration."""
import asyncio
from pathlib import Path

from backend.engine import NARRATION, NARRATION_EN
from backend.speech import PROFILES, Speech


async def main():
    speech = Speech(Path(__file__).resolve().parents[1] / "backend" / "prompts")
    for profile in PROFILES:
        script = NARRATION_EN if profile.startswith("english") else NARRATION
        prompts = list(script.values())
        if profile == "original":
            # The common dawn paths can play offline for any supported seat.
            prompts.append("昨晚是平安夜。 " + script["discussion"])
            for seat in range(1, 17):
                for phase in ("last_words", "discussion"):
                    prompts.append(f"昨晚 {seat} 號 出局。 " + script[phase])
        results = await speech.warm(prompts, profile, concurrency=2)
        if not all(results):
            raise SystemExit(f"Missing recordings for {profile}. Rerun to resume.")
        print(f"{profile}: {len(results)} recordings", flush=True)


if __name__ == "__main__":
    asyncio.run(main())
