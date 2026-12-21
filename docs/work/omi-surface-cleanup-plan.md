# Reviewing inherited Omi code

Use the adjacent Omi checkout to identify where inherited code came from. Use Aura's entry points to determine what still runs.

| Area | Check before changing it |
| --- | --- |
| Android | Trace package names through Gradle, manifests, and Kotlin. The Android Wi-Fi plugin lives under `com.friend.ios`. |
| Backend | Start at [route registration](../../backend/main.py). Check callers, background jobs, tests, and deployment configuration. |
| Hardware | Check generator inputs before removing older models. The [P1 generator](../../hardware/prototypes/pebble/p1/p1.py) uses the P0 assembly. |
| Tooling | Check package scripts, hooks, and documented manual commands before deleting a script. |

Keep credential names, routes, and application IDs stable during structural cleanup.
Review changes to those interfaces separately with their consumers.

[Repository map](../../REPO_MAP.md)
