# Agent build layer

Four Claude skills for building other agents and tools. A skill is a file of instructions for Claude. Each of these four turns Claude into an agent with one role, and none of them approves its own work. This repository holds a short edition of each skill. My full instructions are not public.

An agent that plans, builds and checks goes easy on its own choices. A mistake in a skill or an instruction then returns in every later run. That is why each role has its own agent: an analyst, a builder, a reviewer and a process coach.

## The workflow

- **Requirements.** The analyst tests whether the request solves the real problem and writes requirements that can be checked. The reviewer checks those requirements first. A human then approves them.
- **Conflicts.** The builder lists where the request clashes with what already exists. The reviewer checks that list and a human approves it. Until then, the builder builds nothing.
- **Build.** The builder changes only what the request names. It then writes a handover note of one page at most.
- **Review.** The reviewer works in a fresh session and has not seen the work being built. It reports what is wrong or missing, and never repairs anything itself.
- **Rework.** The findings go back to the builder, for two rounds at most. The reviewer checks each repair in a fresh session. A human decides on anything that is still open after that, or that returns.
- **Decision.** A human decides whether to use the result.
- **Learning.** The agents record findings, finished tasks and lessons in shared logs. The process coach looks for patterns across tasks and proposes better rules. A human decides whether to change a rule.

### Build layer workflow: the drawing

Each number marks a handover.

![The build layer workflow. The analyst writes requirements, the reviewer checks them and a human approves them. The builder lists conflicts, which the reviewer checks and the human approves, and then builds. The reviewer checks the work in a fresh session. Findings go back to the builder at most twice. A human decides on points that stay open or return, on use of the result and on every rule change. All four agents add lessons to a shared learning memory, and a Python script checks the form of its logs. Five handovers are numbered, with a legend below the workflow. One: a list of requirements from analyst to reviewer and, after a human approves it, to the builder. Two: a list of conflicts from builder to reviewer, and then to the human. Three: a short note of one page at most from builder to reviewer. Four: a list of findings from the reviewer back to the analyst or the builder. Five: the shared logs to the process coach. In the execution layer the handover is an analysis, and in the sales domain it is a shared sheet. Those layers are not in this repository.](docs/build-layer.svg)

The four agents belong to the build layer. The drawing also shows the layers around it: design, execution and the sales domain.

## The handover: the most important part

The handover between agents is a fixed step in the process. Its form adapts to the chain of agents.

By design, the next agent gets the task, the criteria and the essential context. It should be able to continue without losing crucial information or filling its context window: the limited amount of text it can work with at once.

The build layer uses three forms. The numbers match the drawing:

- **A list (1, 2 and 4).** The analyst writes [a list of requirements](.claude/skills/requirements-analyst/SKILL.md#output) for the builder. It holds the problem, the requirements with a check for each, and what already works and has to stay. A human approves this list before the builder starts. The builder's conflicts and the reviewer's findings are lists too.
- **A short note (3).** The builder writes [one page at most](.claude/skills/artifact-builder/SKILL.md#the-handover-note) for a reviewer who has seen nothing else. The note names the task and the criteria. It also says what the builder made, what it left alone and what it doubts. The reviewer checks every claim against the work itself. See [a real handover](example/build/handover.md).
- **A log (5).** The shared logs of findings, tasks and lessons are the handover to the process coach.

Other parts of my system, which are not in this repository, use other forms:

- **An analysis.** One agent analyses a request. A second agent uses that analysis and the source material to write a document.
- **A shared sheet.** Two sales agents work in a sheet with one row per company. The first agent finds companies with a buying signal and passes them on in the layout of the sheet. The second agent compares each company with the profile of the ideal customer. It then adds the companies it does not reject to the sheet, each with a verdict.

I see the lists, the note, the analysis and the sheet at work in real runs, but I have not measured the effect of any form.

## The four skills

| Skill | Question | May not |
|---|---|---|
| [requirements-analyst](.claude/skills/requirements-analyst/SKILL.md) | Is this the right thing to build, and can we check that it worked? | design or build |
| [artifact-builder](.claude/skills/artifact-builder/SKILL.md) | Does this do what the request asks, without breaking anything? | approve its own work |
| [cold-reviewer](.claude/skills/cold-reviewer/SKILL.md) | What is wrong or missing? | repair or suggest wording |
| [process-coach](.claude/skills/process-coach/SKILL.md) | What do several tasks together teach us? | build, or change a rule |

The coach works from the learning memory: three [logs](logs) of findings, tasks and [lessons](logs/lessons.md). All four agents add lessons. The analyst and the builder read them before they start. A Python script, [lint_logs.py](scripts/lint_logs.py), checks the form of the logs, because wrong lines give wrong lessons. I added it after the same mistakes kept coming back in the logs. The logs are empty here; the example has [filled-in logs](example/logs/findings.md).

Four rules carry the design:
- **Measured against what?** The analyst calls a requirement without a measurement a hypothesis.
- **Does it work, or does it only follow the rules?** When the two disagree, what works wins.
- **No advice straight from the analyst or the builder.** The reviewer checks it before the human sees it. If the reviewer and the maker of the advice disagree, a separate agent measures the point. My own evaluation agents for that are not in this repository.
- **The stop rule is factual.** The loop of review and repair ends when the list of findings is empty, when two rework rounds are over or when the same point returns. "We agree" does not end it.

## See a real run

**Start with [the example](example/README.md).** It is one real run on a small script, with a longer edition of these skills. The reviewer rejected the work three times, and a stop rule then ended the loop of review and repair. A Claude session stood in for the human.

## Try it

Clone the repository and open it in Claude Code, which loads project skills from `.claude/skills`.

1. Describe what you want built and run `/requirements-analyst`. The cold-reviewer checks the analyst's advice before you see it. If the analyst cannot start that check, it asks you to open a fresh session.
2. In the analyst's session, approve the list and settle the open choices. Then run `/artifact-builder`. It first reports conflicts, with advice that the cold-reviewer has checked. It builds only after you approve.
3. Open a fresh session and run `/cold-reviewer`.
4. If it says "repair first", go back to `/artifact-builder` with the review, then review again in a fresh session. After two rework rounds, or when the same point returns, you decide what happens.
5. Even when nothing is left to repair, you decide whether to use the result. Tell the reviewer in that same session.

The skills keep their notes and your decisions in a `build/` folder. The skill that records your last decision also completes the logs and moves the notes to `archive/<task>/`. After five tasks, run `/process-coach`.

The skills use the folders `logs/` and `scripts/`, so keep all three together. Git ignores your own `build/` and `archive/` folders, but not the logs. Check the logs before you share them.

## What this is not

- **Not the whole system.** These four agents are a small part of a personal project that I have been building since July 2026. The project now has 40 AI agents, 33 of them designed from scratch. The other seven build on Anthropic's skill-creator and the open-source Superpowers library. None of those seven is in here. [This 46-second demo](https://youtu.be/_-C29tIRonA) shows one of my sales agents, which is not in here either. It uses fictional data and has no sound.
- **Not a technical lock.** The rules are instructions to the model. No code enforces them.
- **Not the full instructions.** My own versions are in Dutch and go further. These are short English editions, prepared with Claude. They show the role, the steps and the limits of each agent, but not my full checklists.

## Who made this

Akram. I work in B2B sales and design agent systems.

You are welcome to read this repository and to run the skills to assess them. There is no open-source licence, so please ask me before you copy or reuse any part of it.
