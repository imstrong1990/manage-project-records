# Manage Project Records

A Codex skill for teams and solo practitioners who need durable project memory outside a single chat thread.

This skill helps convert daily notes, meetings, file activity, client confirmations, revision requests, risks, and weekly progress into a structured local project record system.

## What It Solves

Many project workflows leave important facts scattered across:

- chat threads
- meeting notes
- PowerPoint decks
- PDFs and drawings
- spreadsheets
- ad hoc folders

That makes it hard to answer simple questions later:

- What did we receive?
- What did we send?
- What did the client confirm?
- What still needs action?
- What changed last week?
- What risks are still open?

This skill creates a lightweight local project archive so those answers stay traceable.

## Best Fit

This skill is especially useful for:

- architecture projects
- planning and consulting work
- design delivery workflows
- owner or client communication tracking
- project archive and handoff preparation
- weekly work reporting

## Core Capabilities

- Create a project record scaffold inside an existing project folder
- Maintain a running event log
- Track key milestones and project timeline events
- Maintain a to-do list
- Maintain a risks and issues list
- Produce stage summaries
- Produce weekly summaries
- Generate Office-friendly Word and Excel files

## Default Record Structure

The public version creates Office-facing files at the project-record root and keeps automation sources in a hidden `_source` folder.

Visible files:

- `00-项目概览.docx`
- `01-项目大记事.xlsx`
- `02-关键时间线.docx`
- `03-阶段纪要/`
- `04-周报/`
- `05-相关文件索引.docx`
- `06-待办清单.xlsx`
- `07-风险与问题清单.xlsx`

Automation layer:

- `_source/`

## Example Workflow

1. Create a project record scaffold inside an existing project folder.
2. Tell Codex what happened today in natural language.
3. Let Codex turn that into structured records.
4. Keep timeline, to-do items, and risks in sync.
5. Generate weekly summaries and stage summaries when needed.

## Example Prompts

```text
Use $manage-project-records to create a record system for this new project.
```

```text
Help me record today's project updates: what we received, what we sent, what was confirmed, what needs revision, and what still needs action.
```

```text
Generate a weekly summary for this project from the current project-record folder.
```

## Installation

Copy the skill folder into your Codex skills directory:

- Windows: `%USERPROFILE%\.codex\skills\manage-project-records`

Restart Codex if the skill is not discovered automatically.

## Repository Layout

```text
manage-project-records-github-share/
├─ README.md
├─ LICENSE
├─ .gitignore
├─ skill/
│  └─ manage-project-records/
└─ examples/
```

## Main Files

- `skill/manage-project-records/SKILL.md`
- `skill/manage-project-records/agents/openai.yaml`
- `skill/manage-project-records/scripts/create_project_record_scaffold.py`
- `skill/manage-project-records/scripts/render_project_record_office.py`
- `skill/manage-project-records/assets/project-scaffold/`

## Customization

This public package is intentionally generic.

If your local workflow has special rules, such as a preferred drive, naming system, or project-folder convention, adapt the preference block in `SKILL.md` after installation.

## Included Extras

- Publishing checklist
- Suggested repository structure
- Sample example materials
- Direct-download zip package

## Status

This skill has been validated locally and tested to generate Office-friendly project record files.
