# Remote Access

## Connect Scripts

Run remote commands from the repo root:

```powershell
.\connect.ps1 -Profile lhdnapp1 '<remote command>'
.\connect.ps1 -Profile lhdnapp2 '<remote command>'
```

Use `lhdnapp1` for deployment unless the user names another host. Use `lhdnapp2` as a known-good reference host.

Do not inspect `env/.env.*` files unless the user explicitly authorizes secrets handling. The wrapper reads them for connection values. Real profile files are ignored by `.gitignore`; `.env.profile.example` is the safe template.

Known profile checks from this project section:

```powershell
.\connect.ps1 -Profile lhdnapp1 hostname
.\connect.ps1 -Profile lhdnapp2 'echo connected && hostname && pwd'
```

`lhdnapp2` was verified returning host `D1VVLEEKYCAP02` and workdir `/home/onprem/latest/ai`.

## Remote Workdir

The expected deployment directory is:

```text
/home/onprem/latest/ai
```

The current `connect.ps1` and `connect.sh` wrappers automatically start command execution in this directory. For normal commands, do not add a manual `cd` unless it improves clarity.

These are equivalent for the default workdir:

```powershell
.\connect.ps1 -Profile lhdnapp1 pwd
.\connect.ps1 -Profile lhdnapp1 'cd /home/onprem/latest/ai && pwd'
```

Use `-WorkDir <path>` to override the directory for one command. Use `-NoCd` only for host-level checks that must not start in `/home/onprem/latest/ai`.

## Quoting Notes

The PowerShell-to-SSH wrapper can mangle complex inline shell quoting. Avoid fragile one-liners with nested quotes, heredocs, or `jq` templates when possible.

Safer patterns:

- Use simple remote commands for inspection.
- Use `base64` to transfer multi-line scripts or notes.
- Avoid remote regex alternation with unescaped `|` through the wrapper.
- Prefer explicit loops and simple `grep` calls over dense shell pipelines.

## Baseline Checks

```powershell
.\connect.ps1 -Profile lhdnapp1 'hostname && date && pwd'
.\connect.ps1 -Profile lhdnapp1 'docker compose config --services && docker compose ps'
.\connect.ps1 -Profile lhdnapp1 'df -h / /home /var/tmp'
```
