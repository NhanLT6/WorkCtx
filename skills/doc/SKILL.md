---
name: doc
description: Use when writing an HTML technical document - a doc for a complex ticket (how today's code works and how the change alters it), a system doc that records how a system works and why (projects or areas without tickets), or an explainer for a technique or concept the user asks about and does not know yet (for example "what is pixel tracking"). Works in any repo. Skip for simple tickets.
---

# Technical document

One self-contained HTML page on Web Awesome, Mermaid and Highlight.js. The look comes from a small block of Web
Awesome token overrides, so there are no handmade components to maintain.

| Situation                                            | Write      |
|------------------------------------------------------|------------|
| Complex ticket: several flows, services or decisions | Ticket doc |
| Reviewing another developer's build of a ticket      | Review doc |
| Recording how a system works and why, no ticket      | System doc |
| User asks about a technique or concept new to them   | Explainer  |
| Simple ticket, one obvious change                    | Nothing    |

1. Pick the place and the name, per "File names" in `rules.md`. Ticket doc: `wiki/tickets/<ID>/doc.html` in a WorkCtx
   repo. System doc: `<system>.html` in the repo's docs folder. Explainer: `<topic>.html` in the docs folder; ask when
   there is none.
2. Gather content from the code, the ticket plan or cited sources. Verify every claim and diagram label.
3. Copy `template.html` from this folder and fill it in. Never write the page from scratch: the template holds the
   theme tokens, layout CSS, diagram drag and zoom, runbook, Copy and saved ticks. Replace `TICKET-ID`, the title,
   the epic line, the summary and `KEY_PREFIX` (a new prefix per doc), then swap every sample for verified content.
   Add CSS only for layout the template lacks, never colors; use a Web Awesome component before writing a new one.
4. A review doc and a system doc start from the same template; only the section order differs. A system doc has no
   ticket ID, impact table or runbook. Follow `rules.md` in this folder: header, headings, color, diagrams, section order, decisions, runbook.
5. Write in the project's doc style. Write dates only when known.
6. Check light and dark, every diagram, and Copy (also when the file is opened from disk). Give the user the path.
7. Ticket doc and system doc: run `python doc2md.py <path to the .html>` from this folder to write the `.md` copy for AI
   readers. Run it again after every change to the HTML.

Keep a ticket doc in step with its plan: when a decision or the code changes, update both. Keep a system doc in step
with the system: when a ticket changes it, update the doc in the same piece of work.
