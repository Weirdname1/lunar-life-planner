# Lunar Life Planner

`lunar-life-planner` is a Codex skill for creating screenshot-ready HTML life-planning cards inspired by the Chinese lunisolar calendar, solar terms, seasonal rhythm, traditional Chinese colors, and the quiet idea of 留白.

It turns prompts like "今天是小暑后，我最近有点累，帮我做一个温柔但可执行的周计划" into a shareable HTML card with a seasonal theme, a traditional color anchor, practical todos, white-space time, and reflection prompts.

![Xiaoshu weekly planner card](assets/xiaoshu-weekly-card.png)

## What It Generates

- Daily, weekly, and monthly HTML visual cards
- Morning page and evening reflection cards
- Weekly and monthly review cards
- Traditional color anchors with HEX values
- Gentle, practical planning language instead of strict almanac-style claims

## Example Prompt

```text
Use $lunar-life-planner to create a screenshot-ready HTML weekly planner card.
Context: It is after Minor Heat, and I have been tired lately. Make it gentle but actionable.
```

## Skill Structure

```text
lunar-life-planner/
├── SKILL.md
├── agents/
│   └── openai.yaml
└── references/
    ├── html-card-guidelines.md
    ├── output-templates.md
    ├── seasonal-themes.md
    └── traditional-colors.md
```

## Boundaries

This skill uses lunar, solar-term, and seasonal context as life-planning inspiration. It is not a complete Chinese almanac, a deterministic lunar conversion tool, or a fortune-telling system.
