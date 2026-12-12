"""Ready-to-use CLI for MOSS-Audio (runs inside the package's private venv).

Without any arguments this loads the default model and runs a text-only
"Describe this audio"-style query.  An audio path and/or a custom question
can be supplied positionally.  Model choice is via --model or the
MOSS_AUDIO_MODEL_ID environment variable (see upstream src/hf_inference.py).
"""
from __future__ import annotations

import argparse
import os
import sys

from src.hf_inference import MossAudioHFInference, read_env_model_id, resolve_device


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog='moss-audio-infer',
        description='MOSS-Audio inference on the ROCm stack (private venv).',
    )
    parser.add_argument(
        'audio', nargs='?', default=None,
        help='path to a local audio file (omit for a text-only query)',
    )
    parser.add_argument(
        'prompt', nargs='?', default='Describe this audio.',
        help='question/prompt (default: "Describe this audio.")',
    )
    parser.add_argument(
        '--model', default=None,
        help='model id or local path (default: $MOSS_AUDIO_MODEL_ID or '
             'OpenMOSS-Team/MOSS-Audio)',
    )
    parser.add_argument(
        '--device', default=None,
        help='torch device, e.g. cuda:0 / cpu (default: auto-detect)',
    )
    parser.add_argument(
        '--max-new-tokens', type=int, default=1024,
        help='maximum generation length (default: 1024)',
    )
    parser.add_argument(
        '--no-sample', action='store_true',
        help='use greedy decoding instead of sampling',
    )
    args = parser.parse_args(argv)

    model_id = args.model or read_env_model_id()
    device = args.device or resolve_device()
    print(f'Loading MOSS-Audio model: {model_id} on {device} ...', file=sys.stderr)
    engine = MossAudioHFInference(
        model_name_or_path=model_id,
        device=device,
        dtype='auto',
    )
    result = engine.generate(
        args.prompt,
        audio_path=args.audio,
        max_new_tokens=args.max_new_tokens,
        do_sample=not args.no_sample,
    )
    print(result)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
