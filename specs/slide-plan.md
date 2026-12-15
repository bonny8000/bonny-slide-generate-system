---
id: slide-plan
kind: process
status: stable
---
# Slide plan — what changes for the audience?

Before choosing a layout, ask **「拿掉這一頁，聽眾還能做出同樣的判斷嗎？」** A page can introduce a
question, supply evidence, explain a choice or connect two steps. If it does none of those, merge it,
move useful backup to the appendix or cut it. Preserve a requested page and flag the tradeoff.

## How much to ask

| Request | Response |
|---|---|
| Direct build or a complete brief | Work through 1–3 internally. Reuse answers from the request, sources and prior decisions. Draft 4, review it, then build 5. No routine confirmation stops. |
| 「陪我一步一步想」 or explicit checkpoints | Draft one requested layer at a time. Show its output and the next step in one sentence. Wait for confirmation, especially after the reviewed outline. Revise only the affected layers. |
| Outline, critique, notes or a small edit | Deliver the requested slice. A text outline can use the table below in chat. For an edit, recheck the changed claim, its sources and downstream pages. Skip production machinery until a build is requested. |

Ask **up to three questions per turn**, only about answers that change the story or deliverable.
Prioritize who must do what, how success will be recognized, and where the material will be used.
Propose an observable test when it follows directly from an explicit goal. Mark it as proposed
until accepted. Never assign a stance,
commitment, metric, deadline or constraint to the user. If asked to skip questions, label provisional
choices as assumptions in the plan and handoff. Keep unsupported claims out of slides. If evidence
changes an agreed premise, explain the conflict, propose a revision and identify the affected pages
before proceeding on the new premise.

## 1 · 簡報目標

For a single slide, one outcome, one check and one content goal can fit in a single line.
List each audience in order, including pre-review. Name the decision or understanding **each** group
needs. Write one outcome, explicit exclusions if known and a check someone can perform afterward.
「大家了解」 is vague. 「客服同事能用一筆訂單示範在哪裡下載收據」 gives the last page a job.
For approval, specify the question and what counts as an answer. Record an owner or date only if known.

## 2 · 內容目標

Write a short chain of content goals. For each, state how it advances the outcome.
Choose a sequence using [storytelling](foundations/storytelling.md). Where prior views are known,
start with shared ground and name what the evidence adds or changes. Distinguish direct observations,
reported information and inference in source notes. Keep qualifications visible when they change the
decision. Put optional detail in backup, delivery cues in notes and unrelated material outside the deck.

## 3 · 排版目標

Set the delivery mode for **each** audience. For live presentations, aim for up to three supporting
points and move examples or prompts into speech. Counts in a dataset, axes, steps and table rows
are not separate arguments. For reading or forwarding, make the page intelligible without notes.
For mixed audiences, keep the self-contained core and add optional live cues. Split versions only
when the decisions or disclosure constraints differ. Name a recurring visual if it makes comparison
easier, e.g. the same journey with the current step highlighted. Keep meanings consistent within
one theme. Choose actual components later through [content-map](content-map.md).

## 4 · 每頁重點

Write one sentence per page in the output language, with an English handle where appropriate.
Keep qualifiers and the supporting observation together ([headline checks](foundations/plain-language.md)).
Name the page's job and the material available. Split independent claims and merge repeated ones.
Use only the scaffolding that helps the audience follow the story. Apply the illustration gate below.

Example of a fictional live decision brief. The product team must choose which receipt link to test.
Success means the team names a prototype to test or states what evidence is still missing. Shipping
the change is outside the decision.

| 頁 | 標題 | 對應的內容目標 | 畫面 | 口頭 |
|---|---|---|---|---|
| 1 | 下一輪要測哪個收據下載位置？ | 界定決策 | 訂單清單與訂單詳情兩個選項 | 今天先選測試位置 |
| 2 | 6 個人裡有 4 個人先在訂單清單找收據 | 找出第一個尋找位置 | 示範觀察紀錄，清單 4 個人、詳情 2 個人 | 第一次找的位置跟最後能不能下載是兩件事 |
| 3 | 建議先測試在訂單清單下載收據 | 選擇測試位置 | 清單版要驗證的問題是能否找到下載按鈕 | 這是下一輪要驗證的想法 |
| 4 | 要先測清單版嗎？ | 選擇測試位置 | 選定版本，或列出還缺的資料 | 請團隊說明選擇的理由 |

### One working plan for a build

Extend the existing `illustration-plan.json` beside the deck. Reuse the same IDs through routing
and HTML. The [ten-page case](../examples/case-study/illustration-plan.json) shows the full format.
Older illustration-only files still work with their original validator. Add story fields for a
new build. Never duplicate the rows in a second hand-maintained outline.

- `brief.audiences` lists `who`, `need`, `mode` (`live` or `read`) in stage order. Record `outcome`
  and `success`, a list of { `check`, `at` } pairs. Fill `at` during the outline with the ID of the
  main slide where a reader can answer or act. A mapping does not mean the audience actually succeeded.
- `brief.beats` maps short keys to content goals. Record `nonGoals`, `stance`, `visual` and any
  `assumptions` (list of strings) as applicable. Keep private planning notes out of public slides.
- Each item in `slides` carries `id`, `role`, `beat` (one goal key), `title` (exact primary title),
  `screen` (what a reader sees), `say` (speaker cue or `null` for silent reading), and the existing
  illustration fields. For live use, provide a cue on all pages except silent dividers or backup.
- Use `purpose` for openings, `structure` for navigation, `appendix` for backup. Map them to a goal,
  but cover that goal on a substantive page too. Use `explain` to teach and `ask` to elicit a response.
- An `evidence` page records `source` with provenance and a locator. A `finding` cites same-page
  evidence in `source` or lists earlier evidence/finding IDs in `basedOn`. A `recommendation` must
  cite earlier evidence or findings via `basedOn`. For a standalone one-slide recommendation, include
  visible grounds on the same page and cite `source`. Keep relevant bases and caveats on the page
  even when referring back. If there is no support, ask a question or name a hypothesis.
- Use an `h1` for the primary title or mark its container with `data-story-title` when there are several
  headings or the title is a statement. With neither, the checker looks for the title in the slide text.

### Read the story twice

Run these passes in order on the outline, then again on the final content. The command prints
a reading view. **The agent must make the judgment** and report specific page numbers, gaps,
proposed cuts or repairs, and what remains unresolved. Give a concise summary in direct mode.

| `python scripts/validate_story.py illustration-plan.json --view …` | What to read |
|---|---|
| `titles` · 標題串讀 | Read titles alone. Where does the story skip a premise, repeat itself or reveal an unsupported answer? Can the last substantive page deliver the opening promise? |
| `map` · 逐頁對照 | For each row, say what the audience would lose if it disappeared. Check every success test against actual evidence or an actionable ask. Propose cuts, merges or backup. |
| `reader` · 外行預讀 | Read only titles and visible material without prior project knowledge. Identify the first unexplained term, missing denominator, leap or dependency on speech. Explain it on first use, preferably with a concrete example. Label this as a simulated reading. |

## 5 · 每頁圖文

Expand the same rows into precise copy, data, visual descriptions and speakable cues. Preserve sources
and distinguish quotations from proposed UI. Run the three readings again using the actual pages.
For HTML, pass the slide directory or single deck as the second argument to compare page order, IDs
and titles. Check final visuals and spoken details manually. Reassess illustration decisions if the
material changes. A plan-only request ends at the requested layer.

## Editorial-explainer suitability gate
For purely structural pages record `gate: no` and `reason: structural-page`.
Flag `yes` for explanatory content when a humanized explanation communicates the page better than native cards. The following are
**hard candidates** and default to `yes`: workshop timing/rules; facilitator or human/assistant Q&A;
human-to-agent worked examples; multi-tool workflows where people hand work to an assistant; scattered
viewpoints becoming shared intent; and a **real supplied UI** that benefits from conversational interpretation.
For a hard candidate, flag `no` only when precise data, tables, dense comparisons, code, or evidence
must remain directly inspectable. Record why. A UI-Q&A candidate also records the required real screenshot.

Keep decisions in the same slide records. Every record includes a concrete
`trigger`, boolean `hard_candidate`, `gate`, and `reason`. A hard candidate may use `gate: no` only with an
explicit precision override (`precise-table`, `data`, `code`, `evidence`, or `real-ui-detail`). Every planned
slide must appear; no decision may be omitted. Stage 2 chooses the variant through `content-map.md`.

For ambiguous cases: use `workflow-transform` for system-level people/tool handoffs and `guided-dialogue`
for turn-by-turn prompt/action/approval. If a workflow and a precise table share one source page, split them
into a generated overview slide followed by a native evidence slide.

## Ask for assets
For a build, flag any page whose intention needs a **real asset** — a product screenshot, a logo, a
photo, a data export — and **ask the user to provide it** before building (`foundations/imagery.md`). Name
exactly what you need and why; offer a fallback (skeleton mockup / recolored placeholder, labeled
representative) if they don't have it. Don't fabricate screenshots or precise data.

## Hand-off after the outline review
Each finished row is passed to `content-map.md` (shape → layout + components). The plan also gives the
deck its **pacing** (how layouts chain — see `examples/deck-demo/`).
