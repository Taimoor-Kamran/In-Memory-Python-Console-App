<!--
  SYNC IMPACT REPORT
  ==================
  Version Change: 0.0.0 → 1.0.0 (MAJOR - Initial constitution ratification)

  Modified Principles: N/A (new document)

  Added Sections:
    - Project Overview
    - Scope & Non-Negotiable Constraints
    - Core Principles (7 principles)
    - Workflow Enforcement
    - Reusable Intelligence Commitment
    - Required Deliverables
    - Governance

  Removed Sections: N/A

  Templates Status:
    ✅ plan-template.md - Compatible (Constitution Check section aligns)
    ✅ spec-template.md - Compatible (user stories and requirements align)
    ✅ tasks-template.md - Compatible (phase structure supports SDD workflow)
    ✅ phr-template.prompt.md - Compatible (no changes needed)

  Follow-up TODOs: None
-->

# Evolution of Todo – Phase I In-Memory Python Console App Constitution

## Project Overview

This project implements Phase I of the Hackathon II (Panaversity) challenge: a pure command-line Todo application in Python that stores tasks exclusively in memory.

The application MUST support exactly 5 basic features:

- **Add Task** - Title required, description optional
- **Delete Task** - Remove by ID
- **Update Task** - Modify title/description by ID
- **View Task List** - Formatted display with status indicators
- **Mark as Complete/Incomplete** - Toggle completion status by ID

No persistence, no web interface, no GUI — strictly console-based.

## Scope & Non-Negotiable Constraints

| Constraint | Requirement |
|------------|-------------|
| **Language & Version** | Python 3.13+ |
| **Dependency Management** | UV only |
| **Storage** | In-memory only (global list of dicts). No files, no database, no external persistence. |
| **Libraries** | Python standard library only. No third-party packages. |
| **Interface** | Console/CLI only. Menu-driven or command-based loop with clear prompts. |
| **Features** | Exactly the 5 basic level features. No intermediate or advanced features in Phase I. |
| **Complexity** | Keep implementation simple, deterministic, and demo-friendly (under 90 seconds). |

## Core Principles

### I. Spec-Driven Development (Mandatory)

All development MUST follow the Spec-Kit Plus workflow exactly in this order:

1. `constitution` - Establish project principles
2. `specify` - Create feature specification
3. `clarify` - Resolve ambiguities
4. `plan` - Design implementation approach
5. `tasks` - Generate implementation tasks
6. `implement` - Execute approved tasks
7. `adr` - Document architectural decisions
8. `phr` - Record prompt history

**Rationale**: Ensures traceability, reproducibility, and eliminates ad-hoc coding that cannot be audited.

### II. No Manual Coding

Code MUST be generated only via Claude Code + subagents after approved `/sp.tasks`. Developers MUST refine specs until correct output is produced.

**Rationale**: Maximizes hackathon bonus points for reusable intelligence and ensures full audit trail.

### III. Clean Code Standards

All code MUST adhere to:

- Type hints on all functions and parameters
- Docstrings for modules, classes, and functions
- Meaningful variable and function names
- Comprehensive error handling with user-friendly messages
- Consistent formatting following PEP 8

**Rationale**: Ensures maintainability, readability, and demonstrates professional quality to judges.

### IV. In-Memory Storage Only

The application MUST use in-memory storage exclusively:

- Global `tasks: list[dict]` as the data store
- No file I/O, no database connections, no persistence
- Data resets on application restart

**Rationale**: Phase I constraint from hackathon rules; persistence is Phase II scope.

### V. Console Interface Only

The application MUST operate via console/CLI only:

- Simple `while True` loop with `input()` for commands
- Clear prompts and confirmation messages
- Pretty-printed task list with status indicators
- Graceful error handling for invalid input

**Rationale**: Phase I constraint; web/GUI interfaces are out of scope.

### VI. Modularity & Reusable Intelligence

Development MUST leverage reusable components:

- Custom subagents for separation of concerns (todo-spec-manager, todo-domain-agent, python-cli-agent, hackathon-review-agent)
- Custom skill (hackathon-phase1-todo) for Phase I guidance
- Full documentation in CLAUDE.md

**Rationale**: Maximizes +200 bonus eligibility through documented reusable components.

### VII. Simplicity & YAGNI

The implementation MUST follow YAGNI (You Aren't Gonna Need It) principles:

- No over-engineering or premature abstraction
- No features beyond the 5 required
- Demo-friendly design (under 90 seconds to showcase)
- Start simple, validate, then iterate only if needed

**Rationale**: Hackathon time constraints require focused delivery; complexity hurts score.

## Workflow Enforcement

The `todo-spec-manager` subagent acts as gatekeeper:

- Blocks any step executed out of order
- Ensures all actions are traceable to `specs/` folder
- Requires collaboration with domain, CLI, and review agents before implementation
- Validates spec approval before code generation

All artifacts MUST be stored in appropriate folders:

- `specs/<feature>/` - Specifications, plans, tasks
- `history/prompts/` - Prompt History Records (PHRs)
- `history/adr/` - Architecture Decision Records (ADRs)
- `.specify/memory/` - Constitution and memory artifacts

## Reusable Intelligence Commitment

This project maximizes reusable intelligence through:

| Component | Purpose |
|-----------|---------|
| `todo-spec-manager` | SDD workflow compliance and gating |
| `todo-domain-agent` | Business rules and acceptance criteria |
| `python-cli-agent` | CLI patterns and Python best practices |
| `hackathon-review-agent` | Rubric alignment and scoring optimization |
| `hackathon-phase1-todo` skill | Comprehensive Phase I guidance |

Full documentation available in `CLAUDE.md`.

## Required Deliverables

Public GitHub repository MUST contain:

- [ ] `constitution.md` - This file (`.specify/memory/constitution.md`)
- [ ] `CLAUDE.md` - Subagents and workflow documentation
- [ ] `README.md` - Setup and run instructions
- [ ] `specs/` folder - Full specification history
- [ ] `src/` folder - Clean Python code with `main.py` entry point
- [ ] Working console application demonstrating all 5 features
- [ ] Demo video under 90 seconds

## Governance

This Constitution supersedes all other practices for this project.

**Amendment Process**:

1. Propose change with rationale
2. Run `/sp.adr` to document significant decisions
3. Update constitution version following semantic versioning
4. Propagate changes to dependent templates

**Compliance**:

- All PRs/reviews MUST verify constitution compliance
- Complexity MUST be justified via Complexity Tracking in plan.md
- Use CLAUDE.md for runtime development guidance

**Versioning Policy**:

- MAJOR: Backward-incompatible governance/principle changes
- MINOR: New principle/section added or materially expanded
- PATCH: Clarifications, wording, non-semantic refinements

**Version**: 1.0.0 | **Ratified**: 2025-12-27 | **Last Amended**: 2025-12-27
