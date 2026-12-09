# eKYC Inference

- Run `predict.py` from this directory with Python 3, `requests`, and `python-dotenv`.
- Use `wiseai_saas` by default. Tell the user before sending any files: “I’m using `wiseai_saas` for this inference check.”
- Use another server only if the user explicitly names it. Announce that server before sending files and pass it as `--server`. Run `python3 predict.py --help` for the supported aliases and prediction types.
- Read the selected server's `<server>_ip` and optional `<server>_port` from the environment or a trusted configuration file supplied with `--env-file`. On the dashboard host, the existing file is `/home/caleb/project_37_1/live-inference-dashboard/.env`. The port defaults to `8100`.
- Report configuration or inference failures for the selected server. Keep the same server on retry unless the user explicitly requests another one.
- Use a local image for document and face detection checks, a video for `liveness`, and a video followed by a reference image for `face_all`. Ask for the prediction type or files when they cannot be determined from the request.
- Summarize the actual inference result and selected server. Keep raw responses in a local result file when needed.

```sh
python3 predict.py --env-file /home/caleb/project_37_1/live-inference-dashboard/.env \
  mykad_front /path/to/image.jpg
```

- The request contract comes from `ekyc_predict` and `get_inference_options` in `live-inference-dashboard/utils/dashboard_util.py` at `f930a1e`.
