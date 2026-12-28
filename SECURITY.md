# Security Policy

## Scope

This repository contains Markdown instructions (agent skills), catalog files, and small Python validation scripts. It does not ship executable agent code, network services, or credentials.

## Risks to be aware of

- **Skills are instructions.** An agent that follows a skill may read files, run commands, or browse the web depending on the permissions you give it. Read a skill before installing it, especially from forks or third-party copies.
- **Prompt injection.** Skills that process external content (job postings, interview notes, web pages, pull requests) tell the agent to treat that content as data. Do not grant agents write, send, or payment permissions just to run these skills.
- **Drafts only.** Outreach, follow-up, and launch skills produce drafts. Sending or publishing is always the user's decision.
- **Sensitive data.** Do not paste passwords, tokens, private keys, or confidential employer material into prompts when using these skills.

## Reporting a vulnerability

If you find a security issue, such as a skill that instructs an agent to expose secrets, bypass access controls, or perform harmful actions, please open a GitHub issue that describes the problem without including sensitive details, or contact the maintainer through the GitHub profile [@jyotirawattech](https://github.com/jyotirawattech).

Please do not include real credentials or personal data in reports.

## Supported versions

Only the latest version on the `main` branch is supported.
