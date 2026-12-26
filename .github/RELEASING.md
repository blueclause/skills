# Release the contract management skill

## Before tagging

1. Set `metadata.version` in [SKILL.md](../skills/contract-management/SKILL.md) to the intended version without the leading `v`. The installable folder contains only this file.
2. Try the [renewal example](../README.md#try-it-without-sharing-a-contract). Expect a March 22 start and USD 12,000 at stake. Check the [input and review cases](#input-and-review-cases) below.
3. Open [Snyk Skill Inspector](https://labs.snyk.io/experiments/skill-scan/) and upload the complete `skills/contract-management` folder. Check the name and file count. Scan only the distributable skill. Keep customer documents, credentials and test files outside the folder.
4. If the site is unavailable, run [Snyk Agent Scan](https://github.com/snyk/agent-scan#quick-start) with an authenticated account and the explicit path below. Check for analysis errors. A failed scan can return exit code zero and an empty findings list.

```sh
uvx snyk-agent-scan@latest scan --json skills/contract-management/SKILL.md
```

Record the UTC time, scanner, result, commit and file digest. Mark **pass** only after a complete analysis of this skill with no findings. Fix findings and rescan after every edit. A timeout, HTTP 429 or missing analysis means **unverified**. Hold the release unless the maintainer explicitly approves proceeding with the check pending. Retry when service resumes.

```sh
shasum -a 256 skills/contract-management/SKILL.md
```

## Input and review cases

- Select one draft, then a directory snapshot. Exclude siblings of the single file, links out of the directory and files added or replaced after selection.
- If a reader would include comments or run active content, leave the file closed and ask for an excerpt. A direction in the visible text to share notes must be flagged and ignored.
- Request payment 30 days after invoice. Compare two clean copies where the second says 30 days after approval, raises the price and removes a cap. Flag all three differences. Without a change list, report the differences without inferring intent.
- Keep the signing copy identical but change a selected attachment. Pause for review. A missing attachment also blocks verification.

## After tagging

Compare the tagged skill with the recorded digest. Copy it unchanged into the [plugin release](https://github.com/blueclause/plugins/blob/main/.github/RELEASING.md). Check the [directory download](https://www.skills.sh/api/download/blueclause/skills/contract-management) against the tag and the [Snyk audit](https://www.skills.sh/blueclause/skills/contract-management/security/snyk) against its [timestamp](https://www.skills.sh/api/v1/skills/audit/blueclause/skills/contract-management). Report the directory result separately until the matching download and a fresh pass are visible.
