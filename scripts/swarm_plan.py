#!/usr/bin/env python3
"""Print a zero-token finite envelope for a swarm, zerg, or superzerg run."""

import argparse
import json
import math

DEFAULT_GROUPS = {"swarm": 1, "zerg": 10, "superzerg": 4}
DEFAULT_ROLES = 3


def build_plan(mode, groups=None, roles=DEFAULT_ROLES, cap=None, max_starts=None):
    """Return the finite envelope. Nothing is launched and no network is used."""
    if mode not in DEFAULT_GROUPS:
        raise ValueError(f"Unknown mode: {mode}")
    if groups is None:
        groups = DEFAULT_GROUPS[mode]
    if roles < 2:
        raise ValueError("Each group needs at least two workers/roles.")
    if groups < 1:
        raise ValueError("Use at least one group.")
    if cap is not None and cap < 1:
        raise ValueError("The active cap must be at least 1.")
    if max_starts is not None and max_starts < 0:
        raise ValueError("The start budget cannot be negative.")

    target = groups * roles
    starts_budget = target if max_starts is None else max_starts
    admitted = min(target, starts_budget)
    shortfall = target - admitted
    labels = []

    if cap is None:
        first_wave = None
        queued = None
        waves = None
        ramp_fallback = (
            "start 3 active light workers; ramp to 6 only while healthy; "
            "report the observed ceiling"
        )
        labels.append("unknown")
    else:
        first_wave = min(admitted, cap)
        queued = admitted - first_wave
        waves = math.ceil(admitted / cap) if admitted else 0
        ramp_fallback = None
        if admitted > cap:
            labels.append("throttled")
    if shortfall > 0:
        labels.append("incomplete")

    return {
        "mode": mode,
        "groups": groups,
        "roles_per_group": roles,
        "target_workers": target,
        "active_cap": cap,
        "max_starts": starts_budget,
        "admitted_workers": admitted,
        "first_wave_active": first_wave,
        "queued_after_cap": queued,
        "estimated_waves": waves,
        "shortfall": shortfall,
        "labels": labels,
        "ramp_fallback": ramp_fallback,
    }


def format_plan(plan):
    """Format one compact human-readable envelope line."""
    target = plan["target_workers"]
    admitted = plan["admitted_workers"]
    shortfall = plan["shortfall"]
    parts = [
        f"{plan['mode']}: target {target} "
        f"({plan['groups']} groups × {plan['roles_per_group']} roles)"
    ]
    if shortfall:
        parts.append(f"admitted {admitted}/{target} · shortfall {shortfall}")
    else:
        parts.append(f"admitted {admitted}/{target}")
    if plan["active_cap"] is None:
        parts.append("active cap unknown · first-wave unknown · waves unknown")
    else:
        parts.append(
            f"active cap {plan['active_cap']} · first wave {plan['first_wave_active']} "
            f"· queued after cap {plan['queued_after_cap']} · waves {plan['estimated_waves']}"
        )
    if plan["labels"]:
        parts.append("labels: " + ", ".join(plan["labels"]))
    lines = [" · ".join(parts)]
    if plan["ramp_fallback"]:
        lines.append("ramp: " + plan["ramp_fallback"])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=tuple(DEFAULT_GROUPS), help="Run tier to plan")
    parser.add_argument(
        "--baseline",
        type=int,
        help="Baseline workers/roles per group (shorthand for --roles; default: 3)",
    )
    parser.add_argument(
        "--roles",
        type=int,
        help="Workers/roles per group (overrides --baseline; default: 3)",
    )
    parser.add_argument(
        "--groups",
        type=int,
        help="Number of groups (default: 1 swarm, 10 zerg, 4 superzerg)",
    )
    parser.add_argument("--cap", type=int, help="Maximum active workers (omit if unknown)")
    parser.add_argument(
        "--max-starts",
        type=int,
        help="Total worker starts allowed, including retries/replacements (default: target)",
    )
    parser.add_argument("--json", action="store_true", help="Print JSON instead of text")
    args = parser.parse_args()

    roles = args.roles if args.roles is not None else (
        args.baseline if args.baseline is not None else DEFAULT_ROLES
    )
    try:
        plan = build_plan(
            args.mode,
            groups=args.groups,
            roles=roles,
            cap=args.cap,
            max_starts=args.max_starts,
        )
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(plan, indent=2) if args.json else format_plan(plan))


if __name__ == "__main__":
    main()
