# Reusable AI skills

This collection gives AI assistants step-by-step instructions for specific tasks. Each folder contains the instructions an assistant reads and a guide for the person using it.

## Skill directory

| Skill | What it does | Start here |
| --- | --- | --- |
| [LinkedIn Jobs](LinkedIn%20jobs/README.md) | Track applications in Google Sheets, find relevant employees and follow up on invitations. | `/linkedin-jobs help` · [Instructions](LinkedIn%20jobs/SKILL.md) |

## Use a skill

1. Open its guide and check which accounts, tools and permissions it needs.
2. Copy the skill folder into your assistant's skills directory. Use the `name` from the top of `SKILL.md` as the installed folder name.
3. Configure accounts and files privately. Start with help or a read-only preview before running commands that can change data or contact people.

The assistant needs access to the tools each workflow uses. Installing instructions alone grants no account access.

## Add a skill

Give each skill a separate folder and add a row to the directory above.

- **SKILL.md** defines the skill name, purpose, commands, action limits and recovery steps.
- **README.md** explains prerequisites, installation, configuration, examples, side effects and troubleshooting.

Use portable paths and fictional examples. Keep credentials, private URLs, resumes, contact lists and recovery files outside the repository. Spell resume without accents. Test the documented examples in a clean project and use a commit message that describes the change.
