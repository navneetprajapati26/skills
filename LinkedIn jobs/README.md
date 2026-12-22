# LinkedIn Jobs

Use [this skill](SKILL.md) to organize a job search in Google Sheets. Start with a list of openings, a target employer or a search by role and location. The assistant checks your tracker and LinkedIn history to avoid duplicate applications and referral requests.

**Start with `/linkedin-jobs help`.** Running `/linkedin-jobs` alone starts a live workflow that can submit applications, send invitations and message people. Nothing runs on a schedule.

## Features

- Preview personalized Gmail messages, reuse drafts and verify sends against a persistent campaign ledger.
- Customize versioned templates, classify replies and send due follow-ups in the original thread.
- Check supplied openings individually, group them by employer and match employees to the most relevant role.
- Search recent Easy Apply jobs and submit applications using verified answers. Leave drafts when facts are missing.
- Send invitations without notes and personalize referral requests using verified experience. Check resume delivery separately from message delivery.
- Revisit pending invitations, record accepted connections and skip people who already received a referral request.
- Track work email sources, interrupted actions and verified outcomes across runs.

## Prerequisites

Use a skill-compatible assistant with browser access to your signed-in LinkedIn account and read/write access to your chosen Google Sheet. Confirm your target roles, locations and experience. Provide an approved resume privately for applications and attachments. A verified portfolio is optional.

Help needs no account setup. You can choose a search-only preview without a tracker.

## Installation

Unpack linkedin-jobs.zip into your project’s .claude/skills directory, or use the clone instructions below. Check for a single linkedin-jobs/SKILL.md level.

For Claude Code, run these commands from the project where you want to use the skill. Choose a fresh destination to avoid overwriting local customizations.

```sh
git clone https://github.com/navneetprajapati26/skills.git
mkdir -p .claude/skills
cp -R "skills/LinkedIn jobs" .claude/skills/linkedin-jobs
```

If you already have the collection, use its path in the copy command and skip cloning. For another compatible assistant, place the folder under its skills directory as `linkedin-jobs`. Verify that `linkedin-jobs/SKILL.md` is directly inside that directory and run `/linkedin-jobs help`.

## First-time setup

Use Claude Code or another host that reads SKILL.md and exposes the required tools. Tool availability varies by host and account. This is an instruction package with optional Python checks. It does not install connectors or run a background service.

1. Run `/linkedin-jobs help` to check that the assistant recognizes the skill.
2. Sign in to LinkedIn in the authorized browser. Connect native Google Sheets. Use Drive only if your approved PDF needs it.
3. Run `/linkedin-jobs setup` to approve a new private **Job Search & Outreach Tracker**, or `/linkedin-jobs setup SHEET_URL` with an authorized link. Existing columns are matched by header. Review the returned link and any ambiguous headers.
4. Supply a resume PDF privately. Use `/linkedin-jobs profile` to verify extracted experience, projects, contact details and job preferences. Try “Update my notice period to 30 days” or “Use this uploaded resume from now on.” Review [profile fields](examples/profile.example.json) and [settings](examples/settings.example.json). No file editing is required.
5. For email, connect native Gmail and run `/linkedin-jobs email setup`. Check the sending account and attachment support. Try `/linkedin-jobs email preview 5` before creating drafts. A test sends real mail only to your own authenticated account.

### Google Sheets configuration

The [schema and reporting guide](references/google-sheets.md) lists every column. Jobs tracks applications. Contacts stores identities and relationship history. Emails records campaign state and thread IDs. Templates preserves editable versions. Settings holds non-sensitive preferences. Activity Log records attempts and recovery. Keep the spreadsheet private and never commit exported data.

## Apollo and ContactOut

Install either or both browser extensions in the browser profile used for LinkedIn. Sign in and confirm the assistant can access the extension on a profile. Both are optional. The reminder may call ContactOut “ConnectOut”.

When enabled, lookup follows a confirmed outgoing invitation. The assistant tries Apollo first, then ContactOut, and records only verified work addresses. Lookup alone never sends email. If both quotas run out, lookups pause across runs while LinkedIn work continues. Resume after quota recovery with `/linkedin-jobs emails on`.

## Command reference

Replace JOB_URL, JOB_URL_2, COMPANY_URL and SHEET_URL with the corresponding links. Use LinkedIn job pages for openings and a LinkedIn company page for an employer.

| Example | Effect |
| --- | --- |
| `/linkedin-jobs help` | Show commands without setup or outreach. |
| `/linkedin-jobs setup` | Ask to create or connect a tracker. |
| `/linkedin-jobs setup SHEET_URL` | Configure an existing tracker. |
| `/linkedin-jobs preview Flutter London` | Search without writes, sends, applications, reveals or charges. |
| `/linkedin-jobs preview links JOB_URL JOB_URL_2` | Inspect only these openings. Preview can prefix other modes too. |
| `/linkedin-jobs links JOB_URL JOB_URL_2 10 people 5 emails` | Log openings and run outreach. Applications require an explicit request in this mode. |
| `/linkedin-jobs JOB_URL` | Shorthand for links. Separate multiple URLs with spaces, commas, bullets or newlines. |
| `/linkedin-jobs company COMPANY_URL Android` | Invite relevant current employees only. No job search, applications, referral messages or lookups by default. |
| `/linkedin-jobs company COMPANY_URL Android 15 people 8 emails` | Cap invitations at 15 and enable up to eight work email lookups. |
| `/linkedin-jobs pending` | Check outstanding invitations and send eligible referral messages. No new invitations, applications or lookups. |
| `/linkedin-jobs` | Run the full workflow using your preferences, Past 24 hours and Easy Apply. |
| `/linkedin-jobs Flutter London 10 people 0 emails` | Run the full workflow with filters and skip lookups this run. |
| `/linkedin-jobs 10 companies Flutter 20 people 10 emails` | Run the full workflow for up to ten employers, 20 people and ten lookups. |
| `/linkedin-jobs emails off` | Disable lookups and reminders across runs without starting outreach. |
| `/linkedin-jobs emails on` | Enable future lookups and clear the quota pause without starting outreach. |

Limits apply to the whole run unless you specify per company. A people limit covers unique new outreach recipients, including messages. In full mode, `10 people` also requests lookups for those same people when enabled. In company mode it caps invitations only. Each person counts once across providers, even if no address is found. **Without a people limit, every accessible relevant employee may be included.**

## Gmail and other commands

The [complete command catalog](examples/commands.md) includes every slash command and filter. Natural language equivalents work too.

| Command after `/linkedin-jobs` | Behavior |
| --- | --- |
| profile, settings, status | Review personal details, preferences or historical metrics. |
| connections, referrals, emails pending | Check relationships, request eligible referrals or retry deferred work lookups respectively. |
| email setup, preview, draft, test | Check Gmail, simulate mail, save reusable drafts or send a self-test. Prefix each action with email. |
| email send hr 10 | Send up to ten eligible recruiter emails. Filter by company, employee or leader too. Without a cap, send covers all eligible contacts in scope. |
| email followup preview | Inspect due threads. Remove preview to send replies. |
| email replies, email status | Sync incoming responses or report tracked results. |
| email failed, email reconcile | Inspect errors or repair verified history without resending. |
| run 10 companies send 20 emails | Run discovery and authorize up to 20 initial emails for this run. Omit send 20 emails to avoid Gmail sends. |

### Customize messages

Use `/linkedin-jobs templates hr` to inspect a recruiter message. Other IDs are employee, leader, followup, linkedin-referral and signature. Try “Permanently remove compensation from every email”, “Use this subject for this campaign only” or “Keep my founder email under 70 words”. Use `templates history hr`, `templates restore hr 2` or `templates reset hr` after the skill name. See [template rules](references/personalization.md) and the [HR default](templates/hr.md). Salary is hidden by default.

## Workflow

```mermaid
flowchart TD
    A[Request] --> B{Preview?}
    B -->|Yes| C[Read only]
    B -->|No| D[Check tracker and scope]
    D --> E[Search or process supplied links]
    D --> F[Company invitations or pending review]
    E --> G[Log applications and outreach]
    F --> G
    G --> H{Separate send requested?}
    H -->|Yes| I[Check email eligibility]
    H -->|No| J[Report verified outcomes]
```

```mermaid
flowchart TD
    A[Read Sheets and Gmail history] --> B{Eligible and authorized?}
    B -->|No| C[Skip or reconcile]
    B -->|Yes| D[Render and verify message]
    D --> E[Reserve Sending and read back]
    E --> F[Send once and verify Sent]
    F --> G[Save IDs and next due date]
    G --> H[Check original thread on next request]
    H -->|Genuine reply| I[Classify and stop]
    H -->|Due and explicitly requested| J[Repeat checks for in-thread reply]
    J --> A
```

Follow-ups default to one after five business days with no repeat attachment. Try “Only follow up with HR after three business days”. Reply tracking never answers automatically. See [Gmail safety checks](references/gmail.md) and [reply classifications](references/threads.md).

## Limitations and troubleshooting

| Symptom | What to check |
| --- | --- |
| Command missing | Check the installed folder name, file nesting and assistant support for project skills. |
| Tracker prompt repeats | Confirm the signed-in account, edit access and saved URL. An open spreadsheet tab alone cannot establish ownership. |
| Incomplete results | LinkedIn visibility and account limits apply. Review expired or ambiguous links individually. Never bypass restrictions. |
| Referral skipped | Check current employer, job status, prior messages and first-degree status. Only free messaging is used. An earlier referral prevents another after acceptance. |
| Resume missing | Verify the approved file and upload status. A text message may have succeeded. Avoid sending a duplicate. |
| Lookup skipped | Check extension access, invitation status, preferences and quotas. Missing extensions do not imply exhausted credits. |
| Run interrupted or write failed | Reconcile the private recovery CSV, tracker and LinkedIn history before retrying. Resume with the remaining limits. |
| Gmail action unavailable | Verify account and connector capabilities. An authorized browser may fill gaps. Missing thread evidence blocks follow-ups. |
| Sending or Unknown | Use email reconcile. Check Sent and restore reliable Sheets writes before continuing. Never run simultaneous campaigns against one tracker. |
| No exclusive writer | Pause dispatch. Spreadsheet writes alone cannot guarantee concurrency protection. |

## Contributing

Keep private data outside the package. Use fictional fixtures, update the command guide and run `python3 -B -m unittest discover -s tests` from this folder. Tests model decisions offline and do not certify connector availability. Rebuild from the repository root with `python3 package.py`. Check the extracted folder before submitting changes.
