# Container Storage

Use this when image pulls fail with `no space left on device`, root filesystem usage is high, or the user asks to replicate the lhdnapp2 storage setup.

For large EKYC deployments, require at least 100 GB free on the active container storage filesystem before pulling images or running `docker compose up`. Check `/`, `/var/lib/docker`, `/var/lib/containers/storage`, and any configured Docker data-root or Podman graphroot. If `/home` is the same filesystem as `/`, moving storage under `/home` will not add capacity.

On Docker hosts:

```powershell
.\connect.ps1 -Profile mydigi1 'df -h / /var/lib/docker; sudo docker info | grep "Docker Root Dir"; sudo docker system df -v'
```

On Podman hosts, use the inspection commands below.

## Reference Setup

The known-good lhdnapp2 setup keeps Podman storage on the large `/home` filesystem:

```text
/etc/containers/storage.conf
graphroot = "/home/podman"
runroot = "/var/run/containers/storage"
driver = "overlay"
mount_program = "/usr/bin/fuse-overlayfs"
```

## Inspect Hosts

```powershell
.\connect.ps1 -Profile lhdnapp1 'df -h / /home /var/tmp; podman info 2>/dev/null | grep -i graphRoot || true; du -sh /var/lib/containers/storage /home/podman 2>/dev/null || true'
.\connect.ps1 -Profile lhdnapp2 'df -h / /home /var/tmp; podman info 2>/dev/null | grep -i graphRoot || true; cat /etc/containers/storage.conf'
```

Check containers before migration:

```powershell
.\connect.ps1 -Profile lhdnapp1 'podman ps -a'
```

## Migration Procedure

1. Stop or verify no containers are running.
2. Create `/home/podman` with root ownership and restrictive permissions.
3. Copy existing graphroot data from `/var/lib/containers/storage` to `/home/podman`.
4. Preserve the old graphroot as a timestamped backup.
5. Update `/etc/containers/storage.conf` to point `graphroot` at `/home/podman`.
6. Restart Podman services if present.
7. Verify `podman info` reports `graphRoot: /home/podman`.

Preserve backups rather than deleting them. In the completed lhdnapp1 run, backups were kept at:

- `/home/podman.migrated_with_old_db_20260619_172411`
- `/home/storage.bak_20260619_171743_from_var_lib_containers`

## Libpod Database Mismatch

Copied stores may contain a libpod database tied to the old path:

```text
database static dir "/var/lib/containers/storage/libpod" does not match our static dir "/home/podman/libpod"
```

If containers exist, stop and ask before doing anything destructive. If no containers exist, preserve the copied store as a backup and initialize a clean `/home/podman`.

## Success Criteria

- `podman info` works.
- `graphRoot` is `/home/podman`.
- The active container storage filesystem has at least 100 GB free before large EKYC pulls.
- `/home` carries the image storage usage.
