# Working with the agent: a one-page guide for the owner

You are the product owner. The agent (Claude Code) is the engineer. You decide what to build and when it ships; the agent decides how, does the work, and checks it. You do not need to know code to do this well.

## 1. What you control
- **What and why:** the goal (for example "help me pass Security+ first time").
- **When something ships:** the agent never merges, deploys or touches outside services without your say-so.
- **Anything that costs money or touches an account:** Cloudflare, API keys, paid plans.

## 2. A good prompt has five parts
1. **Goal:** the outcome you want, and why.
2. **Scope:** which area to touch, and what is off limits.
3. **Done when:** how you both know it is finished (for example "tests green, PR open").
4. **Limits:** no new dependencies, no deploys, no external services unless you say so.
5. **Report:** length and format ("5 lines", "only problems").

Example: *Add 40 Security+ questions on objectives 4.3 and 5.5. Only touch content-src/security-plus. Done when the build passes and the full tests are green. Don't merge. Report in 5 lines.*

## 3. If you are unsure how to direct the agent
Use these lines as they are:
- *Before you start, ask me up to 3 questions that would change what you build.*
- *Give me a 5-line plan and the main risk. Do not change anything until I say go.*
- *Recommend one option and tell me why in one line.*
- *What could go wrong? How do I test this myself, step by step? What did you skip or not check?*

Starter prompt for anything new:
*I'm new to this. My goal is [goal]. Ask me what you need to know, give me a short plan, and wait for my OK before changing anything. Explain in plain words and tell me how I can check your work myself.*

## 4. Say what "continue" means
One-word prompts ("continue", "open pr") make the agent guess. Add one line: *continue with CCNA, don't merge*. And say what done means.

## 5. Save credits and context
- **One task per session.** Start a fresh session for each new feature or content round; the repo keeps the memory (`PROGRESS.md`, `CLAUDE.md`, git).
- **Compact or restart before the session gets heavy** (above about 70 to 80 percent).
- **Do not ask the agent to watch things.** CI and deploys send notifications; repeated "any updates?" costs more than it gives.
- **Ask for short reports and failures only,** not full logs.
- **Batch your decisions:** "merge when CI is green, then verify the deploy" in one message.
- **Use cheaper models for easy jobs** (formatting, renames) if your tool lets you choose.

## 6. Safety rails to keep on
- Everything is in git, so any change can be undone.
- Tests run before every deploy (the Pages workflow runs them first).
- Ask the agent to get your OK before merging, deploying, deleting or spending money.
- **Never share a password or paste a secret in chat.** For a service like Cloudflare, create a limited token and give it through a secure form. An email address is not access.

## 7. Your most valuable jobs (the agent cannot do these)
- **Use the app** on your own phone, offline, and say what is annoying, slow or wrong.
- **Make a backup** (Settings, Backup) before relying on new versions.
- **Flag questions that look wrong.** The questions are AI-written and not expert-reviewed; your eyes are the review.
- **Take a vendor's official practice test** and enter the score in the readiness check. It is the one outside measure of our question bank.
- **Decide** what matters next.

## 8. Quick cheat sheet
| You want | Say |
|---|---|
| A change | Goal, scope, done-when, limits, report |
| To understand | "Explain in plain words, one example" |
| To stay safe | "Plan first, wait for my OK" |
| To save credits | "Short report, no logs, don't poll" |
| To stop surprises | "Don't merge or deploy unless I say" |
