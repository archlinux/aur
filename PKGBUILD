# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-verl
_pkgname=verl
pkgver=0.9.1
pkgrel=1
pkgdesc="Volcano Engine Reinforcement Learning for LLMs"
arch=('any')
url="https://github.com/volcengine/verl"
license=('Apache-2.0')
depends=(
    'python'
    'python-accelerate'
    'python-codetiming'
    'python-datasets'
    'python-dill'
    'python-fastapi'
    'python-hydra-core'
    'python-numpy'
    'python-pandas'
    'python-peft'
    'python-pyarrow'
    'pybind11'
    'python-pylatexenc'
    'python-ray'
    'python-aiohttp'
    'python-aiohttp-cors'
    'python-cachetools'
    'python-colorful'
    'python-filelock'
    'python-grpcio'
    'python-huggingface-hub'
    'python-omegaconf'
    'python-opencensus'
    'python-opentelemetry-sdk'
    'python-opentelemetry-exporter-prometheus'
    'python-opentelemetry-proto'
    'python-prometheus_client'
    'python-smart-open'
    'python-virtualenv'
    'py-spy'
    # The public py-spy binary links libunwind but declares it only for building.
    'libunwind'
    'python-torchdata'
    'python-tensordict'
    'python-transfer-queue>=0.1.10'
    'python-tqdm'
    'python-transformers'
    'python-wandb'
    'python-packaging'
    'python-orjson'
    'python-pillow'
    'python-psutil'
    'python-pydantic'
    'python-pytorch'
    'python-regex'
    'python-requests'
    'python-safetensors'
    'tensorboard'
    'uvicorn'
    'python-yaml'
)
makedepends=(
    # Public pyvers/tensordict recipes use pip without declaring their installer.
    'python-pip'
    # Hydra's public build still imports the removed setuptools resource API.
    'python-pkg-resources'
    'python-build'
    'python-installer'
    'python-wheel'
    'python-setuptools'
)
checkdepends=(
    'python-megatron-core'
    'python-msgspec'
    'python-pytest'
    'python-pytest-asyncio'
    'python-pytest-rerunfailures'
    'python-sympy'
    'python-tokenizers'
)
optdepends=(
    'python-pytest: test extra'
    'python-pre-commit: test extra'
    'python-pytest-asyncio: test extra'
    'python-pytest-rerunfailures: test extra'
    'python-mathruler: geo extra'
    'python-torchvision: geo extra'
    'python-qwen-vl-utils: geo extra'
    'python-liger-kernel: gpu extra'
    'python-flash-attn: gpu extra'
    'python-clearml: ClearML experiment tracking backend'
    'python-compressed-tensors: compressed-model quantization backend'
    'python-cupy: CUDA array backend helpers'
    'python-einops: tensor rearrangement for NPU and CPU padding fallbacks'
    'python-mlflow: MLflow experiment tracking backend'
    'python-modelscope: ModelScope model loading integration'
    'python-nvidia-ml-py: NVIDIA device monitoring'
    'python-msgspec: vLLM backend serialization helpers'
    'python-nixl: NIXL checkpoint transfer backend'
    'python-nvidia-modelopt: NVIDIA model optimization backend'
    'python-nvtx: NVTX profiling support'
    'python-openai: generation-server client support'
    'python-flashinfer: FlashInfer quantization integration'
    'python-pyzmq: vLLM and checkpoint-engine transport'
    'python-sympy: symbolic PRIME reward grading'
    'python-trackio: Trackio experiment tracking backend'
    'python-transformer-engine: Megatron FP8 backend'
    'python-triton: GPU quantization helpers'
    'python-math-verify: math extra'
    'python-vllm: vllm extra'
    'python-sglang: sglang extra'
    'python-trl: trl extra'
    'python-mbridge: mcore extra'
    'python-megatron-core: Megatron training and checkpoint backend'
    'python-tensorrt-llm: trtllm extra'
)
source=(
    "$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
    'python314-multiprocessing-timeout.patch'
    'validate-target-modules-before-io.patch'
    'backend-independent-logits.patch'
    'lazy-vllm-server.patch'
    'cpu-checkpoint-rng.patch'
    'lazy-replica-cpu-device.patch'
    'hydra-python314-cli.patch'
    'megatron-version-gate.patch'
    'megatron-fsdp-wrapper-types.patch'
)
sha256sums=(
    'cef878a5ccc98491dd33af8aed0572ce44bae8e81d95897d8c4ba23e2b68a218'
    'eabc2ab2ff44603d203713c9e3541d0d55056280241c5ca58f75df255e9a01c5'
    '89cb0ad97c1d71087fc0b919e682a2973b48679aaa95a8ea77151451ab2b80ed'
    '4ba376fb42bfb6eca4e83aff8d8e77454ae54c8ff7a2bab29f3ab4947464746a'
    'b0602f93bfaba6b1089507228bc2647012a74d0945a263a4eacb84de5a95cdd2'
    'd7abd818e7d9c7640a42ab1ef518804397ebcea9036640fe1650a4ad5485ce89'
    'af7c13458f3d0d78aabafeae42dda0d5b5bfb944c77afaadad2c58c3d93f32f9'
    '141cf04467022475e9da09be3e0abbdd5996bbdd6be926e9a7c767c4bf47c70b'
    'a5de3f410e20c0cc0107453b0dc8c354bf35844bda18a525c964fd360a5ba0e5'
    'c237021764eea25315600001565524d6c44fa1838ea635142e5d63645b9ad7cf'
)

prepare() {
    cd "$srcdir/$_pkgname-$pkgver"

    patch -Np1 -i "$srcdir/python314-multiprocessing-timeout.patch"
    patch -Np1 -i "$srcdir/validate-target-modules-before-io.patch"
    patch -Np1 -i "$srcdir/backend-independent-logits.patch"
    patch -Np1 -i "$srcdir/lazy-vllm-server.patch"
    patch -Np1 -i "$srcdir/cpu-checkpoint-rng.patch"
    patch -Np1 -i "$srcdir/lazy-replica-cpu-device.patch"
    patch -Np1 -i "$srcdir/hydra-python314-cli.patch"
    # Import Megatron 0.12-only helpers after their version gate so that the
    # Megatron backend imports with the current megatron-core release.
    patch -Np1 -i "$srcdir/megatron-version-gate.patch"
    # megatron-core 0.20 exposes FullyShardedDataParallel as a factory
    # function. Use its wrapper classes for unwrapping and hook type checks.
    # The patch adds a CPU regression test for both paths.
    patch -Np1 -i "$srcdir/megatron-fsdp-wrapper-types.patch"

    # The git tag ships version/version as "$pkgver.dev"; set it to the
    # release version so the built wheel is versioned correctly.
    echo "$pkgver" > verl/version/version

    # Relax upper-bound pins that Arch's newer packages violate.
    # numpy<2.0.0 -> Arch ships numpy 2.x; tensordict<=0.10.0 -> Arch ships 0.12.x
    sed -i \
        -e 's/"numpy<2\.0\.0"/"numpy"/' \
        -e 's/"tensordict>=0\.8\.0,<=0\.10\.0,!=0\.9\.0"/"tensordict>=0.8.0"/g' \
        setup.py

    # Ship the public library, not a partial top-level tests package. The latter
    # shadows the complete source tests in Python 3.14 forkserver children.
    python - <<'PY'
from pathlib import Path
path = Path("setup.py")
text = path.read_text()
old = 'packages=find_packages(where="."),'
assert text.count(old) == 1
path.write_text(text.replace(old, 'packages=find_packages(where=".", include=("verl", "verl.*")),'))
PY

    # Upstream 0.9.1 already uses positional reshape arguments for NumPy 2.5.
}

build() {
    cd "$srcdir/$_pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

check() {
    cd "$srcdir/$_pkgname-$pkgver"

    local _check="$srcdir/check-install"
    local _site
    local _tmp="$srcdir/pytest-tmp"
    local _home="$srcdir/test-home"
    local -a _cpu_tests
    local -a _isolated_tests=()
    local -a _resource_deselects=(
        '--deselect=tests/utils/dataset/test_multiturn_sft_dataset_on_cpu.py::test_multiturn_sft_dataset'
        '--deselect=tests/utils/dataset/test_multiturn_sft_dataset_on_cpu.py::test_multiturn_sft_dataset_with_chat_template_kwargs'
        '--deselect=tests/utils/dataset/test_multiturn_sft_dataset_on_cpu.py::test_multiturn_sft_vlm_dataset_on_cpu'
        '--deselect=tests/utils/dataset/test_multiturn_sft_dataset_on_cpu.py::test_multiturn_sft_vlm_dataloader_on_cpu'
        '--deselect=tests/utils/dataset/test_rl_dataset_on_cpu.py::test_rl_dataset'
        '--deselect=tests/utils/dataset/test_rl_dataset_on_cpu.py::test_rl_dataset_with_max_samples'
        '--deselect=tests/utils/dataset/test_rl_dataset_on_cpu.py::test_image_rl_data'
        '--deselect=tests/utils/dataset/test_rl_dataset_on_cpu.py::test_video_rl_data'
    )
    rm -rf "$_check" "$_tmp" "$_home"
    mkdir -p "$_tmp" "$_home"
    python -m installer --destdir="$_check" dist/*.whl
    _site="$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')"
    mapfile -d '' _cpu_tests < <(
        find tests -type f -name 'test_*_on_cpu.py' \
            -print0 | sort -z
    )
    test "${#_cpu_tests[@]}" -gt 0
    test "${#_resource_deselects[@]}" -eq 8
    # Global stubs and session-scoped distributed initialization must not
    # contaminate other modules. Keep every original test in separate processes.
    local -a _shared_tests=()
    local _test
    for _test in "${_cpu_tests[@]}"; do
        if grep -Eq 'sys.modules|patch.dict|def _init_distributed' "$_test"; then
            _isolated_tests+=("$_test")
        else
            _shared_tests+=("$_test")
        fi
    done
    test "$((${#_shared_tests[@]} + ${#_isolated_tests[@]}))" -eq "${#_cpu_tests[@]}"
    _cpu_tests=("${_shared_tests[@]}")

    # Prove that validation imports the staged wheel, not the source checkout,
    # and that the CPU fallback is exercised without the optional CUDA module.
    VERL_CHECK_SITE="$_check$_site" PYTHONPATH="$_check$_site:$PWD" \
        python -P - <<'PY'
import os
from importlib.util import find_spec
from pathlib import Path

import verl

check_site = Path(os.environ["VERL_CHECK_SITE"]).resolve()
module_path = Path(verl.__file__).resolve()
assert module_path.is_relative_to(check_site), (module_path, check_site)
assert find_spec("flash_attn") is None
import tests
assert not Path(tests.__file__).resolve().is_relative_to(check_site), tests.__file__
assert find_spec("tests.utils.reward_score.reward_score.test_sandbox_fusion_on_cpu") is not None
print(f"STAGED WHEEL IMPORT PASS {module_path}")
PY

    # One upstream CPU fixture assumes this site-local Qwen tokenizer already
    # exists.  Supply the complete interface that its 13 offline tests use
    # (encode/decode of their four-word vocabulary), without downloading a
    # model or disabling the tests.
    HOME="$_home" python -P - <<'PY'
from pathlib import Path

from tokenizers import Tokenizer
from tokenizers.models import WordLevel
from tokenizers.pre_tokenizers import Whitespace
from transformers import AutoTokenizer, PreTrainedTokenizerFast

destination = Path.home() / "models/Qwen/Qwen2.5-0.5B-Instruct"
destination.mkdir(parents=True)
backend = Tokenizer(
    WordLevel(
        {
            "[UNK]": 0,
            "[PAD]": 1,
            "answer": 2,
            "correct": 3,
            "right": 4,
            "wrong": 5,
        },
        unk_token="[UNK]",
    )
)
backend.pre_tokenizer = Whitespace()
tokenizer = PreTrainedTokenizerFast(
    tokenizer_object=backend,
    unk_token="[UNK]",
    pad_token="[PAD]",
)
tokenizer.save_pretrained(destination)
loaded = AutoTokenizer.from_pretrained(destination, local_files_only=True)
for text in ("answer", "correct", "correct answer", "right answer", "wrong answer"):
    ids = loaded.encode(text, add_special_tokens=False)
    assert loaded.decode(ids, skip_special_tokens=True) == text
PY

    # Keep the previously failing Hydra command test and run it early.
    HOME="$_home" HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 WANDB_MODE=offline \
    PYTHONPATH="$_check$_site:$PWD" \
        python -P -m pytest -q --asyncio-mode=auto --import-mode=importlib \
        --basetemp="$_tmp/hydra-cli" \
        tests/utils/test_config_on_cpu.py

    # Guard the Python 3.14 forkserver path fixed by the timeout patch before
    # spending time on the full CPU suite.
    HOME="$_home" HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 WANDB_MODE=offline \
    PYTHONPATH="$_check$_site:$PWD" \
        python -P -m pytest -q --asyncio-mode=auto --import-mode=importlib \
        --basetemp="$_tmp/prime-math" \
        tests/utils/reward_score/test_sandbox_on_cpu.py::test_prime_math

    # Exercise every upstream CPU padding conversion against the pure-PyTorch
    # fallback before starting the complete suite.
    HOME="$_home" HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 WANDB_MODE=offline \
    PYTHONPATH="$_check$_site:$PWD" \
        python -P -m pytest -q --asyncio-mode=auto --import-mode=importlib \
        --basetemp="$_tmp/padding" \
        tests/utils/test_padding_on_cpu.py

    # Invalid pure configuration must fail before tokenizer/model filesystem
    # access.  Run the complete upstream config module as a regression gate.
    HOME="$_home" HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 WANDB_MODE=offline \
    PYTHONPATH="$_check$_site:$PWD" \
        python -P -m pytest -q --asyncio-mode=auto --import-mode=importlib \
        --basetemp="$_tmp/model-config" \
        tests/workers/config/test_model_config_on_cpu.py

    # Match upstream's complete cpu_unit_tests workflow: every *_on_cpu.py
    # module and asyncio auto mode. Collect every remaining failure in one pass.
    # Import the staged wheel first;
    # the source root remains available only for upstream test helpers.
    # Backend-independent CLI/logit helpers are factored out of server imports;
    # their complete CPU tests now run without a GPU backend installation.
    # Its custom CI image also preloads model-specific Qwen/DeepSeek/GPT-OSS
    # tokenizers and vision processors, then downloads GSM8K and Geo3K.  Deselect
    # only the 11 exact parametrized cases that require those external resources;
    # a synthetic replacement would not test their model-specific behavior.
    for _test in "${_isolated_tests[@]}"; do
        HOME="$_home" HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 WANDB_MODE=offline \
        RAY_TMPDIR="$_tmp/ray-isolated" \
        PYTHONPATH="$_check$_site:$PWD" \
            python -P -m pytest -q --asyncio-mode=auto --import-mode=importlib \
            --basetemp="$_tmp/isolated" "${_resource_deselects[@]}" "$_test"
    done

    HOME="$_home" HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 WANDB_MODE=offline \
    RAY_TMPDIR="$_tmp/ray-collect" \
    PYTHONPATH="$_check$_site:$PWD" \
        python -P -m pytest --collect-only -q --asyncio-mode=auto \
        --import-mode=importlib --basetemp="$_tmp/collect" \
        "${_resource_deselects[@]}" \
        "${_cpu_tests[@]}"

    HOME="$_home" HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 WANDB_MODE=offline \
    RAY_TMPDIR="$_tmp/ray-run" \
    PYTHONPATH="$_check$_site:$PWD" \
        python -P -m pytest -s --asyncio-mode=auto --import-mode=importlib \
        --basetemp="$_tmp/run" \
        "${_resource_deselects[@]}" \
        "${_cpu_tests[@]}"
}

package() {
    cd "$srcdir/$_pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
