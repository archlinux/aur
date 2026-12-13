# Maintainer: lucas007 <lucaszhou007@163.com>
#
# Unsloth (2x faster LLM fine-tuning) on the ROCm python stack.
#
# Upstream now ships three layers in one repo: the `unsloth/` library, the
# `unsloth_cli/` Typer CLI and the `studio/` FastAPI + frontend web app.
# This package installs ONLY the library. The Studio is a separate build
# (unsloth-studio-rocm-gfx90a-updater) and its CLI/server dependencies
# (typer, pydantic, json5, structlog, ...) are not needed by `import
# unsloth`. Both directories are stripped in prepare(); the resulting wheel
# is pure Python (arch=any) and the Triton kernels are JIT-compiled at
# runtime, so no HIP build step is involved.
#
# torch/ROCm come from virtual packages the user picks at install time:
#   python-pytorch-rocm-arch-bundle  (torch/torchvision/torchaudio/triton)
#   python-rocm-arch-bundle          (ROCm SDK libraries + amdsmi)
# e.g. python-pytorch-rocm-gfx90a + python-rocm-gfx90a on MI210/gfx90a.
#
# The AUR-only training dependencies (unsloth-zoo, trl, accelerate,
# transformers, peft, einops, tokenizers) are declared under their AUR
# names; the umbrella repo carries chroot-only shadow builds of them for
# lilac (repo_depends), never published as new AUR packages.
#
# bitsandbytes and the other optional kernels are NOT hard dependencies:
# unsloth falls back to its own NF4 shim and imports them lazily. Verified:
# `import unsloth` succeeds with every optdepends entry absent.
#
# pkgver follows unsloth/_version.py (the wheel's own version source);
# upstream's git tags are Studio releases (v0.1.9xx-beta) and do not track
# the library version.

_commit='d42b2e35c3fa45c2b1017ecbe5898c3c81d46c8c'
pkgname=unsloth-rocm-git
pkgver=2026.12.8.r19030.gd42b2e3
pkgrel=1
pkgdesc='2x faster LLM fine-tuning (Unsloth library, ROCm python stack)'
arch=('any')
url='https://github.com/unslothai/unsloth'
license=('Apache-2.0')
depends=(
  'python'
  'python-pytorch-rocm-arch-bundle'
  'python-rocm-arch-bundle'
  # Imported by `import unsloth` (direct imports / unsloth_zoo).
  'python-unsloth-zoo'
  'python-transformers'
  'python-tokenizers'
  'python-peft'
  'python-accelerate'
  'python-trl'
  'python-datasets'
  'python-einops'
  'python-huggingface-hub'
  'python-safetensors'
  'python-sentencepiece'
  'python-numpy'
  'python-tqdm'
  'python-psutil'
  'python-packaging'
  'python-msgspec'
  'python-protobuf'
  'python-typing_extensions'
  'python-filelock'
  'python-regex'
  'python-pillow'
  'python-requests'
  'python-certifi'
  # imported at import time by unsloth_zoo.temporary_patches
  'python-yaml'
)
optdepends=(
  'python-bitsandbytes: 8-bit optimizers / LLM.int8 (4-bit QLoRA uses Unsloth NF4 otherwise)'
  'python-torchao: torchao kernels and FP8 paths'
  'python-cut-cross-entropy: fused linear cross-entropy loss'
  'python-diffusers: diffusion model fine-tuning'
  'python-sentence-transformers: embedding model support'
  'python-hf-transfer: faster Hugging Face downloads'
  'python-compressed-tensors: compressed-tensors checkpoints'
  'python-vllm-rocm-arch-bundle: vLLM rollout integration for RL'
  'python-torchcodec: audio/video decoding'
  'python-soundfile: audio datasets'
  'python-librosa: audio feature extraction'
  'python-openai: OpenAI-compatible evaluation helpers'
  'python-nest-asyncio: nested event-loop support for OpenEnv EnvClient async scripts (guarded import)'
  'ipython: interactive-shell integration'
)
makedepends=(
  'git'
  'python-build'
  'python-installer'
  'python-setuptools'
  'python-setuptools-scm'
  'python-wheel'
)
# Same tree as the AUR python-unsloth (full Studio package): co-installing
# both would overwrite site-packages/unsloth/. Providing the name lets
# dependents pick either implementation.
provides=("python-unsloth=$pkgver")
conflicts=('python-unsloth')
source=(
  # Pin by commit: unsloth has no library tags. lilac's pre_build moves
  # _commit to the newest main-branch sha; the _commit diff line also
  # satisfies the AUR gate's VCS rule.
  "unsloth::git+https://github.com/unslothai/unsloth.git#commit=$_commit"
)
sha512sums=('SKIP')

pkgver() {
  cd "$srcdir/unsloth"
  # __version__ is a literal in unsloth/_version.py (2026.M.D scheme).
  # Append the revision count and sha so every commit produces a new pkgver.
  local _ver
  _ver=$(sed -n "s/^__version__ *= *['\"]\([^'\"]*\)['\"].*$/\1/p" \
    unsloth/_version.py)
  printf '%s.r%s.g%s' "${_ver:-0}" \
    "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$srcdir/unsloth"

  # Upstream pins its exact build tools for reproducible release wheels.
  # Relax to Arch's versions (they must satisfy the >= floors).
  sed -i \
    -e 's/setuptools==84\.1\.0/setuptools>=84.1.0/' \
    -e 's/setuptools==82\.0\.1/setuptools>=82.0.1/' \
    -e 's/setuptools-scm==9\.2\.2/setuptools-scm>=9.2.2/' \
    pyproject.toml

  # Library-only wheel: drop the CLI entry point and the unsloth_cli/ and
  # studio/ package data. `unsloth*` in packages.find would also match
  # unsloth_cli, hence the explicit "unsloth" + "unsloth.*" pair. The
  # package-data edits are scoped to their own TOML section so the
  # identically named [project.optional-dependencies] extras stay intact.
  # Every substitution asserts, so a lilac auto-update that changes the
  # upstream layout fails the build instead of silently shipping Studio.
  python - <<'PY'
import re
from pathlib import Path

p = Path('pyproject.toml')
s = p.read_text()

include = 'include = ["unsloth*", "unsloth_cli*", "studio", "studio.backend*"]'
assert include in s, 'packages.find include changed upstream'
s = s.replace(include, 'include = ["unsloth", "unsloth.*"]')

scripts = '\n[project.scripts]\nunsloth = "unsloth_cli:app"\n'
assert scripts in s, '[project.scripts] block changed upstream'
s = s.replace(scripts, '\n')

start = s.index('[tool.setuptools.package-data]')
end = s.index('\n[', start + 1)
head, section, tail = s[:start], s[start:end], s[end:]

section, n = re.subn(r'\nunsloth_cli = \[[^\]]*\]', '', section)
assert n == 1, 'unsloth_cli package-data entry changed upstream'
section, n = re.subn(r'\nstudio = \[\n(?:    .*\n)*?\]', '', section)
assert n == 1, 'studio package-data entry changed upstream'

p.write_text(head + section + tail)
PY
}

build() {
  cd "$srcdir/unsloth"
  python -m build --wheel --no-isolation
}

package() {
  cd "$srcdir/unsloth"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  cat > "$pkgdir/usr/share/doc/$pkgname/NOTE" <<'EOF'
This package installs the `unsloth` library only (import unsloth,
FastLanguageModel, FastModel). The upstream Studio web app and the
`unsloth` Typer CLI are separate builds: unsloth-studio-rocm-gfx90a-updater
and the AUR python-unsloth package. Training kernels are JIT-compiled by
Triton on first use; there is no prebuilt HIP artifact.

ROCm stack: install an implementation of the virtual bundles first, e.g.
  pacman -S python-pytorch-rocm-gfx90a python-rocm-gfx90a
Quantization without python-bitsandbytes uses Unsloth's own NF4 kernels.
EOF
}
