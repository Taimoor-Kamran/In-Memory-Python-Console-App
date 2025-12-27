---
id: 001
title: Initial Constitution Ratification
stage: constitution
date: 2025-12-27
surface: agent
model: claude-opus-4-5-20251101
feature: none
branch: main
user: taimoor
command: /sp.constitution
labels: [constitution, hackathon, phase1, governance]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - N/A
---

## Prompt

# Project Constitution

**Project Name:** Evolution of Todo – Phase I In-Memory Python Console App
**Hackathon:** Hackathon II (Panaversity)
**Date:** December 27, 2025
**Version:** 1.0

## 1. Project Overview

This project implements Phase I of the Hackathon II challenge: a pure command-line Todo application in Python that stores tasks exclusively in memory.

The application must support exactly the 5 basic features:
- Add Task (title required, description optional)
- Delete Task (by ID)
- Update Task (title/description by ID)
- View Task List (formatted with status indicators)
- Mark as Complete/Incomplete (toggle by ID)

No persistence, no web interface, no GUI — strictly console-based.

## 2. Scope & Non-Negotiable Constraints

- **Language & Version:** Python 3.13+
- **Dependency Management:** UV only
- **Storage:** In-memory only (e.g., global list of dicts). No files, no database, no external persistence.
- **Libraries:** Python standard library only. No third-party packages beyond what's required for UV setup.
- **Interface:** Console/CLI only. Menu-driven or command-based loop with clear prompts.
- **Features:** Exactly the 5 basic level features listed above. No intermediate or advanced features in Phase I.
- **No Over-Engineering:** Keep implementation simple, deterministic, and demo-friendly (under 90 seconds).

## 3. Core Principles & Rules

- **Spec-Driven Development (Mandatory):** All development follows Spec-Kit Plus workflow exactly
- **No Manual Coding:** Code is generated only via Claude Code + subagents after approved /sp.tasks
- **Clean Code Standards:** Type hints, docstrings, meaningful names, error handling, PEP 8
- **Modularity & Reusable Intelligence:** Use custom subagents and skills

## 4. Workflow Enforcement

- todo-spec-manager subagent acts as gatekeeper
- All artifacts stored in appropriate folders (specs/, history/)

## 5. Reusable Intelligence Commitment

- Specialized subagents (todo-spec-manager, todo-domain-agent, python-cli-agent, hackathon-review-agent)
- Custom skill hackathon-phase1-todo for Phase I guidance
- Full documentation in CLAUDE.md

## 6. Required Deliverables

- Public GitHub repository with constitution, CLAUDE.md, README.md, specs/, src/
- Working console application demonstrating all 5 features
- Demo video under 90 seconds

## 7. Approval

This Constitution is approved and serves as the governing document for all project decisions.

Signed (via spec-driven process): December 27, 2025

## Response snapshot

Created constitution v1.0.0 at `.specify/memory/constitution.md` with:
- 7 Core Principles (Spec-Driven Development, No Manual Coding, Clean Code Standards, In-Memory Storage Only, Console Interface Only, Modularity & Reusable Intelligence, Simplicity & YAGNI)
- Scope & Non-Negotiable Constraints table
- Workflow Enforcement section
- Reusable Intelligence Commitment table
- Required Deliverables checklist
- Governance section with amendment process and versioning policy

All templates validated as compatible. No follow-up TODOs.

## Outcome

- ✅ Impact: Constitution ratified as governing document for Phase I Todo app
- 🧪 Tests: N/A (governance document)
- 📁 Files: .specify/memory/constitution.md created
- 🔁 Next prompts: /sp.specify for first feature (recommend: list-tasks or add-task)
- 🧠 Reflection: Clear constraints and principles established; ready for feature specification

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS - All placeholders filled, version correct, dates ISO format
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A - Constitution complete
