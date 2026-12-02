# AI Meeting Notes

Meeting notes from a transcript. Decisions, owners, and questions are separate lists.

People look this up as `ai meeting notes github` when they want source code they can run, read, and change.

## Features

- A Decision line records a decision.
- Owner: Name assigns a person.
- A Question line stays open.
- A transcript with none of these is rejected.

## Quick start

```bash
python ai_meeting_notes.py
python test_ai_meeting_notes.py
```

## Example

```python
from ai_meeting_notes import notes
print(notes(["Decision: ship Friday", "Owner: Ada", "Question: who tests?"])["owner"])
```

## How it fits together

Mark lines in the transcript, or let a model add those labels first. notes() sorts them.

## Limits

Unlabeled chatter is ignored on purpose so the notes stay short.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
