<a href="https://blueclause.com"><img src=".github/header.jpg" width="100%" alt="Blueclause contract management skill — comparing a draft against standard terms"></a>

<p align="center">
  <a href="https://blueclause.com"><strong>Blueclause</strong></a> &nbsp;·&nbsp;
  <a href="https://blueclause.com/docs">Docs</a> &nbsp;·&nbsp;
  <a href="skills/contract-management/SKILL.md">Read the skill</a>
</p>

# Contract lifecycle management for your company

Pick a contract file, a directory of agreements or an export from your current system. Get a **searchable contract register**, a list of gaps to resolve and a **90-day action plan** with owners and deadlines.

Starting from scratch? Try one team’s agreements first. Switching systems? Compare the old and new registers before you move reminders. Already have a register? See what changed since last month.

The skill is [one Markdown file](skills/contract-management/SKILL.md). It works from the copies you choose and leaves your files and systems unchanged. You get proposed edits, signing checklists and reminder schedules to apply yourself. No scripts or Blueclause account required.

## Install

```sh
npx skills add blueclause/skills
```

Choose your assistant, such as Claude Code, Codex or Cursor. Start a new session. You can also [read the skill](skills/contract-management/SKILL.md) and copy its instructions into a chat.

## Try it without sharing a contract

> We pay Aster Hosting USD 1,000 per month. Our signed order renews for 12 months after June 30, 2027. Section 7 requires notice by post. A signed amendment says notice must arrive 90 days before term end instead of 60. The monthly price stays the same. Receipt is deemed three days after posting. Morgan needs seven days to review. All periods use calendar days. Is our March 24 reminder early enough?

**Two days late.** The signed amendment moves the decision forward by 30 days. Another USD 12,000 is at stake.

- **March 22** — Morgan starts the seven-day review.
- **March 29** — Last day to post the notice.
- **April 1** — Receipt deadline, 90 days before June 30.

## Put it to work

| Task | Try asking |
| --- | --- |
| Set up a first register | “Use the signed copies in `/Suppliers/2026` as of December 1, 2026. Propose a few types, link orders and amendments, flag duplicates and show me the next 90 days by owner.” |
| Replace a legacy system | “Compare these two exports by ID. Which agreements, costs, access rights or reminders would change or disappear? Tell me what you can’t verify. Keep both systems unchanged.” |
| Add a contract | “Match this order to the register. Use our existing types. Show the source and confidence for each field. Ask me about anything uncertain.” |
| Review a draft | “Compare this draft with our standard terms. Walk me through proposed changes one at a time.” |
| Check a revision | “Compare these two clean copies. We asked for payment 30 days after invoice. Did the wording change the trigger? Flag any other edits.” |
| Prepare to sign | “Compare the signing copy with what we approved. Map the fields to each recipient. Stop before sending.” |
| Run a monthly review | “Compare this month’s register with last month’s. Show changed dates, owners and fees. Which decisions are overdue or due in the next 90 days?” |

For a version check, provide a clean copy of each version and any changes you requested. The skill compares the visible terms directly. Comments, revision history and embedded files are out of scope. Supply each relevant attachment separately.

## Work with your team

[Blueclause](https://blueclause.com) is a [Contract Lifecycle Management (CLM) platform](https://blueclause.com/product/contract-management) for reviewing, signing and tracking contracts together. [Start free](https://blueclause.com/signup) or [connect an existing workspace over MCP](https://blueclause.com/docs/connect-agent). The [Blueclause plugin](https://github.com/blueclause/plugins) bundles the same skill with the connection.

## Versions

Starting with v1.2.0, `metadata.version` in the skill matches its [Git tag](https://github.com/blueclause/skills/tags) without the leading `v`. We use patch releases for corrections, minor releases for new workflows and major releases for incompatible changes. The plugin and directory listings have their own release histories.

Maintainers follow the [release checks](.github/RELEASING.md) before tagging a version.

## License

The skill is [MIT licensed](LICENSE). Blueclause reserves its name, logo and artwork.
