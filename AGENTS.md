# Repository standards

Apply these rules to every skill in this public repository.

## Structure and documentation

- Give each skill its own folder at the repository root.
- Include both `SKILL.md` and `README.md` in every skill folder.
- Put the assistant's instructions, supported commands and action limits in `SKILL.md`. Read it in full before editing and preserve existing functionality unless a change is requested.
- Write the skill's `README.md` for someone setting it up for the first time. Cover the purpose, features, prerequisites, installation, configuration, command examples, limitations and troubleshooting. Explain external actions and include a Mermaid diagram for multi-step workflows.
- Maintain the skill directory in the root `README.md`. When adding, renaming or removing a skill, update its entry and links in the same change.
- Always spell resume without accents.

## Portability and privacy

- Keep each skill reusable across users and machines. Use relative paths, placeholders and fictional examples. Explain how users can supply their own settings privately.
- Never hardcode personal information. Keep credentials, private Google Sheet URLs, resume files, contact data and recovery exports out of the repository, including examples and test fixtures.

## Before committing

- Check that every skill has both required files and that the root directory links resolve.
- Verify that documented examples match the skill's behavior. Use read-only previews or test data when checking workflows that can affect other people or accounts.
- Review the staged diff for sensitive information and unrelated files.
- Write meaningful Git commit messages that identify the affected skill or collection and describe the change.
