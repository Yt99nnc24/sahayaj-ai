# Presentation archive

This folder preserves the 12-slide planning deck made for Pirates of Web's IEEE Day 2026 pitch. It is an editable draft, not a statement that the current application matches every slide.

- [Editable PowerPoint](SAHAYAJ_AI_Rubric_Aligned.pptx)
- [Original presenter notes](presenter-notes.md)
- [Judging criteria and evidence](judging-map.md)
- [Screenshot capture plan](capture-plan.md)

## Read before presenting

The deck selected MySQL as a future direction. The repository implementation still imports `sqlite3` and uses SQLite-specific schema and queries in [backend.py](../../backend.py). Changing `SAHAYAJ_DATABASE` does not enable MySQL. Describe MySQL as a migration target until the implementation changes and passes verification.

The current code includes selectable-PDF extraction, source-linked findings, clinician review gates, and a local assistant. The older deck describes several of these as planned. Consult [ARCHITECTURE.md](../../ARCHITECTURE.md), [OFFLINE_AI.md](../../OFFLINE_AI.md) and the code before revising feature status. Local code presence does not prove a successful live demonstration or clinical validity.

Slide 10 contains two intentional screenshot placeholders. Slides 4–6 contain concept interfaces. Replace placeholders with captures from a tested, synthetic session and keep the concept labels wherever concept art remains.

## Handoff

1. Decide which build will be demonstrated and record its commit SHA.
2. Reconcile database, assistant and extraction claims with that build.
3. Add genuine screenshots and rehearse the complete role-switching flow.
4. Time the talk and demo together to fit 5–7 minutes.
5. Keep an editable copy before exporting a final event version.

No patient records, runtime databases, `.env` files, invitation codes or API credentials belong in this archive.
