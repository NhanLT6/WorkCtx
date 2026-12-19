# Doc rules

Structure and headings carry understanding. Color only marks what needs attention.

## Stack and theme

- Web Awesome for components, Mermaid for diagrams, Highlight.js for code (lighter than Prism). Pin every CDN version.
- Change the look only through Web Awesome tokens, kept in the first `<style>` block: fonts, surface, border and text
  colors, for light and dark.
- Theme: Shoelace (`wa-theme-shoelace`) under the token block. Matter is a Pro theme, not on the public CDN. The dark
  surfaces sit a step lighter than Shoelace's near black, for easier text contrast.
- Fonts: Space Grotesk for headings, IBM Plex Sans for body, JetBrains Mono for code. Body text 16px.
- Content is left-aligned next to the Contents panel, not centered.
- Mermaid reads every color from the tokens through the template's `tok()`. A source can name a token in braces:
  `linkStyle 0 stroke:{--wa-color-brand-border-loud}`.
- Draw Mermaid after `document.fonts.ready`; labels are measured at render time.
- Render each diagram with `mermaid.render` and its own id. `mermaid.run` restarts its ids, and a redraw then fails with
  "Syntax error".
- If `wa-copy-button` fails when the file is opened from disk, fall back to a hidden textarea and
  `document.execCommand("copy")`.

## Header

- Ticket doc h1: `{ticket ID} {ticket title}`, ID in brand color, then a smaller quiet line inside the h1:
  `Epic {epic ID} {epic title}`. Leave out the epic line when there is none.
- Explainer h1: the topic name, with an optional smaller line for the context it relates to.
- System doc h1: the system name, with an optional smaller line for the product or area it belongs to. No ID badge.
- Under the h1, one or two sentences: what the ticket changes and why, what the technique is for, or what the system
  does and the one rule that shapes it.
- The page title block has no badges, legend, source or revision line, or second title. Sources and revisions go in
  the footer.

## Navigation and theme switch

- The page is a `wa-page`. Its sticky header holds the Contents button (left, only below 1100px), the doc title
  (always the same, it does not follow the scroll), and the theme button (right): a moon or sun icon, no text. No stepper, progress bar or table of
  contents inside the content.
- Contents is the `navigation` slot, built in script from the h2 and h3 headings, so it never needs editing. At 1100px
  and wider it is a left panel; below that it collapses into a drawer opened by the Contents button, like a phone menu.
  The section being read is highlighted in the menu; choosing an entry closes the drawer.
- Light or dark follows the device until the reader picks one; the pick is kept. That button is the only theme control.

## File names

- Ticket doc: `doc.html` in the ticket folder, next to `plan.md`. A second doc for the same ticket is
  `doc-<topic>.html`.
- Explainer: `<topic>.html` in the docs folder, topic in lowercase kebab-case (`pixel-tracking.html`).
- System doc: `<system>.html` in the docs folder, lowercase kebab-case (`leaf-wallet.html`). One page per system; it
  is updated in place, never copied per change.
- Never `technical-document.html`, `index.html`, `map-*.html` or a name with a date or version.
- `KEY_PREFIX` in the script is `doc-<ticket ID, system or topic>-`, so two docs in one browser never share ticks or
  views.

## Headings and spacing

- h2: section number + the area it covers, as a short noun phrase ("Test journey"). No tagline or eyebrow.
- h3: only to split a section, label only ("Today", "After ABC-123"). No badge repeating the label.
- No horizontal dividers. Spacing and headings separate sections.
- Every title makes sense alone. "Dashboard" or "Q7 Design" does not; "Local test setup" does.
- No decoration without meaning (numbered circles, gradients, icons outside diagrams). It reads as generated.
- No manual line break or hyphen inside a heading.
- Every reference to another spot on the page (Rule 2, Q1, finding 3) is a link to an `id` on that spot, so a click
  scrolls there. The template outlines the target. Label the link with what it points to ("Rule 2", not "2").

## Color and badges

- Red: blocked or error only. Amber: warning. Green: pass. Brand: new or changed. Neutral: everything else.
- A flow end, a removed path, a settled item or a count is neutral. Red reads as "something is wrong".
- A legend badge sits right next to the diagram it explains, never in the header.
- "New or changed step" goes only beside a chart that uses the `changed` class.
- Use `wa-badge` as it comes. Restyling its parts draws a badge inside a badge.

## Diagrams

### Icons in diagram nodes

Icons say who or what does a step, so a reader can scan a chart by actor. Font Awesome Free, written in the label as
`fa:fa-user <b>First line</b>`.

| Step done by                 | Icon          |
|------------------------------|---------------|
| A person: admin, Finance, user | `fa-user`     |
| A background or scheduled job | `fa-clock`    |
| An email or notification sent | `fa-envelope` |
| An external system: Xero, HubSpot, a bank | `fa-plug` |
| Data saved or changed in the database | `fa-database` |
| Work put on a queue, waiting for a service | `fa-inbox` |
| A file produced or downloaded: bank file, CSV export | `fa-file-arrow-down` |

- Use icons only when a chart mixes at least two of these actors. A chart with one actor gets none.
- One icon per node, before the bold first line. The same icon always means the same actor across the page.
- No icon on a decision, a plain state, a date or a flow end. Status stays with color, never with an icon.
- Show the legend once, as a quiet line above the first chart that uses icons, listing only the icons the page uses.
- The last three rows suit behind-the-scenes charts, for example to show that data is saved before an email is sent.
- A step whose actor is unknown gets no icon rather than a guess.

### Drawing rules


- Sources sit in `<script type="text/plain" class="mm">`, never in `<pre>`: the HTML parser turns `<br/>` into real
  tags and the labels run together.
- No hex colors in a source. Use the node classes (`changed`, `block`, `warn`, `ok`, `end1` for where a flow stops) or
  a token in braces.
- Hint, not a rule: for condition logic, a decision spine reads well. The happy path runs down, each failure exits to
  its own result, and the message for each result sits right below the chart. A scenario matrix with lettered
  messages reads worse.
- One full-width diagram beats two small ones side by side. A before and after state change fits in one chart: the
  removed edge dashed grey, the new edge brand.
- Before and after flows: plain steps keep a neutral fill and grey border. New or changed steps use the `changed`
  class (brand fill, 2px loud border), with a "New or changed step" badge beside the heading.
- Bold the first line of each node label.
- Notes under a diagram are visible cards (`dl.notes`), not an accordion.
- Check every label against the code or the source. Keep labels short and check none is clipped after render.
- A diagram can be dragged, zoomed with Ctrl + wheel, and has + / - / Reset buttons. Say nothing about this on the page.
- It opens at a readable scale: fit to the frame when that keeps the text at 70% or more, otherwise 85%, starting from
  the top-left. Never enlarged past natural size.
- The reader's view is saved per diagram as scale plus the drawing point at the frame center, so it survives a redraw
  and a different page width. A redraw happens on a theme change and when the page width changes.
- Check a saved view before using it. A view saved in an older shape gives NaN, and `svg-pan-zoom` throws "The provided
  float value is non-finite".
- `svg-pan-zoom` resets the view inside `destroy()` and fires its callbacks. Clear the instance before destroying it
  and ignore callbacks that arrive without one, or every redraw overwrites the saved view with the default.
- A diagram inside a closed `wa-details` has no width; set up drag and zoom when it opens.

## Visible or collapsed

A doc is read many times. What a reader needs on every read stays visible; the rest folds away so the page opens
short.

- Visible: the summary, the moving parts, the main flows with their diagrams and notes, the rules that decide
  behavior, the decision lines, open questions.
- Collapsed (`wa-details`): reference a reader looks up only when needed, such as full column lists, endpoint and code
  maps, worked examples, edge cases, costs and limits, the options compared for a decision, runbooks.
- The summary of a `wa-details` names what is inside ("Columns of all six tables"), so a reader knows whether to open
  it. Never "More" or "Details".
- A section whose content is all reference keeps its heading visible, with the reference collapsed under one or two
  lines that say what the section is for. A heading never sits alone over nothing.
- When unsure, ask: would a reader who knows the system skip this on a normal read? Then collapse it.

## Section order

Ticket doc, which explains how today's code works and how the change alters it:

1. Current flow: the journey today, then how the system processes it behind the scenes.
2. Flow after the change, then the new logic (for example check results and their messages, or a rule with a table of
   worked examples).
3. Impact on the current flow: one table (`table.plain.wide`), one row per affected area with Area, Today, Change and
   Notes columns, short cells. Add a chart or before and after only for an area that needs it. Do not bundle
   unrelated areas.
4. Testing: one collapsed runbook with setup steps and QA cases together (rules in "Runbook").
5. Decisions, kept as history, then any open questions.
6. A hidden to-do block (see "To-do block").

There is no terms section: define a term in one sentence where it first appears in 1 to 3, with the class, table or
enum name. The reader of 1 and 2 needs the definition there, not in a tag at the end.

The reader's priority is sections 1 and 2: how things work today and what changes. Sections 3 to 5 are read when
needed, so keep them short.

Ticket doc for reviewing another developer's build:

1. Flow today, as in a ticket doc.
2. What the ticket asks: the final AC with the decisions from Jira comments folded in, one row per rule with Today and
   Ticket asks columns. A reader must not need to open Jira.
3. The build compared with the AC: one row per rule with Matches, Differs or Ask PO, then the findings. Describe the
   build in detail only where it differs from the AC.
4. Open questions and decisions.
5. Local test setup, runbook and QA cases.

Leave out commit lists, commit hashes and code line numbers; cite a path and a method name. The revision checked goes in
the footer.

System doc, which records how a system works and why it is built that way. It suits a project or area without
tickets, or a reference that outlives the tickets that built it. It describes the system as built or as decided, not
a change, so it has no impact table, runbook or QA cases; a change to the system gets its own ticket doc.

1. Overview: what the system does, one diagram of the moving parts, the rule that shapes it.
2. How it works: one h3 per main flow, each with a diagram and visible notes. Edge cases and failure handling of a
   flow sit collapsed under it.
3. Rules: the limits and business rules that decide behavior, in one visible table. Worked examples collapsed.
4. Data: one visible line per table or store with what it is for; columns and data rules collapsed.
5. Interfaces and code: endpoints, events and the code map, collapsed under a one-line purpose.
6. Operations: environments, cost and limits, monitoring, collapsed. Leave the section out when there is nothing.
7. Decisions: visible decision lines as history, each with what was chosen and why in one line. The options compared
   for each decision sit in one collapsed block below the list, one entry per decision, linked from the line. Then
   open questions.
8. A hidden to-do block for work not yet built, as in a ticket doc.

Write it in present tense for what is built and for what is decided but not built yet; mark the second with a neutral
"Not built yet" badge next to its heading, and remove the badge in the update that ships it.

Explainer:

1. What it is: summary and one diagram of the moving parts.
2. How it works: step flow, with notes on each step.
3. Variants or options, compared in a table.
4. Where it appears in the current codebase, when relevant and verified.
5. Limits and pitfalls.
6. Terms.
7. Sources: links the explanation is based on.

Small patterns the template has: old text and new text side by side (`.notif`), the changed part of a URL marked
inside it (`.link-sample` with `<mark>`), and a value worked out from the test values shown inline (`data-show`).

Both: keep core explanation visible. Collapse (`wa-details`) only optional long material such as a runbook, with a
summary that says what is inside. After a restructure, remove references that no longer point anywhere.

## Questions and decisions (ticket doc and system doc)

- While questions are open, list them under "Open questions", ready to ask the PO.
- A spot in a diagram that depends on an open question can carry its number (`Q1`) in the label, so the doubt shows in
  the flow. Remove it in the same update that settles the question.
- Once settled, drop the questions and keep a Decisions list: what was chosen, when (if known), why. Same content as
  the plan.
- A question still open during coding stays listed until it is settled.
- Decisions have their own section, in order, as a history. They do not repeat the QA cases.
- Each decision line carries its key (`D1`) in the `time` slot; an open question carries `Q1`. A line without a key
  spans the full width, but keyed lines are easier to link to.
- System doc: a decision that is reversed stays in the list, struck through, with a new line that replaces it and
  links back.

## To-do block (ticket doc)

- Work left for the developer sits in a `<section hidden>` at the end, with no h2 or h3 (headings would enter Contents).
- The reader does not see it, but `doc2md.py` still writes it to `doc.md`, so an AI can read it.
- Delete an item when it is done; delete the block when all are done.

## Markdown copy

`doc2md.py` in this folder writes `doc.md` next to `doc.html` for AI readers: `python doc2md.py path/to/doc.html`.
It keeps Mermaid and timeline sources and drops the page script. Never edit `doc.md` by hand; regenerate it after
every change to `doc.html`.

## Runbook (ticket doc)

- One test values bar at the top. Every link and query in the steps uses those values.
- Order steps by what the tester does, not by diagram letter: one action per step, and the check right after the action
  that causes it.
- Steps sit in one container, separated by thin lines, with a key chip on the left (step number or diagram letter).
- Each step has aligned labeled rows: Do, Open (link), Expect, SQL. Leave out rows a step does not need.
- Code blocks have Copy, links also Open. A ticked step fades: grey chip, struck title.
- Collapsed by default, for example "Runbook: test today's flow locally, step by step with SQL".
- QA cases are steps in the same runbook, not a separate section. Setup steps use keys S1, S2; cases use T1, T2. A
  case quotes the exact text the tester should see, so nothing points back to another section.

## Audience and content

- Written for developers. No QA or reader-mode toggle; other readers skip the code.
- Ticket QA cases follow the plan's Verification list.
- Write each step, note or recipe as short as it would be in a preview: one line per step, only what is needed to do or
  understand it. Do not grow a one-line point into a paragraph.
- A QA case that needs a recipe gets a numbered list linked from the case, the last line the expected result.
