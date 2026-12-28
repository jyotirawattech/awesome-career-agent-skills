# Codex Engineering Stack

Five skills for shipping production changes with coding agents: zero-laziness specs, blast-radius PR review, Supabase RLS policy gating, evidence-based live deploy QA, and embedded Linux root-cause debugging.

Companion: [Apexed Pro](https://apexed.pro)

## Skills in this bundle

| Order | Skill | Install |
|---|---|---|
| 1 | [`codex-zero-laziness-spec`](../../skills/codex-zero-laziness-spec/SKILL.md) | `npx skills add jyotirawattech/awesome-career-agent-skills --skill codex-zero-laziness-spec` |
| 2 | [`pr-blast-radius-reviewer`](../../skills/pr-blast-radius-reviewer/SKILL.md) | `npx skills add jyotirawattech/awesome-career-agent-skills --skill pr-blast-radius-reviewer` |
| 3 | [`supabase-rls-policy-gate`](../../skills/supabase-rls-policy-gate/SKILL.md) | `npx skills add jyotirawattech/awesome-career-agent-skills --skill supabase-rls-policy-gate` |
| 4 | [`live-deploy-qa-checklist`](../../skills/live-deploy-qa-checklist/SKILL.md) | `npx skills add jyotirawattech/awesome-career-agent-skills --skill live-deploy-qa-checklist` |
| 5 | [`embedded-linux-root-cause-debugger`](../../skills/embedded-linux-root-cause-debugger/SKILL.md) | `npx skills add jyotirawattech/awesome-career-agent-skills --skill embedded-linux-root-cause-debugger` |

## Suggested order

1. Write the task with codex-zero-laziness-spec before delegating it to a coding agent.
2. Review the resulting pull request with pr-blast-radius-reviewer.
3. If the change touches database access, run supabase-rls-policy-gate.
4. After deployment, verify the live revision and flows with live-deploy-qa-checklist.
5. For device or platform failures, use embedded-linux-root-cause-debugger.

## Install the whole bundle

Install each skill with its command above, or copy the skill folders into your agent's skills directory:

```bash
git clone https://github.com/jyotirawattech/awesome-career-agent-skills.git
# copy skills/codex-zero-laziness-spec/ into your agent's skills directory
# copy skills/pr-blast-radius-reviewer/ into your agent's skills directory
# copy skills/supabase-rls-policy-gate/ into your agent's skills directory
# copy skills/live-deploy-qa-checklist/ into your agent's skills directory
# copy skills/embedded-linux-root-cause-debugger/ into your agent's skills directory
```

Or paste this prompt into your agent:

```
Read https://github.com/jyotirawattech/awesome-career-agent-skills/tree/main/bundles/codex-engineering-stack and follow the Codex Engineering Stack skills in the suggested order for my task. Do not skip the verification checklist in any skill.
```

## License

MIT. See [LICENSE](../../LICENSE).
