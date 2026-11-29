# Compose and Registry

## Inspect and prepare

- Determine the real engine, Compose provider, privilege identity, project, and all override files.
- `docker` may be a Podman compatibility wrapper.
- Use the selected context for inspection, pulls, and deployment; rootless and rootful stores are different.
- Use the provider's `config --services`, `config --images` where supported, and `ps` to obtain current service names and images.
- Avoid dumping fully resolved Compose configuration or container environments.
- Inspect only necessary non-secret settings.
- Before changing files, preserve a timestamped copy with its permissions and record rollback image digests.
- Find Docker data-root or Podman graphroot from engine metadata; inspect its mount, free space, inodes, engine usage, and temporary unpack space.
- The imported 100 GB free-space threshold was an operational policy, not a universal minimum.
- Use the current deployment's requirement plus pull/unpack and rollback headroom.
- Moving under `/home` adds capacity only when it uses a different filesystem with sufficient space.

## Registry and pulls

- A historical migration replaced `app-qa.wiseai.tech/docker/...` with `wiseconsole-office.wiseai.tech/...`.
- Confirm the approved destination and tags now; replace only intended image references and validate the resulting configuration.
- Do not copy a reference host's secrets or host-specific mounts.
- Use the selected provider's `compose pull`, or the engine's `pull <confirmed-image>` for a single image.
- Record resulting image IDs/digests and ensure the deployment references them.
- Recreating a container does not repull a mutable tag.
- For rebuilt encrypted tags, repull within authorized scope before attributing `InvalidSignature` to keys.
- Check image identity even if a pull reports that it is up to date.
- Poll long-running pulls instead of starting duplicates.
- Presence in the local store alone does not prove it is the desired revision.

## Failure clues

- `manifest unknown`: verify repository/tag and registry authorization; do not guess a replacement version.
- `TLS handshake timeout`: investigate network/proxy/registry evidence; use bounded retries, not a claimed root cause.
- `no space left on device`: check the active store and temporary filesystem/inodes before retrying. Hand confirmed capacity or storage faults to host preparation.
- Historical image/version values are kept in [deployment validation](deployment-validation.md), not used as a required image list.
