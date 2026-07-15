# Output Templates

Use these as structures, not rigid forms. Keep generated content concise and copy-ready.

Default to the HTML visual card template. Use Markdown templates only when the user explicitly asks for Markdown or plain text.

## HTML Visual Card

Create one complete `.html` file. Replace bracketed text with real content and remove comments before final delivery.

```html
<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>[card title]</title>
  <style>
    :root {
      --accent: [HEX];
      --accent-soft: [soft HEX];
      --ink: #263238;
      --muted: #66706A;
      --paper: #FBF8F0;
      --line: rgba(38, 50, 56, 0.14);
    }

    * {
      box-sizing: border-box;
    }

    body {
      margin: 0;
      min-height: 100vh;
      display: grid;
      place-items: center;
      padding: 24px;
      background: #ECE7DC;
      color: var(--ink);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans SC", "PingFang SC", sans-serif;
    }

    .planner-card {
      width: 1080px;
      min-height: 1350px;
      max-width: min(100%, 1080px);
      background: var(--paper);
      border: 1px solid var(--line);
      padding: 72px;
      display: flex;
      flex-direction: column;
      gap: 34px;
    }

    .eyebrow {
      color: var(--muted);
      font-size: 28px;
      letter-spacing: 0;
    }

    h1 {
      margin: 0;
      font-size: 64px;
      line-height: 1.12;
      letter-spacing: 0;
    }

    .theme {
      padding-left: 24px;
      border-left: 8px solid var(--accent);
      font-size: 30px;
      line-height: 1.6;
      color: var(--muted);
    }

    .color-row {
      display: flex;
      align-items: center;
      gap: 18px;
      font-size: 30px;
    }

    .swatch {
      width: 76px;
      height: 76px;
      border-radius: 50%;
      background: var(--accent);
      border: 1px solid var(--line);
      flex: 0 0 auto;
    }

    section {
      border-top: 1px solid var(--line);
      padding-top: 24px;
    }

    h2 {
      margin: 0 0 18px;
      font-size: 34px;
      line-height: 1.25;
      letter-spacing: 0;
    }

    ul {
      margin: 0;
      padding-left: 1.2em;
      font-size: 30px;
      line-height: 1.65;
    }

    .note {
      margin-top: auto;
      color: var(--muted);
      font-size: 24px;
      line-height: 1.5;
    }

    @media (max-width: 760px) {
      body {
        padding: 12px;
      }

      .planner-card {
        min-height: auto;
        padding: 34px;
        gap: 24px;
      }

      h1 {
        font-size: 40px;
      }

      .eyebrow,
      .theme,
      .color-row,
      ul {
        font-size: 20px;
      }

      h2 {
        font-size: 24px;
      }
    }
  </style>
</head>
<body>
  <main class="planner-card">
    <div class="eyebrow">[date or period] · [solar term or seasonal context]</div>
    <h1>[theme title]</h1>
    <p class="theme">[one sentence life focus]</p>

    <div class="color-row">
      <span class="swatch" aria-hidden="true"></span>
      <strong>[color name]</strong>
      <span>[HEX] · [color mood]</span>
    </div>

    <section>
      <h2>[Todo heading]</h2>
      <ul>
        <li>[must-do item]</li>
        <li>[small move-forward item]</li>
        <li>[can-wait item]</li>
      </ul>
    </section>

    <section>
      <h2>留白时间 / White-Space Time</h2>
      <ul>
        <li>[rest or buffer block]</li>
      </ul>
    </section>

    <section>
      <h2>[Reflection heading]</h2>
      <ul>
        <li>[reflection prompt]</li>
        <li>[reflection prompt]</li>
        <li>[reflection prompt]</li>
      </ul>
    </section>

    <p class="note">[brief footer note about seasonal/lunar inspiration]</p>
  </main>
</body>
</html>
```

## Daily Plan

```markdown
## 今日主题 / Today's Theme
[seasonal or lunar-inspired theme]

## 今日色 / Today's Color
[color name] #[HEX] - [one-line mood]

## 生活重心 / Life Focus
[one practical sentence]

## 今日清单 / Today's List
- 必做 / Must do:
- 顺手推进 / Small things to move forward:
- 可以推迟 / Can wait:

## 留白时间 / White-Space Time
- [one low-pressure rest or buffer block]

## 晚间收束 / Evening Wind-Down
- 今天完成了:
- 今天可以放下:
- 明天只先开始:

## 笔记标题 / Note Title
[short title]
```

## Weekly Plan

```markdown
## 本周主题 / Weekly Theme
[theme]

## 本周色 / Weekly Color
[color name] #[HEX] - [mood]

## 三个重点 / Three Priorities
1. [priority]
2. [priority]
3. [priority]

## 分区清单 / Sectioned Task List
- 工作/学习:
- 生活维护:
- 关系与沟通:
- 身体与恢复:

## 留白安排 / White-Space Arrangement
- 本周保留:
- 本周减少:

## 周末复盘 / Weekend Review
- 哪件事值得保留?
- 哪个承诺可以变轻?
- 下周的一个入口是什么?
```

## Monthly Plan

```markdown
## 本月主题 / Monthly Theme
[theme]

## 本月色 / Monthly Color
[color name] #[HEX] - [mood]

## 月度关键词 / Monthly Keywords
[3-5 keywords]

## 四周节奏 / Four-Week Rhythm
- 第 1 周: [start/clear/setup]
- 第 2 周: [build/continue]
- 第 3 周: [focus/edit]
- 第 4 周: [close/review/restore]

## 月度清单 / Monthly List
- 重要推进:
- 生活维护:
- 想学习/想体验:
- 可以舍弃:

## 月末复盘 / Month-End Review
- 这个月真正完成了什么?
- 哪个节奏最适合我?
- 下个月我想少一点什么?
```

## Morning Page

```markdown
## 晨间页 / Morning Page

今日色 / Today's color: [color name] #[HEX]

今天先不用急着装满。先写下:

- 我醒来时最真实的状态:
- 今天最重要的一件小事:
- 我可以给自己留出的空白:
- 如果只能完成一件事，那会是:
```

## Evening Reflection

```markdown
## 晚间复盘 / Evening Reflection

今日色 / Today's color: [color name] #[HEX]

- 今天我完成了:
- 今天让我消耗的是:
- 今天值得留下的是:
- 我可以放下的是:
- 明天的第一个轻动作:
```

## Weekly Review

```markdown
## 周总结 / Weekly Review

本周色 / Weekly color: [color name] #[HEX]

- 本周最有重量的完成:
- 本周最需要感谢自己的地方:
- 本周反复出现的线索:
- 下周应该减少:
- 下周只先开始:
```

## Monthly Review

```markdown
## 月总结 / Monthly Review

本月色 / Monthly color: [color name] #[HEX]

- 这个月留下的三个证据:
- 我真正投入过的事:
- 我不想继续背着的事:
- 一个值得保存的句子:
- 下个月的关键词:
```
