# Write a Skill, Advanced｜進階寫 Skill

You have a first skill from
[Write Your First Skill](write-your-first-skill.md). This page is how
a skill survives real use: sharper triggers, failure-driven rules,
and knowing when to split or retire it.

## Sharpen the trigger

The `description` decides whether the skill loads at all. Advanced
descriptions name three things:

1. **The task in the user's words.** "Cut a video", "make a webpage" —
   not your internal jargon.
2. **The inputs.** "from raw clips, voice, or AI segments" tells the
   agent this skill fits even when the request is phrased loosely.
3. **The near-miss exclusion.** "Not for horror storytelling" prevents
   the most expensive misfire: the right workflow on the wrong job.

Test it: write five requests that should trigger the skill and five
that should not. If you cannot tell which list a request belongs to,
the description is still vague.

## Rules come from failures, not theory

Every hard rule should trace to a real correction. "Never crop to
reframe" exists because a crop once cut a face. Rules invented in
advance ("always be creative") do nothing; rules born from a mistake
("confirm the exact filename before upload") prevent the next one.

Keep the list short enough to obey. Past about eight hard rules,
merge or demote the rest into steps. A rule the agent cannot remember
mid-task is decoration.

## Structure for long skills

- **Front-load the non-negotiables.** Hard rules before steps — the
  agent reads top-down and early text weighs more.
- **Steps are actions with specs.** Numbers, formats, file naming,
  order. If a step needs judgement, say what good looks like and what
  to report back.
- **Push detail into sibling files.** Templates, checklists and long
  examples live beside `SKILL.md` (`templates/`, `checklist.md`) and
  get referenced by relative path. The main file stays skimmable.
- **Name the ceiling.** If the workflow has a tool limit — segment
  length, resolution, no live preview — the skill must say "state the
  limit before starting", not discover it mid-delivery.

## The correction loop

1. Run the task using only the skill.
2. Every correction you make is a hole. Patch that exact spot — a
   missing input, an ambiguous step, a missing failure mode.
3. Re-run. A skill is finished when a fresh run needs no corrections,
   not when the file looks complete.

Keep a short changelog at the bottom while iterating. When a rule
changes, write what it replaced; old wording has a way of creeping
back from memory.

## Split, merge, or retire

- **Split** when one skill covers two jobs with different inputs —
  "make a webpage" and "sell a digital product" share links but not
  workflow.
- **Merge** when two skills always trigger together and neither makes
  sense alone.
- **Retire** when the task disappears or a tool now does it natively.
  A stale skill that still triggers is worse than no skill: it
  confidently applies yesterday's workflow.

## Keep the public version clean

Most skills should be free and open-source — that is the norm, and
sharing them builds the audience that later buys practical products.
Before publishing a skill, strip private data: real names, account
IDs, personal prompts, unpublished prices. Write the public version
from the workflow, not by deleting lines from the private one; what
you forget to delete is what leaks.

## Next steps

Pick your most-used skill and run the correction loop on it once.
Then read [Verify Before Publish](verify-before-publish.md) — the
checking habit every good skill ends with.

---

Free tutorial from Akit — no paywall on the basics. More free tutorials, prompts and open-source skills: [linktr.ee/akitreads](https://linktr.ee/akitreads)
