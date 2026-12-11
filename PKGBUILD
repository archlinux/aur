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
# torch-runtime extra is deliberately not used. The arch-neutral variant
# co-exists with any future arch-bound MOSS-Audio build via provides/conflicts.
#
# The upstream repository ships no LICENSE file, but README declares the
# models are Apache-2.0; LICENSE.Apache-2.0 (canonical text) is installed to
# /usr/share/licenses, and the umbrella-side LICENSE/LICENSES are 0BSD for
# the packaging work itself.

pkgname=moss-audio-rocm-git
_pkgname=MOSS-Audio
_commit='66326e6e0db34f036c86a76ba005efa4830c69dd'
pkgver=0.1.0.r17.g66326e6
pkgrel=1
pkgdesc='Open-source audio understanding model with HuggingFace inference CLI (ROCm python stack, git version)'
arch=('any')
url='https://github.com/OpenMOSS/MOSS-Audio'
license=('Apache-2.0')
depends=(
  'python>=3.10'
  # Virtual meta package: any python-pytorch-rocm-arch-bundle implementation
  # provides both python-pytorch and python-torchaudio (used by src/audio_io).
  'python-pytorch-rocm-arch-bundle'
  'python-transformers'
  # Upstream pyproject.toml [project].dependencies
  'python-safetensors'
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
  # demo frontends — the importable src/ library never imports them. Keeping
  # them optional avoids dragging the AUR-only python-gradio dependency tree
  # into the official-repos-only lilac chroot.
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
)
sha512sums=('SKIP'
            '2119dc201c12c69b8d63c9b0b63636e81df86cd22e3a4dfd7da8cc20a4555ced0ef388729590c407db612a492d13a38c10a544ceba749be2cbe3f5c9fe7f2e56')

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
  # Upstream ships no license file; README declares Apache-2.0 for the models.
  install -Dm644 "$srcdir/LICENSE.Apache-2.0" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  # Upstream docs/demo source (not installed by the wheel) for reference.
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 app.py "$pkgdir/usr/share/doc/$pkgname/app.py"
}
