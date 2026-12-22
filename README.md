# Skills

A collection of reusable assistant skills. Each folder contains a SKILL.md with its own instructions.

## [LinkedIn Jobs](LinkedIn%20jobs/SKILL.md)

Track job applications, find relevant people and follow up on accepted invitations. Use your own signed-in LinkedIn account, Google Sheet and approved resume. Apollo and ContactOut are optional.

To install in a compatible project, copy the LinkedIn jobs folder into your skills directory and name the copy `linkedin-jobs`. For Claude Code the project path is `.claude/skills/linkedin-jobs/SKILL.md`.

| Command | Action |
| --- | --- |
| `/linkedin-jobs setup` | Connect your tracker or approve creating one |
| `/linkedin-jobs preview links URL1 URL2` | Check openings without sending or editing |
| `/linkedin-jobs links URL1 URL2` | Run outreach for those openings without applying |
| `/linkedin-jobs pending` | Check accepted invitations and send eligible referral requests |
| `/linkedin-jobs help` | Show all modes and limits |

Replace URL1 and URL2 with LinkedIn job links. You can paste one per line. Add `10 people 5 emails` to cap the whole batch. Live outreach can send messages and invitations. Keep personal files and tracker data outside this repository.
