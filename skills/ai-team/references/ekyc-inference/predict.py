"""Send an eKYC prediction using the live-inference-dashboard request contract."""

import argparse
from contextlib import ExitStack
import json
import os
from pathlib import Path
import re
import sys

from dotenv import dotenv_values
import requests


SERVERS = ("wiseai_saas", "office", "office_dev", "mydid", "mydid_ev", "stagging")
PREDICTION_TYPES = (
    "mykad_front", "mykad_back", "mytentera_front", "mytentera_back",
    "mypr_front", "mypr_back", "unspecific_front", "unspecific_back",
    "liveness", "face_all", "face_detection", "phl_dl_front", "phl_gsis_front",
    "phl_id_front", "phl_passport_front", "phl_postal_front", "phl_prc_front",
    "phl_sss_front", "phl_umid_front",
)


def prediction_url(server, prediction_type, env_file):
    if env_file is not None and not env_file.is_file():
        raise ValueError("The supplied configuration file does not exist.")
    config = dotenv_values(env_file) if env_file is not None else {}
    host_key = f"{server}_ip"
    port_key = f"{server}_port"
    host = os.environ.get(host_key, config.get(host_key))
    port = os.environ.get(port_key, config.get(port_key) or "8100")
    if not host or not re.fullmatch(r"[A-Za-z0-9.-]+", host):
        raise ValueError(f"Set {host_key} to a hostname or IPv4 address.")
    if not re.fullmatch(r"[0-9]{1,5}", port) or not 1 <= int(port) <= 65535:
        raise ValueError(f"Set {port_key} to a port between 1 and 65535.")
    return f"http://{host}:{port}/mq_beta/{prediction_type}"


def predict(url, prediction_type, input_path, reference_image, jpn_verification):
    params = {"returnDetailed": "1"}
    with ExitStack() as stack:
        primary = stack.enter_context(input_path.open("rb"))
        if prediction_type == "face_all":
            reference = stack.enter_context(reference_image.open("rb"))
            files = {"video": ("video.mp4", primary), "imageData": ("image.jpg", reference)}
            params["threshold"] = "0.7"
        elif prediction_type == "liveness":
            files = {"video": ("video.mp4", primary)}
        else:
            files = {"image": ("image", primary)}
            params.update(is_image="0", threshold="0.7")
        if jpn_verification is not None:
            params["jpn_verification"] = jpn_verification
        response = requests.post(url, files=files, data=params, timeout=30, allow_redirects=False)

    if not 200 <= response.status_code < 300:
        raise ValueError(f"Prediction server returned HTTP {response.status_code}.")
    try:
        return response.json()
    except requests.exceptions.JSONDecodeError:
        raise ValueError("Prediction server returned invalid JSON.") from None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--server", choices=SERVERS, default="wiseai_saas")
    parser.add_argument("--env-file", type=Path, help="Path to a trusted dashboard .env file.")
    parser.add_argument("--jpn-verification", choices=("0", "1"))
    parser.add_argument("prediction_type", choices=PREDICTION_TYPES)
    parser.add_argument("input", type=Path, help="Image or video for the selected prediction.")
    parser.add_argument("reference_image", type=Path, nargs="?", help="Reference image for face_all.")
    args = parser.parse_args()
    if (args.prediction_type == "face_all") != (args.reference_image is not None):
        parser.error("Supply a reference image for face_all only.")

    print(f"Prediction server: {args.server}", file=sys.stderr, flush=True)
    try:
        url = prediction_url(args.server, args.prediction_type, args.env_file)
        result = predict(url, args.prediction_type, args.input, args.reference_image, args.jpn_verification)
    except requests.exceptions.Timeout:
        parser.exit(1, "Prediction request timed out.\n")
    except requests.exceptions.RequestException:
        parser.exit(1, "Prediction request failed. Check connectivity to the selected server.\n")
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")
    json.dump(result, sys.stdout, indent=2)
    print()


if __name__ == "__main__":
    main()
