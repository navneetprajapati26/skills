# LinkedIn Jobs

Use [this skill](SKILL.md) to organize a job search in Google Sheets. Start with a list of openings, a target employer or a search by role and location. The assistant checks your tracker and LinkedIn history to avoid duplicate applications and referral requests.

**Start with `/linkedin-jobs help`.** Running `/linkedin-jobs` alone starts a live workflow that can submit applications, send invitations and message people. Nothing runs on a schedule.

## Features

- Check supplied openings individually, group them by employer and match employees to the most relevant role.
- Search recent Easy Apply jobs and submit applications using verified answers. Leave drafts when facts are missing.
- Send invitations without notes and personalize referral requests using verified experience. Check resume delivery separately from message delivery.
- Revisit pending invitations, record accepted connections and skip people who already received a referral request.
- Track work email sources, interrupted actions and verified outcomes across runs.

## Prerequisites

Use a skill-compatible assistant with browser access to your signed-in LinkedIn account and read/write access to your chosen Google Sheet. Confirm your target roles, locations and experience. Provide an approved resume privately for applications and attachments. A verified portfolio is optional.

Help needs no account setup. You can choose a search-only preview without a tracker.

## Installation

For Claude Code, run these commands from the project where you want to use the skill. Choose a fresh destination to avoid overwriting local customizations.

```sh
git clone https://github.com/navneetprajapati26/skills.git
mkdir -p .claude/skills
cp -R "skills/LinkedIn jobs" .claude/skills/linkedin-jobs
```

If you already have the collection, use its path in the copy command and skip cloning. For another compatible assistant, place the folder under its skills directory as `linkedin-jobs`. Verify that `linkedin-jobs/SKILL.md` is directly inside that directory and run `/linkedin-jobs help`.

## Google Sheets configuration

1. Run `/linkedin-jobs setup` and authorize creation of a private spreadsheet, or run `/linkedin-jobs setup SHEET_URL` with your own editable link in a private session.
2. Confirm the account and returned link. The assistant matches existing headers by name, preserves formulas and adds missing fields in unused columns. Sharing stays unchanged.
3. For manual setup, create **Jobs** and **Contacts**. Paste each tab-separated header line into A1 of the corresponding tab.

**Jobs · A–H**

```text
Local date	Company	Role	Location	Job URL	Posting age	Application status	Next step
```

**Contacts · A–O**

```text
Full name	Designation	Company	Work email	LinkedIn profile URL	Request status	Date collected	Email source	Lookup status	Job URL	Referral status	Sent time	Referral job URL	Message channel	Resume attachment status
```

Keep one contact row per canonical profile. Use extra columns for related jobs, company source and check dates as needed. An optional **Settings** tab can hold lookup preferences, quota pauses, reminders and checkpoints. Keep the tracker URL in private account settings.

## Apollo and ContactOut

Install either or both browser extensions in the browser profile used for LinkedIn. Sign in and confirm the assistant can access the extension on a profile. Both are optional. The reminder may call ContactOut “ConnectOut”.

When enabled, lookup follows a confirmed outgoing invitation. The assistant tries Apollo first, then ContactOut, and records only verified work addresses. It never sends email. If both quotas run out, lookups pause across runs while LinkedIn work continues. Resume after quota recovery with `/linkedin-jobs emails on`.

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

## Workflow

```mermaid
flowchart TD
    A[Command] --> B{Mode}
    B -->|Help| C[Show menu]
    B -->|Preview| D[Read only and report]
    B -->|Setup or preferences| E[Configure and stop]
    B -->|Live| F[Verify tracker and identity]
    F --> G{Scope}
    G -->|Full| H[Search and apply where eligible]
    G -->|Links| I[Verify supplied openings]
    H --> J[Match and deduplicate people]
    I --> J
    G -->|Company| J
    J --> K[Perform only in-scope outreach and lookups]
    G -->|Pending| L[Check acceptance and prior messages]
    L --> M[Send eligible referrals only]
    K --> N[Verify tracker updates and report]
    M --> N
```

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
