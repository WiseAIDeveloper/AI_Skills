# Container Storage

## Inspect

- Find the active Docker data-root or Podman graphroot/runroot using engine metadata in the exact user/privilege context.
- Inspect backing mounts with `findmnt -T <path>`, free bytes/inodes with `df`, temporary unpack space, and engine disk usage.
- Inventory running/stopped containers, images, named volumes, bind mounts, and ownership.
- Rootless stores are separate from system stores.
- The imported 100 GB free-space check was a deployment policy; use current image/unpack/rollback requirements.
- `/home` on the same filesystem as `/` offers no added capacity.
- Do not propose migration as a capacity fix unless the destination has independent adequate space.

## Migration prerequisites and execution

- Before switching storage, confirm:
  - Source/destination mappings and supported engine migration method.
  - Ownership, xattrs, ACLs, and SELinux requirements.
  - Recoverable backups, downtime, and rollback.
- If active containers exist, stop before copying or switching live storage; obtain any missing shutdown authorization and quiesce workloads first.

### Podman migration

1. Record the effective configuration, inventory, and source path; back up configuration and volume data consistently.
2. Quiesce containers and relevant services/user sockets to prevent writes. Verify the store is idle.
3. Copy to an adequately sized destination while preserving ownership, permissions, hardlinks, xattrs, and SELinux metadata. Confirm current Podman/storage-driver support for the method; do not assume copying a Libpod database across paths is supported.
4. Preserve the old store intact. Update only the applicable storage configuration; retain the engine's valid runroot/driver settings and set appropriate destination SELinux labels.
5. Restart only the required services in the same privilege context and validate the store, inventories, volume contents, and authorized workload startup.

### Docker migration

- Use a separately validated daemon `data-root` migration.
- Back up daemon configuration; stop workloads and the daemon.
- Copy supported data consistently, preserving metadata.
- Change only `data-root`, restore labels, and restart.
- Verify inventories, volumes, and workloads.
- Do not apply Podman `storage.conf` settings to Docker.

### Rollback

- Stop destination writes; restore old configuration and retained source store.
- Restore labels/ownership as needed; restart in the original context.
- Verify inventory and workloads.
- If workloads wrote new data after the switch, reconcile or restore that data before rollback; a blind switch can lose it.
- Retain backups until explicitly authorized cleanup.

## Libpod path mismatch

- A copied store can fail with `database static dir ... does not match our static dir ...`.
- Do not edit/delete the database or run a storage reset as a shortcut.
- Stop and assess supported recovery.
- Even with no containers, images and volumes can remain.
- A clean graphroot requires explicit approval of resource loss/reimport, a verified inventory/backup, and a recoverable previous store.

## Acceptance

- Engine info succeeds and reports the intended storage path/filesystem.
- Available space meets the chosen policy.
- Image/container/volume inventories and application data remain intact.
- Affected workloads pass agreed checks.
- A changed path alone is insufficient.

## Historical environment notes

- Imported 2026-09-15.
- The lhdnapp2 example used `/home/podman`, runroot `/var/run/containers/storage`, driver `overlay`, and `/usr/bin/fuse-overlayfs` in `/etc/containers/storage.conf`.
- Do not impose these settings on a different privilege mode or engine.
- The lhdnapp1 record retained `/home/podman.migrated_with_old_db_20260619_172411` and `/home/storage.bak_20260619_171743_from_var_lib_containers`.
- These names indicate 2026-06-19, but current existence and recoverability are unknown.
- Verify backups locally on the target; never reuse fixed timestamped paths.
