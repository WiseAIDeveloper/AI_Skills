# eKYC Inference

- Run `predict.py` from this directory with Python 3, `requests`, and `python-dotenv`.
- Use `wiseai_saas` by default. Use another server only if the user explicitly names it and pass that alias as `--server`. Run `python3 predict.py --help` for supported aliases and prediction types.
- Read the selected server's `<server>_ip` and optional `<server>_port` from the environment or a trusted configuration file supplied with `--env-file`. On the dashboard host, use `/home/caleb/project_37_1/live-inference-dashboard/.env` when supplying the existing dashboard configuration. The port defaults to `8100`.
- Before sending any files, tell the user the selected server alias and prediction types. Identify the choices made by default, including `wiseai_saas`, the dashboard configuration source, and port `8100` when each applies.
- In the same update, state the request settings supplied automatically for the selected checks. `predict.py` sends `returnDetailed=1` for all checks, `threshold=0.7` for image checks and `face_all`, and `is_image=0` for image checks. If `--jpn-verification` is absent, say the request leaves JPN verification unset. The client uses a 30-second request timeout and disables redirects. Report these as client settings and keep credentials out of the update.
- Report configuration or inference failures for the selected server. Keep the same server on retry unless the user explicitly requests another one.
- Use a local image for document and face detection checks, a video for `liveness`, and a video followed by a reference image for `face_all`. Ask for the prediction type or files when they cannot be determined from the request.
- Summarize the actual inference result and selected server. Keep raw responses in a local result file when needed.

```sh
python3 predict.py --env-file /home/caleb/project_37_1/live-inference-dashboard/.env \
  mykad_front /path/to/image.jpg
```

- The request contract comes from `ekyc_predict` and `get_inference_options` in `live-inference-dashboard/utils/dashboard_util.py` at `f930a1e`.
