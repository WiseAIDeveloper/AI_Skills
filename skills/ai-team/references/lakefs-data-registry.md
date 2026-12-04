# lakeFS data registry

## Connect

- The registry runs on `10.1.1.49`. Its UI and CLI server endpoint is `http://127.0.0.1:8630` on that host. The REST API base is `http://127.0.0.1:8630/api/v1`.
- On that host, use `lakectl` from your PATH. The host's system binary is `/usr/bin/lakectl`. An authorized account that can read `/home/common/landmark-registries/lakefs/client.yaml` can select it with `LAKECTL_CONFIG_FILE` or `lakectl --config`.
- From another machine, install the [official CLI](https://docs.lakefs.io/reference/cli/oss/v1.82/) and keep this SSH tunnel open. Replace `YOUR_ACCOUNT` with your SSH account on the registry host.

  ```sh
  ssh -N -L 127.0.0.1:8630:127.0.0.1:8630 YOUR_ACCOUNT@10.1.1.49
  ```

- If you need a client config, obtain authorized lakeFS credentials for your account and run `lakectl config`. For **Server endpoint URL**, enter `http://127.0.0.1:8630`. Keep the resulting YAML private. Use the same endpoint in your browser for the UI.
- Use `lakectl repo list` to verify access and discover repositories. If you cannot reach the service, check that you are on the host or that your SSH tunnel is open. If authentication or access fails, check the selected config and contact the registry owner for access.

## Discover and pull a dataset

- Ask for the repository, tag or commit, and dataset path when those details are unclear. Pin a tag or commit for repeatable inference and training. Within one version, each dataset folder can be downloaded independently.
- The DLG example below uses the external issue dataset. Substitute `20261129_DLG_internalreported` for internal issues.

  ```sh
  dataset=lakefs://client-reported-issue/dlg-20261129-v3/tamper/20261129_DLG_externalreported/
  lakectl fs ls "$dataset"
  mkdir -p ./dlg-external
  lakectl fs download --recursive --pre-sign=false "$dataset" ./dlg-external
  ```

- `--pre-sign=false` sends downloads through lakeFS and works over the tunnel. Use a fresh destination when you need a clean snapshot.
- If the dataset includes an `index.csv` with relative media paths, resolve them from the index's directory. For DLG MyKad front inference, use `mykadfront_ori` and skip blank paths. Preserve the supplied labels and record the exact dataset URI with the results.
- Before using a CSV-only release elsewhere, check that its referenced files are accessible from that machine. Use a full snapshot when the consumer needs the media files locally.
