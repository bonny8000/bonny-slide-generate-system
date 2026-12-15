# Case study deck — source content & slide plan

A 10-slide bilingual (繁中 + English) UX case-study deck, generated through the full pipeline
(`slide-plan` → `content-map` → build → screenshot → self-critique) and used as the test harness for the
v9.6 system improvements. Theme: **light-periwinkle**. All slides self-contained (tokens + base.css inlined).

**Topic:** 校園語言交換 App — 讓語言交換聚會不再讓人卻步 (a campus language-exchange app: lowering the
barrier to the first conversation).

| # | Intention (the job) | Layout / components | base.css used |
|---|---|---|---|
| 01 | Open the deck | cover (centered head) | headline/eyebrow/sub/meta |
| 02 | Set the map | agenda — **`.slide.top`** single column + descriptions | head + custom list |
| 03 | Explain the situation with data | numbered-rows ×3 + charts | numrow · linechart · barchart · donut |
| 04 | Anchor in real users | persona-cards ×2 | card · qbubble · chipcloud · hbars |
| 05 | Contrast problem → solution | problem-solution (muted vs accent-soft panels) | grid12 + custom panels |
| 06 | Compare options | comparison-table — **`.slide.top`** | ctable (focus column) |
| 07 | Land the insight | statement/callout (centered pause) | callout |
| 08 | Show what we built | feature-rows (headline + 3) | feature-rows + monochrome SVG icons |
| 09 | Prove impact | results: KPI before/after + 2 metrics | kpibars · delta · metric |
| 10 | Summarize & close | conclusion: 3 takeaways + callout band | cards.three · callout |

## Story review of the original ten pages

The [working plan](illustration-plan.json) follows the original HTML. The live audience and pre-read
are hypothetical, as are the sample data. These are proposed editorial changes to the historical
example. The existing pages remain useful for testing both the structural checks and their limits.

| Reading | What the original hides | Suggested revision |
|---|---|---|
| 標題串讀 | 第 6 頁的「第一步」到第 7 頁才說清楚 | 第 6 頁直接寫「學生在見面前就能知道有哪些共同話題」 |
| 逐頁對照 | 第 2 頁的議程能幫現場聽眾定位，卻無法回答任一成功標準 | 短版可省略第 2 頁，把時間留給第 4 頁的人物和第 8 頁的功能對照 |
| 外行預讀 | 第 7 頁寫「焦慮就會大幅下降」，訪談沒有量出下降幅度 | 改成待驗證的問題「見面前先知道能聊什麼，會比較敢開口嗎？」 |
| 外行預讀 | 第 9 頁的「轉換」需要解釋，只有講者備註提到因果限制 | 標題改為「上線三個月後，報名者開口交談的比例從 41% 提高到 83%」，圖說補上「前後比較無法分辨各功能的影響」 |

Repeat the three readings after applying edits. A green structure check alone would have missed
the unsupported claim on page 7.

## What this deck taught the system (v9.6)
1. **Thin header-led slides floated** with an empty band above the title (02, 06). → added **`.slide.top`**
   (pin header to top) + a rule in `layout-balance.md`. Empty *top* reads worse than empty *bottom*.
2. **Shadows were too strong** on device mockups. → added subtle **`--shadow-card` / `--shadow-pop`** tokens
   + an elevation rule; softened the `as-is-to-be` example.
3. **Leaning on existing `base.css` components** (ctable, numrow, kpibars, feature-rows, hbars…) makes most
   slides robust and self-contained with little custom CSS — the reliable path for generation.

> Validation: every page was rendered headlessly (Edge `--headless --screenshot`) at 1920×1080 and reviewed
> visually, per `foundations/self-critique.md` — not signed off on structural checks alone.
