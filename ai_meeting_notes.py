"""Split a transcript into decisions, an owner, and questions."""
from __future__ import annotations

def notes(lines: list[str]) -> dict:
    decisions, questions, owner = [], [], ""
    for raw in lines:
        line = raw.strip()
        lower = line.lower()
        if lower.startswith("decision:"):
            decisions.append(line.split(":", 1)[1].strip())
        elif lower.startswith("question:"):
            questions.append(line.split(":", 1)[1].strip())
        elif lower.startswith("owner:"):
            owner = line.split(":", 1)[1].strip()
    if not decisions or not owner or not questions:
        raise ValueError("decision, owner, and question required")
    return {"decisions": decisions, "owner": owner, "questions": questions}

def main() -> None:
    print(notes(["Decision: ship Friday", "Owner: Ada", "Question: who tests?"]))

if __name__ == "__main__":
    main()
