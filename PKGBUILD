# Maintainer: lucas007 <lucaszhou007@163.com>

# MOSS-Audio on the ROCm python stack. Upstream (OpenMOSS/MOSS-Audio) publishes
# no release tags and declares version 0.1.0 in pyproject.toml, so this is a
# true rolling -git package: _commit is pinned for reproducibility and moved
# forward by lilac (see lilac.yaml), while pkgver() derives a comparable
# version from pyproject.toml + commit count + short hash. The _commit diff
# line is what satisfies the -git AUR gate (pkgver/pkgrel-only diffs never
# pass it).
#
# Torch/torchaudio come from a python-pytorch-rocm-arch-bundle implementation
# the user picks at install time (e.g. python-pytorch-rocm-gfx90a for MI210) —
# that virtual package also provides python-torchaudio, so the upstream CUDA
# torch-runtime extra is deliberately not used.
#
# The upstream repository ships no LICENSE file, but README declares the
# models are Apache-2.0; LICENSE.Apache-2.0 (canonical text) is installed to
# /usr/share/licenses, and the umbrella-side LICENSE/LICENSES are 0BSD for
# the packaging work itself.
#
# Dependency isolation: MOSS-Audio's trust_remote_code model code targets the
# transformers 4.57.1 API and breaks on 5.x (WhisperEncoderLayer.forward()
# changed from tuple to Tensor, corrupting the audio encoder batch dim).
# Replacing the whole ROCm stack's python-transformers 5.x is not viable
# (vllm/mineru need >=5.10). Instead we install a private venv with
# --system-site-packages that reuses EVERY system pacman dependency (torch,
# torchaudio/ROCm, numpy, safetensors, ...) and shadows only the three
# tightly-coupled packages: transformers 4.57.1 + its pinned tokenizers
# 0.22.2 and huggingface-hub 0.36.2. The moss-audio-infer wrapper runs
# programs with that venv's python. System package layout stays untouched.

pkgname=moss-audio-rocm-git
_pkgname=MOSS-Audio
_commit='66326e6e0db34f036c86a76ba005efa4830c69dd'
pkgver=0.1.0.r17.g66326e6
pkgrel=4
pkgdesc='Open-source audio understanding model with HuggingFace inference CLI (ROCm python stack, git version)'
arch=('x86_64')
url='https://github.com/OpenMOSS/MOSS-Audio'
license=('Apache-2.0')
# tokenizers wheel is a manylinux x86_64 binary (abi3), so the private venv
# makes this package x86_64-only. The ROCm torch stack is x86_64 anyway.
depends=(
  'python>=3.10'
  # Virtual meta package: any python-pytorch-rocm-arch-bundle implementation
  # provides both python-pytorch and python-torchaudio (used by src/audio_io).
  'python-pytorch-rocm-arch-bundle'
  # Upstream torch-runtime extra pins torchcodec==0.9.*; torchaudio 2.11's
  # load() goes through TorchCodec, so audio input fails without it.
  'python-torchcodec'
  # Upstream pyproject.toml [project].dependencies (all reused by the venv).
  'python-numpy'
  'python-soundfile'
  'python-tiktoken'
  'python-einops'
  'python-scipy'
  'python-tqdm'
  'python-packaging'
  'python-requests'
)
optdepends=(
  # app.py (shipped only as a reference doc) is the sole consumer of these
  # demo frontends — the importable src/ library never imports them.
  'python-gradio: Gradio web demo (app.py)'
  'python-streamlit: extra demo frontends from upstream pyproject.toml'
  'ffmpeg: convert video/audio inputs to mp3 in the Gradio demo (app.py)'
)
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
provides=('moss-audio' 'python-moss-audio')
conflicts=('moss-audio')
source=(
  "moss-audio::git+https://github.com/OpenMOSS/MOSS-Audio.git#commit=$_commit"
  LICENSE.Apache-2.0
  # Pinned into the private venv; wheel URLs with real sha512 sums.
  "transformers-4.57.1-py3-none-any.whl::https://files.pythonhosted.org/packages/71/d3/c16c3b3cf7655a67db1144da94b021c200ac1303f82428f2beef6c2e72bb/transformers-4.57.1-py3-none-any.whl"
  "tokenizers-0.22.2-cp39-abi3-manylinux_2_17_x86_64.manylinux2014_x86_64.whl::https://files.pythonhosted.org/packages/2e/76/932be4b50ef6ccedf9d3c6639b056a967a86258c6d9200643f01269211ca/tokenizers-0.22.2-cp39-abi3-manylinux_2_17_x86_64.manylinux2014_x86_64.whl"
  "huggingface_hub-0.36.2-py3-none-any.whl::https://files.pythonhosted.org/packages/a8/af/48ac8483240de756d2438c380746e7130d1c6f75802ef22f3c6d49982787/huggingface_hub-0.36.2-py3-none-any.whl"
  moss-audio-infer
  moss_infer_cli.py
)
sha512sums=('SKIP'
            '2119dc201c12c69b8d63c9b0b63636e81df86cd22e3a4dfd7da8cc20a4555ced0ef388729590c407db612a492d13a38c10a544ceba749be2cbe3f5c9fe7f2e56'
            'bff27bb7e4961c8381d7709cf30fbba7d34601f47740f60df9e2cbbfa1ce51cfd41c259f809aa7bf873eeb58c4c097079c76116f2886f273de2927794a3cb3e4'
            'b2ef1f68fe7bc28e3bc7ac0c288a482c768dadecb95fa5bd65257bd95c5bdc2482cdba58a0ba90772267166ba89b3b4a6e1965e2af57e4c66d676f284c1ced45'
            'c44de84ef8a69e279ea77a8a2d35dc54a3916a28d73d84b16200b4f39d43f2eaf342d27f5d78662e693073575d75ae07488ae11886bd93e05de6359546573236'
            'SKIP'
            'SKIP')

pkgver() {
  cd "$srcdir/moss-audio"
  local _ver
  _ver=$(sed -n "s/^version *= *['\"]\([^'\"]*\)['\"].*$/\1/p" pyproject.toml | head -1)
  printf '%s.r%s.g%s' "${_ver:-0}" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "$srcdir/moss-audio"
  python -m build --wheel --no-isolation
}

package() {
  cd "$srcdir/moss-audio"
  python -m installer --destdir="$pkgdir" dist/*.whl

  # Private venv: reuses all system packages, shadows only transformers +
  # its two tightly-pinned deps. Created at build time under a fixed prefix
  # (no build-machine paths are baked in: python symlinks point at /usr/bin).
  local _venv="$pkgdir/usr/lib/$pkgname/venv"
  python -m venv --system-site-packages "$_venv"
  "$_venv/bin/python" -m pip install --no-index --no-deps \
    "$srcdir/transformers-4.57.1-py3-none-any.whl" \
    "$srcdir/tokenizers-0.22.2-cp39-abi3-manylinux_2_17_x86_64.manylinux2014_x86_64.whl" \
    "$srcdir/huggingface_hub-0.36.2-py3-none-any.whl"

  # Trim venv cruft: empty include dir and pip's fake '𝜋thon' progress name.
  rm -rf "$_venv/include"
  find "$_venv/bin" -maxdepth 1 -name '*thon' ! -name 'python*' -delete

  # Wrapper that runs infer.py (or any python program) with the venv python.
  install -Dm755 "$srcdir/moss-audio-infer" "$pkgdir/usr/bin/moss-audio-infer"
  install -Dm644 "$srcdir/moss_infer_cli.py" "$pkgdir/usr/lib/$pkgname/moss_infer_cli.py"

  # Upstream ships no license file; README declares Apache-2.0 for the models.
  install -Dm644 "$srcdir/LICENSE.Apache-2.0" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  # Upstream docs/demo source (not installed by the wheel) for reference.
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 app.py "$pkgdir/usr/share/doc/$pkgname/app.py"
}
