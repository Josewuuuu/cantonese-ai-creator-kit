# Write Your First Skill｜點樣寫一個 Skill

A skill is a Markdown file that teaches an AI agent how to do one job your way — every time, without re-explaining. Template: [`example-skill/SKILL.md`](example-skill/SKILL.md).

## What a skill actually is

Not code. A playbook. When a request matches the skill's description, the agent loads the file and follows it. Good skills capture the things you would otherwise correct every single time: format, order, hard rules, failure modes.

## Anatomy

```markdown
---
name: my-first-skill
description: One sentence — what it does, when to use it.
---

# My First Skill

## When to use this
## Inputs you need first
## Steps
## Hard rules
## Output format
## Common failures
```

**The frontmatter is the trigger.** `name` is a short kebab-case id. `description` is what the agent reads to decide whether this skill applies — write it as "use when…", name the task plainly, and mention the near-miss case it should *not* fire on.

## Writing each section

**When to use this** — one or two sentences, plus the exclusion. "Use for book-summary videos. Not for horror storytelling." Exclusions prevent the most annoying misfires.

**Inputs** — list what the agent must have before starting, and what to do when something is missing. The single most valuable line in most skills: *"If X is missing, ask — never guess."*

**Steps** — numbered, concrete, in order. Name real files, tools, and formats. "Edit the video" is useless; "1920×1080, square image centered, blurred darkened side fill, no crop" is a skill.

**Hard rules** — the never-break list. Keep it short. Write instructions, not wishes: "Never upload subtitles by asking the user" beats "subtitles are important".

**Output format** — the deliverable shape. File naming, sections, length limits. If the format is unusual, paste a small example.

**Common failures** — this is where experience lives. Every time the agent gets something wrong and you correct it, that correction becomes a line here: failure → how to spot it → how to fix it. A skill with no failure section is a first draft.

## The writing loop

1. Do the task once, manually or with the agent, and note every decision you made.
2. Write the skill from those notes.
3. Run the task again with only the skill as guidance. Wherever you still have to correct the agent, the skill has a hole — patch that exact spot.
4. Repeat until a fresh run needs no corrections. That is a finished skill.

## Naming and filing

One folder per skill, `SKILL.md` inside, kebab-case folder name matching the frontmatter `name`. Templates and checklists the skill needs go in the same folder (`templates/`, `checklist.md`) and get referenced by relative path.

## Common mistakes

- Description too vague ("helps with videos") → never triggers, or triggers for everything.
- Steps written as goals instead of actions → agent improvises the how, differently each time.
- Twenty hard rules → none of them land. Five.
- Private data baked in (real names, account IDs, personal prompts) → cannot share or sell the skill. Keep a public version clean.

## Next steps

Write one skill for a task you repeat weekly. Then read [Prompt to Video](prompt-to-video.md) for a worked example of a creative workflow worth turning into a skill.

---

Free tutorial from Akit. Want a ready-made skill instead of writing your own?
[AI Portrait Consistency Skill — US$2.99](https://www.creem.io/product/prod_7cSm36tGRDNhXA7YKy9IWr) ·
[Cantonese AI Creator Kit — US$2.99](https://www.creem.io/product/prod_e0ngzsENacv6OwUjf5PyW) ·
All links: [linktr.ee/akitreads](https://linktr.ee/akitreads)
