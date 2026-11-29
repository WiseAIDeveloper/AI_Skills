# Remote Access

## External dependencies

- `connect.ps1`, `connect.sh`, and connection profiles belong to the target deployment project, not this skill.
- Inspect the wrapper's argument handling and working-directory behavior before use.
- Do not copy credential profiles into this repository or print `env/.env.*`.
- If no wrapper exists, use an already configured authorized SSH method or ask for connection details.
- The imported wrappers supported these forms; verify the installed wrapper before adopting them:

```powershell
.\connect.ps1 -Profile <confirmed-profile> 'hostname && pwd'
.\connect.ps1 -Profile <confirmed-profile> -WorkDir <confirmed-directory> '<command>'
.\connect.ps1 -Profile <confirmed-profile> -NoCd -- '<host-command>'
```

```bash
bash connect.sh --profile <confirmed-profile> --no-cd '<command>'
```

- Run wrappers from their owning project.
- Check target identity, date, workdir, engine/provider, services, container state, and backing filesystem before mutation.
- Read that project's applicable `AGENTS.md` files.
- Do not assume a profile's name proves the destination.

## Quoting

- PowerShell-to-SSH quoting can alter nested quotes, heredocs, pipes, and shell expansion.
- Prefer small commands or a reviewed script transferred as a file.
- Base64 can preserve multiline bytes but provides no secrecy; do not embed credentials.
- Avoid repeating `cd` when the verified wrapper already enters the requested directory.

## Imported environment notes

- Imported 2026-09-15; original observation date not recorded.
- Profiles included `lhdnapp1`, `lhdnapp2`, and `mydigi1`; wrappers entered `/home/onprem/latest/ai`.
- The reference profile `lhdnapp2` once returned `D1VVLEEKYCAP02`.
- These are historical clues, not default mutation targets or current verification.
