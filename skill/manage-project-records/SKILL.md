---
name: manage-project-records
description: Create and maintain a project record system for design, architecture, planning, or consulting work. Use when Codex needs to set up a new project archive, record daily project events, track what was received or delivered, capture meeting notes and client confirmations, maintain a running to-do list, organize related files, or generate weekly summaries and stage summaries from ongoing project activity.
---

# Manage Project Records

Keep project memory outside the chat thread. Use this skill to turn daily notes and file activity into a durable project record that survives new conversations.

## Preferences

This public version is intentionally generic.

- Check for an existing project folder before creating a new one.
- Prefer adding a `项目记录` folder inside the existing project folder.
- Adapt local path preferences after installation if needed.

## Workflow

### 1. Create the project scaffold

When a project is new, create a dedicated record folder with:

- `00-项目概览.docx`
- `01-项目大记事.xlsx`
- `02-关键时间线.docx`
- `03-阶段纪要/`
- `04-周报/`
- `05-相关文件索引.docx`
- `06-待办清单.xlsx`
- `07-风险与问题清单.xlsx`
- `_source/` for hidden Markdown and CSV source files

Prefer using the scaffold script:

```powershell
py /path/to/manage-project-records/scripts/create_project_record_scaffold.py `
  --project-name "Sample Project" `
  --output-dir "C:\path\to\project-records" `
  --today "2026-05-27"
```

The script copies templates from `assets/project-scaffold/`, fills basic placeholders, renders Office-friendly outputs into the project-record root, and moves Markdown/CSV sources into a hidden `_source` folder.

### 2. Record daily events

When the user says what happened today, convert it into structured records.

Normalize rough notes first:

- remove obvious repetition
- preserve direct confirmations and quoted requirements
- separate facts from assumptions
- keep dates, owners, and deadlines explicit when present

Capture these event types when applicable:

- `收到资料`
- `提交成果`
- `会议沟通`
- `甲方确认`
- `修改要求`
- `内部讨论`
- `现场/出差`
- `待办跟进`

For each event, update the event log with:

- date
- project
- stage
- event type
- event summary
- source or counterparty
- conclusion
- change request
- next step
- related files
- status
- notes

Prefer the root Office files for review and handoff, and treat `_source` as the automation layer.

Do not wait for perfect phrasing. Extract structure from casual notes.

Also extract these cross-cutting items whenever they appear:

- decisions already made
- open questions
- risks or blocked items
- owner-tagged action items

If a note contains a client confirmation, a deadline, or a change request, mirror it into the timeline or to-do list instead of leaving it only in the event table.

### 3. Keep four views in sync

Do not rely on the event table alone. Maintain:

- the event log for full detail
- the timeline for major milestones
- the to-do list for active work
- the risks and issues list for unresolved problems

Update the timeline only for meaningful milestones such as:

- project start
- first delivery
- key meeting
- client confirmation
- major revision request
- submission or approval

Update the to-do list only for live action items.
Update the risk log only for unresolved problems or decisions that can affect schedule, scope, or delivery quality.

### 4. Summarize by stage and by week

When enough activity accumulates, generate:

- a stage summary in `03-阶段纪要/`
- a weekly summary in `04-周报/`

Use stage summaries to explain the story of a phase. Use weekly summaries to explain recent work, progress, risks, and next steps.

Treat the project record folder as the single local source of truth for:

- what happened
- what was decided
- what still needs action
- what can jeopardize delivery

## Operating Rules

- Default to creating new files instead of overwriting originals.
- Keep project records in a stable location the user can revisit later.
- Prefer project-first organization over date-only organization.
- Treat chat messages, meeting notes, and file movements as evidence for the record.
- If project ownership is ambiguous, place the item in notes or mark it for confirmation instead of guessing silently.
- Never expose secrets while referencing configs or related files.

## Assets

Use `assets/project-scaffold/` as the canonical starting structure for new projects.

## Scripts

- `scripts/create_project_record_scaffold.py` bootstraps a new project record folder.
- `scripts/render_project_record_office.py` renders Office-friendly outputs from the source files.
