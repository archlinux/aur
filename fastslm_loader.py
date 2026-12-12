# Maintainer: lucas007 <lucaszhou007@163.com>
"""Drop-in loader for the fastslm-rocm-git AUR package.

The upstream repository ships research code only (no installer, no CLI, no
weights). This module is the packaging layer's "one-stop" helper: it fetches
the official weights, assembles the packaged ``models.model.FastSLM`` class
and gives you a single ``transcribe()`` call.

Why the custom assembly instead of ``AutoModelForCausalLM.from_pretrained(
..., trust_remote_code=True)`` from the HF model card? The model card's
custom code was written against transformers 4.53, and transformers 5.x
rejects its nested-Qwen ``tie_weights`` (``Qwen3ForCausalLM has no attribute
embed_tokens``). The packaged class itself is fine — we load the very same
safetensors into it (verified: 1476/1476 tensors, missing=0 unexpected=0),
so no compatibility patch to upstream code is needed.

Typical use::

    from fastslm_loader import FastSLMInference
    asr = FastSLMInference()                 # weights auto-download on first run
    print(asr.transcribe("/path/to/audio.wav"))

Weights are cached under ``$HF_HOME`` (or the huggingface default), never
under ``/data``.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Union

import torch
from safetensors.torch import load_file
from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer
from peft import LoraConfig, get_peft_model

from models.model import FastSLM, SpeechEncoder, LANGUAGES

DEFAULT_REPO = "okestro-ai-lab/FastSLM-ASR"

_TASK_TOKEN = {
    "asr": "<|ASR|>",
    "ast": "<|AST|>",
    "ssum": "<|SSUM|>",
    "sqqa": "<|SQQA|>",
}


class FastSLMInference:
    """Load FastSLM-ASR once, then transcribe any number of audio files.

    Parameters
    ----------
    repo : str
        Hugging Face repo id (default ``okestro-ai-lab/FastSLM-ASR``).
    cache_dir : str or Path, optional
        Override the weight cache location. By default the Hugging Face Hub
        cache under ``$HF_HOME`` is used.
    device : str
        ``"cuda"`` (default, ROCm maps to it) or ``"cpu"``.
    verbose : bool
        Print loading/generation progress to stdout.
    """

    def __init__(
        self,
        repo: str = DEFAULT_REPO,
        cache_dir: Union[str, Path, None] = None,
        device: str = "cuda",
        verbose: bool = False,
    ) -> None:
        self.repo = repo
        self.device = device if device != "cuda" or torch.cuda.is_available() else "cpu"
        self.verbose = verbose
        self.model_dir = self._download(repo, cache_dir)
        self.model = self._load_model(self.model_dir)

    # ------------------------------------------------------------------
    # internal helpers
    # ------------------------------------------------------------------
    def _log(self, *args) -> None:
        if self.verbose:
            print(*args, flush=True)

    def _download(self, repo: str, cache_dir) -> Path:
        from huggingface_hub import snapshot_download

        self._log(f"[fastslm] weights: {repo} (cache: {cache_dir or os.environ.get('HF_HOME', 'HF default')})")
        path = snapshot_download(
            repo_id=repo,
            local_dir=str(cache_dir) if cache_dir else None,
            allow_patterns=["*.json", "*.safetensors", "*.txt", "*.jinja"],
        )
        return Path(path)

    def _load_model(self, d: Path) -> FastSLM:
        # Read config.json directly and build the Qwen3 config from its dict.
        # AutoConfig.from_pretrained(..., trust_remote_code=True) would execute
        # the repo's 4.53-era custom code and, on transformers 5.x, prompt
        # interactively ("Do you wish to run the custom code?") — unusable in
        # a CLI. for_model() needs no remote code and is non-interactive.
        raw = json.loads((d / "config.json").read_text())
        ec = raw["encoder_config"]
        llm_raw = dict(raw["llm_config"])
        llm_type = llm_raw.pop("model_type")
        lc = AutoConfig.for_model(llm_type, **llm_raw)

        # Assemble the packaged class without calling __init__: its __init__
        # would re-download the Qwen3-4B base and hit the transformers-5.x
        # tie_weights issue. The official weights already contain the full
        # base + LoRA modules.
        model = FastSLM.__new__(FastSLM)
        torch.nn.Module.__init__(model)
        model.device = self.device
        model.embed_dim = lc.hidden_size
        model.speech_dim = ec["n_state"]
        model.lora = True
        model.encoder = SpeechEncoder(
            embed_dim=lc.hidden_size,
            speech_dim=ec["n_state"],
            stage_tokens=tuple(ec["stage_tokens"]),
            compression=True,
            compression_size=ec["compression_size"],
        )
        base = AutoModelForCausalLM.from_config(lc)
        model.llm = get_peft_model(base, LoraConfig(
            r=raw["lora_r"],
            lora_alpha=raw["lora_a"],
            target_modules=raw["llm_modules"],
            lora_dropout=0.01,
            task_type="CAUSAL_LM",
        ))
        # trust_remote_code=True here only suppresses transformers' interactive
        # "run custom code?" prompt (the tokenizer files are plain Qwen2 BPE);
        # the model weights themselves are still loaded through the packaged
        # class below, not through the repo's 4.53-era custom modeling code.
        model.tokenizer = AutoTokenizer.from_pretrained(
            str(d), use_fast=False, trust_remote_code=True
        )
        special = ["<|AUDIO|>", "<|audio_bos|>", "<|audio_eos|>",
                   "<|ASR|>", "<|AST|>", "<|SSUM|>", "<|SQQA|>"] + \
                  [f"<|{v.upper()}|>" for v in LANGUAGES.values()]
        model.tokenizer.add_special_tokens({"additional_special_tokens": special})

        idx = json.loads((d / "model.safetensors.index.json").read_text())["weight_map"]
        shards = {}
        for shard in sorted(set(idx.values())):
            self._log(f"[fastslm] loading {shard}")
            shards[shard] = load_file(str(d / shard), device="cpu")
        state = {k: shards[s][k] for k, s in idx.items()}
        info = model.load_state_dict(state, strict=True)
        if info.missing_keys or info.unexpected_keys:
            raise RuntimeError(
                f"weight mismatch: missing={len(info.missing_keys)} "
                f"unexpected={len(info.unexpected_keys)}"
            )
        # Keep the checkpoint's mixed precision: LayerNorm/norm weights are
        # fp32 (upstream casts inputs with x.float()). Do NOT blanket-cast to
        # bf16; autocast at inference time handles the compute dtype.
        model.to(self.device).eval()
        self._log(
            f"[fastslm] model ready on {self.device} "
            f"({len(idx)} tensors, {sum(p.numel() for p in model.parameters()) / 1e9:.2f}B params)"
        )
        return model

    # ------------------------------------------------------------------
    # public API
    # ------------------------------------------------------------------
    def transcribe(
        self,
        audio: Union[str, Path],
        task: str = "asr",
        max_new_tokens: int = 256,
    ) -> str:
        """Transcribe ``audio`` (any ffmpeg/librosa-readable file).

        ``task`` is one of ``asr`` (transcription), ``ast`` (translation),
        ``ssum`` (summarisation) or ``sqqa`` (spoken QA), matching the
        upstream model card's task tokens.
        """
        import librosa

        token = _TASK_TOKEN.get(task.lower())
        if token is None:
            raise ValueError(f"unknown task {task!r}; choose from {sorted(_TASK_TOKEN)}")

        wav, sr = librosa.load(str(audio), sr=None)
        if sr != 16000:
            wav = librosa.resample(wav, orig_sr=sr, target_sr=16000)
        self._log(f"[fastslm] audio {audio}: {len(wav) / 16000:.2f}s @16kHz")

        audio_token = "<|audio_bos|><|AUDIO|><|audio_eos|>"
        prompt = [{"role": "user",
                   "content": f"{token}{audio_token}\nTranscribe the audio clip into text."}]
        templated = self.model.tokenizer.apply_chat_template(
            prompt, add_generation_prompt=True, tokenize=True, return_tensors="pt"
        )
        input_ids = templated["input_ids"].to(self.device)
        audio_tensor = torch.as_tensor(wav, dtype=torch.float32, device=self.device).unsqueeze(0)

        with torch.no_grad(), torch.amp.autocast("cuda", dtype=torch.bfloat16):
            output = self.model.generate(
                input_ids=input_ids,
                audio=audio_tensor,
                max_new_tokens=max_new_tokens,
                do_sample=False,
            )

        if isinstance(output, torch.Tensor):
            text = self.model.tokenizer.batch_decode(output, skip_special_tokens=True)[0]
        elif isinstance(output, (list, tuple)) and output:
            first = output[0]
            text = first if isinstance(first, str) else self.model.tokenizer.batch_decode(
                torch.as_tensor(first), skip_special_tokens=True
            )[0]
        else:
            text = str(output)
        return text.strip()


__all__ = ["FastSLMInference", "DEFAULT_REPO"]
