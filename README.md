# Blueclause Skills

Check when a contract needs a decision or what changed between two drafts. These [Agent Skills](https://agentskills.io/home) work with text and files you give your agent. No Blueclause account, API key or MCP connection is required.

| Skill | What it checks | Download |
| --- | --- | --- |
| [Contract renewal check](skills/contract-renewal-check/SKILL.md) | When notice is due, when your team needs to decide and whether an existing reminder is too late. | [ZIP](https://github.com/blueclause/skills/raw/refs/heads/main/downloads/contract-renewal-check.zip) |
| [Compare contract versions](skills/compare-contract-versions/SKILL.md) | Which requested edits made it into a returned draft, what else changed and whether a signing copy matches the agreed text. | [ZIP](https://github.com/blueclause/skills/raw/refs/heads/main/downloads/compare-contract-versions.zip) |

## Install

### Codex, Claude Code and Cursor

From your project directory, use the [skills CLI](https://skills.sh/docs/cli) to choose the skills and clients you want.

```sh
npx skills add blueclause/skills
```

To select both skills for all three clients in the current project, run this instead.

```sh
npx skills add blueclause/skills --skill '*' --agent codex claude-code cursor
```

For a manual install, copy the folder for each skill, including its `SKILL.md`, into the project directory below. Codex and Cursor can share one copy.

| Client | Project directory |
| --- | --- |
| [OpenAI Codex](https://learn.chatgpt.com/docs/build-skills) and [Cursor](https://cursor.com/docs/context/skills) | `.agents/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` |

### ChatGPT and Claude

Download the individual ZIP from the table above. Each archive contains one skill folder with its instructions.

- In [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude), open Skills and upload the individual ZIP.
- In [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt), if your workspace offers **Skills → Add → Upload from your computer**, use that option. If the picker asks for a folder, extract the ZIP first. If you have the skill editor instead, copy the name, description and instructions from the linked skill.

## Try it with fictional terms

**Is the reminder too late?**

> Check this renewal as of March 1, 2027. Order §2 says the term ends on June 30, 2027 and requires 30 calendar days’ notice by email. Signed amendment A §1 changes that to 90 calendar days for this term. The supplier must receive the email by the deadline. We need 14 days to decide. Our reminder is May 17. When should we act?

The supplier needs the email by **April 1**. The team needs a decision by **March 18**. The reminder falls 46 days after the notice deadline.

**Did the clean copy include our changes?**

> Compare the version we sent with the clean copy. We only asked for a liability cap. Our proposal said “§5.1 Liability is capped at twelve months of fees. §6 Give 30 days’ notice.” The clean copy says “§5.1 Liability is capped at twelve months of fees. §5.2 The cap does not apply to a breach of this agreement. §6 Give 90 days’ notice.” What still needs attention?

The cap appears in both versions, but the new exception in **§5.2** changes its scope. The increase from 30 to 90 days in **§6** was outside the request.

## Using real documents

The skills are instructions for your agent. They contain no executable code. Your agent handles the files, so only share documents you have permission to process. If your client cannot read Word revisions or scanned pages, provide the relevant passages or an accessible export. Verify dates and wording against the signed documents before acting.

If you already use [Blueclause](https://blueclause.com), the renewal skill can also check an authorized workspace. [Connect your agent](https://blueclause.com/docs/connect-agent), select the workspace and explicitly choose **Read only**. The skill leaves records and reminders unchanged.

> In my selected Blueclause workspace, find notice deadlines next month, including agreements that renew later. Show the source of each date and flag anything you can't verify.

## Maintaining the downloads

Edit the instructions in `skills/<name>/SKILL.md`, then run `python3 scripts/package.py` to rebuild the ZIPs. Each download contains only its skill folder and instructions.
