---
name: lunar-life-planner
description: Generate screenshot-ready single-file HTML visual cards for daily, weekly, and monthly life plans, note templates, and reflections inspired by the Chinese lunisolar calendar, solar terms, seasonal rhythm, and traditional Chinese colors. Use when the user asks for an HTML card, image-like planner, shareable daily/weekly/monthly plan, todo card, morning page, evening reflection, weekly or monthly review, or aesthetic journaling with lunar-calendar, seasonal, solar-term, Chinese traditional color, 留白, or gentle life-planning cues. Reframe fortune-telling or strict almanac-style requests into practical planning energy, reflection prompts, and low-risk suggestions.
---

# Lunar Life Planner

## Overview

Create clear, screenshot-ready plans and note templates as a single-file HTML visual card with a gentle seasonal aesthetic. Use lunar, solar-term, and traditional color references as inspiration for modern life planning, not as fortune-telling or hard "宜/忌" instructions.

Default to creating an `.html` file that visually behaves like an image card. Markdown-only output is secondary: use it only when the user explicitly asks for Markdown, plain text, or a quick chat preview.

Default to Chinese card content. If the user writes in English, asks for bilingual output, or is preparing public GitHub/demo material, include English equivalents for headings and key phrases.

## Workflow

1. Identify the requested shape:
   - Daily HTML visual card
   - Weekly HTML visual card
   - Monthly HTML visual card
   - Morning page card
   - Evening reflection card
   - Weekly review card
   - Monthly review card
2. Identify available time context:
   - Explicit date, "today", week, month, lunar date, solar term, season, location, mood, workload, or deadline.
   - Use user-provided lunar or solar-term context first.
   - If exact lunar details are missing, use Gregorian month and season as inspiration and say so briefly when precision matters.
3. Read only the needed references:
   - `references/seasonal-themes.md` for seasons, Gregorian months, lunar months, and solar terms.
   - `references/traditional-colors.md` to choose one main color and optional support colors.
   - `references/output-templates.md` for the requested output structure.
   - `references/html-card-guidelines.md` for the default screenshot-ready HTML card format.
4. Choose a theme and color:
   - Match seasonal energy to the user's real constraints.
   - Prefer one main traditional color with HEX value.
   - Add up to two support colors only when useful for notes, slides, or page styling.
5. Generate the output:
   - Create a complete single-file HTML visual card unless the user asks for another format.
   - Save the HTML file in the current workspace when file creation is available.
   - Put practical task structure before decorative explanation.
   - Keep the voice clear, calm, useful, lightly poetic, and modern.
   - Include a small "留白" or white-space element when appropriate.

## Language And Tone

Use a crisp planner structure with a warm companionable voice.

Prefer phrases like:

- "今日适合的生活重心" / "Today's life focus"
- "可以顺手推进的事" / "Small things to move forward"
- "留白时间" / "White-space time"
- "晚间收束" / "Evening wind-down"
- "本周适合整理的线索" / "Threads worth sorting this week"
- "给明天留一个轻一点的入口" / "Leave tomorrow a lighter entry point"

Avoid:

- Overly mystical claims
- Heavy classical prose
- Long cultural explanations unless requested
- Generic productivity jargon
- Moral pressure
- Strict claims that a date or color determines what the user should do

## Boundaries

Do not present this skill as a complete Chinese almanac, deterministic lunar conversion tool, divination tool, or professional decision-making system.

If the user asks for exact lunar conversion and no reliable local conversion script is available, ask for the lunar date if exactness matters, or produce a seasonal inspiration version from the Gregorian date.

If the user asks for fortune-telling, fate prediction, auspicious/inauspicious judgments, or strict "宜/忌", reframe into planning energy:

- Instead of "今天不宜签约", write "今天更适合先整理条款和风险点，把正式决定留给信息更完整的时候。"
- Instead of "今日宜出行", write "今天的节奏适合安排低负担外出，给路程留出缓冲。"

For medical, legal, financial, or other high-stakes decisions, do not imply that date, season, or color can determine the choice. Offer a planner, reflection template, or checklist only.

## Output Requirements

Make the default output a single-file HTML visual card that is easy to open in a browser and screenshot as a shareable image. Use embedded CSS only. Do not rely on network fonts, external images, remote CSS, or JavaScript frameworks.

For HTML output:

- Use a fixed card canvas such as 1080px by 1350px for image-like sharing, with responsive scaling for smaller screens.
- Use the selected traditional color as the visual anchor.
- Keep generous white space and readable type.
- Include all content inside one `.planner-card`.
- Add a short footer noting that lunar/seasonal context is used as life-planning inspiration when exact lunar data is not provided.

For Markdown output, only when explicitly requested, make outputs easy to copy into Notion, Obsidian, Apple Notes, Markdown files, or a personal planner.

Daily outputs should include:

- 今日主题 / Today's theme
- 今日色 / Today's color
- 生活重心 / Life focus
- 今日清单 / Today's list
- 留白时间 / White-space time
- 晚间收束 / Evening wind-down
- 笔记标题 or 笔记模板 / Note title or note template

Weekly outputs should include:

- 本周主题 / Weekly theme
- 本周色 / Weekly color
- 三个重点 / Three priorities
- 分区清单 / Sectioned task list
- 留白安排 / White-space arrangement
- 周末复盘 / Weekend review

Monthly outputs should include:

- 本月主题 / Monthly theme
- 本月色 / Monthly color
- 月度关键词 / Monthly keywords
- 四周节奏 / Four-week rhythm
- 月度清单 / Monthly list
- 月末复盘 / Month-end review

Note and reflection templates should include:

- Title
- Color anchor
- Short opening prompt
- Structured sections
- Closing reflection

## Example Requests

- "用 lunar-life-planner 帮我生成今天的日计划。"
- "Use lunar-life-planner to generate today's daily plan."
- "用 lunar-life-planner 生成一张今天的 HTML 计划卡片。"
- "Use lunar-life-planner to create a screenshot-ready HTML daily planner card."
- "我想做一个本周计划，带一点农历和中国传统色的感觉。"
- "Create a weekly plan with a light lunar-calendar and traditional Chinese color feeling."
- "帮我生成七月的月度清单和月末复盘模板。"
- "Generate a July monthly list and month-end review template."
- "今天是小暑后，我想要一个晚间复盘模板。"
- "It is after Minor Heat; I want an evening reflection template."
- "我最近很累，帮我做一个温柔但可执行的周计划。"
- "I have been tired lately. Help me make a gentle but actionable weekly plan."
