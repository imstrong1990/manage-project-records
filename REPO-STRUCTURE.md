# Suggested Repo Structure

```text
manage-project-records-public/
├─ README.md
├─ LICENSE
├─ skill/
│  └─ manage-project-records/
│     ├─ SKILL.md
│     ├─ agents/
│     │  └─ openai.yaml
│     ├─ scripts/
│     │  ├─ create_project_record_scaffold.py
│     │  └─ render_project_record_office.py
│     └─ assets/
│        └─ project-scaffold/
└─ examples/
   └─ sample-project-record/
```

## Notes

- Keep the skill itself clean and focused.
- Put public-facing explanation in the repo root `README.md`, not inside the skill folder.
- Add examples outside the skill folder so the reusable skill stays lightweight.
