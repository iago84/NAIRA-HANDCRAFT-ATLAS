# Content model

The Atlas uses a consistent editorial record for every technique. The visible starter catalogue currently lives in `assets/js/catalog.js`; future articles should move to structured JSON records under `data/`.

## Technique record

| Field | Purpose |
|---|---|
| id | Stable, URL-safe identifier |
| category_id | Parent discipline |
| title.es / title.en | Bilingual title |
| summary.es / summary.en | Short explanation |
| difficulty | beginner, intermediate, advanced |
| estimated_time | Honest estimate, where known |
| materials | Materials and quantities |
| tools | Tools and alternatives |
| prerequisites | Prior skills or knowledge |
| steps | Ordered instructions, each with a clear action |
| troubleshooting | Common defects and causes |
| variations | Safe variations and design ideas |
| safety | PPE, ventilation, heat, chemicals, dust and disposal |
| references | Source records with attribution and review date |
| videos | Video URLs, embed permission/status and creator |
| pinterest | Discovery pins/boards, not presumed licences |
| validation | idea, research, reviewed, tested, needs_update |
| last_reviewed | ISO date |
| author | Original author/editor |
| rights | Rights statement for original text and assets |

## Editorial validation states

- **idea:** a topic proposed for research.
- **research:** sources being collected and compared.
- **reviewed:** information checked against reliable sources; no physical test is implied.
- **tested:** the procedure was actually performed and its conditions/results documented.
- **needs_update:** the entry needs review because a source, product or rule changed.

Never label an entry as tested unless someone has recorded the actual test.

## Difficulty guidelines

- beginner: minimal tools, low complexity and manageable risks with normal precautions.
- intermediate: requires control of multiple operations, tools or materials.
- advanced: requires specialist skill, controlled conditions or more complex risk management.

Difficulty is not a safety rating. A beginner-friendly activity may still require strict precautions.

## PDF opportunity mapping

For future NAIRA CONTENT PLATFORM briefs, identify audience, skill level, original value beyond the free Atlas entry, original diagrams/photographs/templates required, bill of materials, cost assumptions, practical validation status, rights clearance, version and review date.

A paid PDF must add coherent value (original patterns, a full project sequence, printable templates, tested recipes or a curated collection), not simply repackage third-party material.