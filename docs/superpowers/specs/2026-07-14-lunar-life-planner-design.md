# Lunar Life Planner Skill Design

## Overview

Create a Codex skill named `lunar-life-planner`.

The skill helps users generate day, week, and month plans, plus note and reflection templates, inspired by the Chinese lunisolar calendar, seasonal rhythm, solar terms, and selected traditional Chinese colors.

The first version should feel useful before it feels decorative. It uses a clear planner structure with a gentle tone. Its cultural layer should provide atmosphere, rhythm, color, and prompts, not fortune-telling or hard claims about what users must or must not do.

## Product Positioning

`lunar-life-planner` is a life-planning and aesthetic journaling assistant.

It should generate:

- Daily plans
- Weekly plans
- Monthly plans
- Morning note templates
- Evening reflection templates
- Weekly review templates
- Monthly review templates

It should add:

- A seasonal or lunar-inspired theme
- A traditional Chinese color anchor
- Short keywords for mood and focus
- A small amount of poetic warmth
- Practical, actionable task structure

It should not present itself as:

- A complete Chinese almanac
- A professional calendar conversion tool
- A divination, fortune-telling, or fate-prediction tool
- A source for strict "宜/忌" instructions

## Tone

The output style should use a crisp planner structure with a warm companionable voice.

Preferred tone:

- Clear
- Calm
- Useful
- Lightly poetic
- Modern
- Gentle without being sentimental

Avoid:

- Overly mystical claims
- Heavy classical prose
- Long cultural explanations unless requested
- Generic productivity jargon
- Commands that sound like moral pressure

Example phrasing:

- "今日适合的生活重心"
- "Today's life focus"
- "可以顺手推进的事"
- "Small things to move forward"
- "留白时间"
- "White-space time"
- "晚间收束"
- "Evening wind-down"
- "本周适合整理的线索"
- "Threads worth sorting this week"
- "给明天留一个轻一点的入口"
- "Leave tomorrow a lighter entry point"

## First-Version Scope

Use approach B: instructions plus offline reference data.

The skill should include:

```text
lunar-life-planner/
├── SKILL.md
├── agents/
│   └── openai.yaml
└── references/
    ├── seasonal-themes.md
    ├── traditional-colors.md
    └── output-templates.md
```

### SKILL.md

Describe when the skill triggers and how Codex should use the bundled references.

Trigger contexts should include:

- User asks for a daily, weekly, or monthly plan with lunar, seasonal, solar-term, or traditional Chinese color inspiration
- User asks for a journal, note, reflection, review, or life-planning template with Chinese seasonal aesthetics
- User asks for "今天适合做什么", "本周计划", "月度清单", "晨间页", "晚间复盘", or similar wording in a non-divinatory planning context
- User asks for plans or notes inspired by Chinese traditional colors, lunar calendar, solar terms, or seasonal rhythm

Core instructions:

- Prefer structured, copy-ready output.
- Use user-provided date, lunar date, solar term, location, or context if available.
- If lunar details are missing, use public seasonal context from the Gregorian month and clearly treat it as inspiration.
- Select one main traditional color and optionally two supporting colors.
- Generate practical plan sections before decorative details become too long.
- Avoid hard "宜/忌" claims and replace them with softer planning language.

### references/seasonal-themes.md

Contain compact offline mappings for:

- Four seasons
- Twelve Gregorian months
- Twelve lunar months
- Twenty-four solar terms at a high level

The file should map each period to:

- Seasonal mood
- Life-planning focus
- Suitable task energy
- Reflection prompts
- Color direction

Examples:

- Spring: start, stretch, clean, plant, make room
- Summer: grow, connect, express, protect energy
- Autumn: sort, harvest, edit, conclude
- Winter: rest, archive, restore, prepare

### references/traditional-colors.md

Contain a curated offline color list, not a full color encyclopedia.

Each color should include:

- Chinese color name
- Pinyin or English helper only if useful
- HEX value
- Mood keywords
- Best-fit planning scenes
- Seasonal affinity

The first version should include about 24 to 36 colors. This is enough to give variety while keeping the skill lightweight.

Color selection should favor colors that work well in notes, templates, slides, and digital planning pages.

### references/output-templates.md

Contain reusable output structures for:

- Daily plan
- Weekly plan
- Monthly plan
- Morning page
- Evening reflection
- Weekly review
- Monthly review

Templates should be copy-ready and concise.

Each template should include:

- Theme
- Color anchor
- Focus statement
- Task sections
- Reflection prompts
- Optional note title suggestions

## Data Flow

1. Parse the user request for time range: day, week, month, morning, evening, review, or template.
2. Parse available date context: explicit date, "today", month, lunar date, solar term, or user-provided season.
3. Load only the needed references:
   - `seasonal-themes.md` for seasonal or lunar inspiration
   - `traditional-colors.md` for color selection
   - `output-templates.md` for requested output shape
4. Choose a theme:
   - Use explicit lunar or solar-term context if provided.
   - Otherwise use Gregorian month and season as inspiration.
5. Choose a color:
   - Match the theme and requested content type.
   - Provide color name and HEX.
6. Generate a copy-ready plan or template.
7. Add a short note when lunar information is approximate or inspiration-based.

## Output Behavior

The default output should be in Chinese unless the user asks otherwise. If the user writes in English, asks for bilingual output, or is preparing content for a public GitHub demo, provide English equivalents for headings and key phrases.

For a daily plan, include:

- 今日主题
- Today's theme
- 今日色
- Today's color
- 生活重心
- Life focus
- 今日清单
- Today's list
- 留白时间
- White-space time
- 晚间收束
- Evening wind-down
- 笔记标题 or 笔记模板
- Note title or note template

For a weekly plan, include:

- 本周主题
- Weekly theme
- 本周色
- Weekly color
- 三个重点
- Three priorities
- 分区清单
- Sectioned task list
- 留白安排
- White-space arrangement
- 周末复盘
- Weekend review

For a monthly plan, include:

- 本月主题
- Monthly theme
- 本月色
- Monthly color
- 月度关键词
- Monthly keywords
- 四周节奏
- Four-week rhythm
- 月度清单
- Monthly list
- 月末复盘
- Month-end review

For note templates, include:

- Title
- Color anchor
- Short opening prompt
- Structured sections
- Closing reflection

## Error Handling And Boundaries

If the user asks for exact lunar conversion and no local script exists:

- Ask for the lunar date if exactness matters, or
- State that the skill can produce a seasonal inspiration version from the Gregorian date.

If the user asks for fortune-telling, fate prediction, or strict auspicious/inauspicious judgments:

- Reframe into planning energy, reflection, and low-risk suggestions.

If the user asks for medical, legal, financial, or other high-stakes decisions:

- Do not imply the date or color can determine the decision.
- Offer a planner or reflection template only.

If the user provides personal constraints such as workload, mood, health, or deadline:

- Prioritize those constraints over the seasonal theme.

## Originality Notes

The skill should avoid copying a specific traditional-color website or almanac product.

It may use general cultural concepts such as solar terms, lunar months, seasonal rhythm, and traditional color names, but the distinct product expression is:

- Modern life planning
- Copy-ready note and review templates
- Traditional color as an aesthetic anchor
- Lunar and seasonal context as a soft planning lens
- Gentle "留白" sensibility

The first version should not scrape or bundle proprietary website content.

## Validation

Validate the skill by checking:

- `SKILL.md` frontmatter uses only `name` and `description`.
- The skill name is lowercase hyphen-case.
- References are compact and directly linked from `SKILL.md`.
- No placeholder text remains.
- Daily, weekly, monthly, and reflection prompts produce distinct outputs.
- Outputs are actionable, not merely poetic.
- Outputs avoid strict fortune-telling language.

Example test prompts:

- "用 lunar-life-planner 帮我生成今天的日计划。"
- "Use lunar-life-planner to generate today's daily plan."
- "我想做一个本周计划，带一点农历和中国传统色的感觉。"
- "Create a weekly plan with a light lunar-calendar and traditional Chinese color feeling."
- "帮我生成七月的月度清单和月末复盘模板。"
- "Generate a July monthly list and month-end review template."
- "今天是小暑后，我想要一个晚间复盘模板。"
- "It is after Minor Heat; I want an evening reflection template."
- "我最近很累，帮我做一个温柔但可执行的周计划。"
- "I have been tired lately. Help me make a gentle but actionable weekly plan."

## Open Decisions

The first implementation should choose the final curated color list.

Potential future versions can add:

- A deterministic date conversion script
- More complete solar-term handling
- Export formats for Markdown, Notion, Obsidian, or calendar apps
- Optional visual assets or page theme prompts
- User-customized color preferences
