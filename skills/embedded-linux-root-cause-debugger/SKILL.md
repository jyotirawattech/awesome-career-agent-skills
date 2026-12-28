---
name: embedded-linux-root-cause-debugger
description: Structured root-cause debugging for embedded Linux systems. Defines the failure precisely, builds a timeline from kernel, service, and boot logs, separates hardware, driver, kernel, and user-space causes, ranks hypotheses with evidence, and verifies the fix with a regression check.
category: engineering
tags: [embedded-linux, debugging, root-cause, kernel-logs, systemd]
version: 1.0.0
author: jyotirawattech
license: MIT
---

# Embedded Linux Root-Cause Debugger

Embedded Linux failures often cross layers: a power supply dip looks like a driver bug, a filesystem mounted read-only looks like an application crash, a watchdog reset looks like a random reboot. This skill gives a disciplined path from symptom to root cause, with evidence at each step, and avoids changing several things at once.

Written from the perspective of an embedded/platform engineer with 7+ years of experience. Use only on systems you are authorized to debug.

## When to use

- Boot failures, kernel panics, oops messages, unexpected reboots, watchdog resets.
- Driver probe failures, missing devices, intermittent peripheral errors.
- Services failing under systemd, memory leaks, storage corruption, performance regressions on devices.
- Preparing a debugging interview answer for embedded or platform roles.

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `symptom` | string | yes | What is observed, by whom, and when. |
| `platform` | object | no | `{soc, board_revision, kernel_version, distro_or_build_system, bootloader, storage}`. |
| `logs` | object | no | Available logs: `dmesg`, `journalctl`, bootloader logs, application logs, `pstore`/`ramoops` crash dumps. |
| `reproduction` | object | no | `{reproducible: always \| intermittent \| once, steps, frequency, conditions}`. |
| `recent_changes` | list | no | Kernel, device tree, driver, rootfs, bootloader, hardware, or configuration changes. |
| `constraints` | list | no | e.g. "device in field", "no serial console", "read-only rootfs". |

## Workflow

1. **Define the failure precisely.** Expected behavior, observed behavior, first occurrence, frequency, affected units, and impact. Separate symptom from assumed cause.
2. **Establish what changed.** List recent changes across hardware, bootloader, kernel, device tree, drivers, rootfs, and configuration. Many regressions trace to a recent change.
3. **Classify the reset or failure type** using evidence:
   - Kernel panic or oops: look for panic strings, call traces, `pstore` records.
   - Watchdog reset: watchdog messages, missing clean shutdown records.
   - Power loss or brownout: abrupt stop without shutdown logs, power monitor data, under-voltage messages.
   - User-space crash: core dumps, segmentation fault logs, service exit codes.
   - Hang: no logs after a point, blocked tasks, soft/hard lockup messages.
4. **Build a timeline.** Merge bootloader, kernel, and user-space logs by timestamp or boot sequence. Mark the last known good event and the first bad event.
5. **Collect targeted evidence.** Choose commands based on the class, for example:
   - `dmesg -T` or `journalctl -k -b -1` for previous boot kernel logs.
   - `journalctl -b -1 -p err` for previous boot errors.
   - `systemctl --failed` and `systemctl status <unit>`.
   - `cat /proc/cmdline`, `uname -a`, `cat /etc/os-release`.
   - `mount` and `dmesg | grep -iEXT` style checks for read-only remounts (adapt grep to the filesystem).
   - `free -m`, `cat /proc/meminfo`, OOM killer messages.
   - `lsblk`, `dmesg` storage errors, filesystem check results.
   - Device tree and driver binding: `ls /sys/bus/*/devices`, driver probe messages.
6. **Layer isolation.** Decide which layer the evidence points to: hardware, bootloader, kernel/driver, device tree, rootfs/storage, user-space service, configuration. Note evidence for and against each.
7. **Hypothesis table.** For each hypothesis: supporting evidence, contradicting evidence, and the smallest test that would confirm or rule it out.
8. **Test one change at a time.** Prefer the cheapest, least invasive test. Record results.
9. **Root cause statement.** Describe the cause, the mechanism, and why it produces the symptom. Distinguish root cause from trigger and from contributing factors.
10. **Fix and verify.** Apply the fix, reproduce the original failure conditions, run regression checks on related functions, and monitor for recurrence over a defined period or cycle count.
11. **Prevent.** Add a log, test, watchdog configuration review, or CI check that would catch recurrence.

## Outputs

```json
{
  "failure_definition": {"expected": "", "observed": "", "frequency": "", "affected_units": ""},
  "recent_changes": ["..."],
  "failure_class": "panic | watchdog | power | userspace_crash | hang | storage | driver | unknown",
  "timeline": [{"time": "", "source": "kernel | systemd | bootloader | app", "event": ""}],
  "layer_analysis": [{"layer": "driver", "evidence_for": [], "evidence_against": []}],
  "hypotheses": [{"hypothesis": "", "for": [], "against": [], "test": "", "result": "confirmed | ruled_out | pending"}],
  "root_cause": {"cause": "", "mechanism": "", "trigger": "", "confidence": "high | medium | low"},
  "fix": "",
  "verification": [{"check": "", "result": ""}],
  "prevention": ["..."],
  "missing_evidence": ["..."]
}
```

## Failure modes

| Failure | Symptom | Correction |
|---|---|---|
| Symptom as cause | "The app crashed because it crashed" | Trace to mechanism. |
| Shotgun changes | Several fixes applied at once | One change per test. |
| Ignoring previous boot | Only current boot logs checked | Check `-b -1` and pstore. |
| Blaming hardware first | Swaps hardware without log evidence | Use logs and layer isolation. |
| Timezone confusion | Timeline misordered | Normalize timestamps; note clock sync state. |
| Fix not verified | Declares fixed after one boot | Reproduce original conditions and run regression checks. |
| Missing evidence hidden | Guesses presented as findings | List missing evidence and confidence. |

## Verification checklist

- [ ] Failure is defined with expected vs observed behavior.
- [ ] Recent changes are listed.
- [ ] Failure class is supported by log evidence.
- [ ] Timeline identifies last good and first bad events.
- [ ] Hypotheses include tests and results.
- [ ] Root cause explains the mechanism.
- [ ] Fix verified under original failure conditions.
- [ ] Regression checks and prevention steps are listed.
- [ ] Confidence and missing evidence are stated.

## Anti-patterns

- Rebooting repeatedly and losing crash evidence.
- Increasing log verbosity without a hypothesis.
- Disabling the watchdog to hide resets.
- Treating intermittent failures as fixed after a short test.
