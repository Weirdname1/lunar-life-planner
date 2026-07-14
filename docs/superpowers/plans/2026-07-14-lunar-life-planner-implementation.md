# Lunar Life Planner Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the first version of the `lunar-life-planner` Codex skill in this repository.

**Architecture:** The skill is instruction-first with compact offline references. `SKILL.md` routes Codex through the workflow, while `references/` contains seasonal mappings, curated colors, and output templates.

**Tech Stack:** Markdown skill files, YAML UI metadata, and the system `skill-creator` validation scripts.

## Global Constraints

- Skill name: `lunar-life-planner`.
- First version uses instructions plus offline reference data.
- Default output is Chinese unless the user asks otherwise.
- English equivalents are included for example phrasing, output headings, and test prompts.
- Avoid strict fortune-telling, fate prediction, and hard "宜/忌" claims.
- Do not scrape or bundle proprietary traditional-color website content.

---

### Task 1: Update Design Spec

**Files:**
- Modify: `docs/superpowers/specs/2026-07-14-lunar-life-planner-design.md`

**Interfaces:**
- Consumes: User request for English equivalents.
- Produces: Updated implementation requirements for bilingual examples.

- [ ] Add English equivalents under Example phrasing.
- [ ] Add English equivalents under Output Behavior.
- [ ] Add English equivalents under Example test prompts.
- [ ] Run `rg -n "TBD|TODO|FIXME|\\?\\?" docs/superpowers/specs/2026-07-14-lunar-life-planner-design.md`.

### Task 2: Scaffold Skill

**Files:**
- Create: `lunar-life-planner/SKILL.md`
- Create: `lunar-life-planner/agents/openai.yaml`
- Create: `lunar-life-planner/references/`

**Interfaces:**
- Consumes: Skill name and file structure from the spec.
- Produces: Valid Codex skill folder.

- [ ] Run `python3 /Users/fei/.codex/skills/.system/skill-creator/scripts/init_skill.py lunar-life-planner --path . --resources references --interface display_name="Lunar Life Planner" --interface short_description="Lunar-inspired plans and note templates" --interface default_prompt="Use $lunar-life-planner to create a gentle daily plan with a traditional Chinese color anchor."`
- [ ] Remove or replace generated placeholder content.

### Task 3: Write Skill Instructions And References

**Files:**
- Modify: `lunar-life-planner/SKILL.md`
- Modify: `lunar-life-planner/agents/openai.yaml`
- Create: `lunar-life-planner/references/seasonal-themes.md`
- Create: `lunar-life-planner/references/traditional-colors.md`
- Create: `lunar-life-planner/references/output-templates.md`

**Interfaces:**
- Consumes: The approved design spec.
- Produces: Complete skill content.

- [ ] Write `SKILL.md` with concise trigger description and usage workflow.
- [ ] Write seasonal mappings for seasons, Gregorian months, lunar months, and solar terms.
- [ ] Write a curated 24-color traditional color list with HEX values and planning uses.
- [ ] Write copy-ready daily, weekly, monthly, and reflection templates.
- [ ] Keep references compact and directly linked from `SKILL.md`.

### Task 4: Validate And Commit

**Files:**
- Validate: `lunar-life-planner/`

**Interfaces:**
- Consumes: Generated skill folder.
- Produces: Validated, committed repository state.

- [ ] Run `python3 /Users/fei/.codex/skills/.system/skill-creator/scripts/quick_validate.py lunar-life-planner`.
- [ ] Run `rg -n "TODO|TBD|FIXME|placeholder" lunar-life-planner docs/superpowers`.
- [ ] Review `git diff --stat`.
- [ ] Commit the spec update, implementation plan, and skill files.
