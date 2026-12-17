# Maintainer: nyrda <nyrda@keymasq.tools>

# Built from the tag's source: the Python wheel, the Qwen worker on Vulkan
# against the llama.cpp pin in native/llama.cpp/source.json, and the overlay
# from its Cargo.lock. Every download happens before build(), with a checksum.
# The release workflow fills in the source archive's checksum, see
# packaging/aur/README.md.

pkgname=voxmasq
pkgver=0.2.1
pkgrel=1
pkgdesc='Streaming dictation for Linux with local Qwen3-ASR or hosted backends and an LLM correction pass'
arch=('x86_64')
url='https://github.com/nyrda/voxmasq'
# Voxmasq, llama.cpp and the code it links, and the overlay's Rust crates.
license=('MIT' 'Apache-2.0' 'BSD-2-Clause' 'BSD-3-Clause' 'ISC' 'Zlib' 'Unicode-3.0' 'Unlicense')
depends=(
  'fontconfig'
  'glib2'
  'glibc'
  'gtk4'
  'hicolor-icon-theme'
  'keymasq>=0.20.0'
  'libadwaita'
  'libgcc'
  'libgomp'
  'libnotify'
  'libstdc++'
  'pipewire'
  'python'
  'python-gobject'
  'python-tomlkit'
  'python-websockets'
  'vulkan-icd-loader'
  'wl-clipboard'
)
makedepends=(
  'cmake'
  'ninja'
  'python-build'
  'python-installer'
  'python-setuptools'
  'python-wheel'
  'rust'
  'shaderc'
  'spirv-headers'
  'vulkan-headers'
)
checkdepends=(
  'inter-font'
  'python-pytest'
  'python-pytest-asyncio'
)
optdepends=(
  'vulkan-radeon: qwen-local on AMD GPUs'
  'vulkan-intel: qwen-local on Intel GPUs'
  'nvidia-utils: qwen-local on NVIDIA GPUs'
  "inter-font: the overlay's typeface, instead of fontconfig's default sans-serif font"
  'pi-coding-agent: the correction pass through pi'
  'claude-code: the correction pass through Claude Code'
  'openai-codex: the correction pass through Codex'
)
# llama.cpp's Vulkan backend builds slowly and gains nothing from LTO. The
# overlay sets its own LTO in Cargo.toml.
options=('!lto')
_llama_rev=fcac19079f3f2985fe74ed845f0880e7e9a8030a
source=(
  "$pkgname-$pkgver.tar.gz::https://github.com/nyrda/voxmasq/archive/refs/tags/v$pkgver.tar.gz"
  "llama.cpp-$_llama_rev.tar.gz::https://github.com/ggml-org/llama.cpp/archive/$_llama_rev.tar.gz"
)
# CMake unpacks and patches llama.cpp itself, from the local archive.
noextract=("llama.cpp-$_llama_rev.tar.gz")
sha256sums=('2014490fd19390f84aab5180e1f1eafb2ccc3d98ac95f3b1c9a88dd027331afb'
            'a21ce74f04381068e59083495405e3aa4cc3adb790b98bce59b853d41f41de88')

_cargo() {
  CARGO_HOME="$srcdir/cargo-home" RUSTUP_TOOLCHAIN=stable cargo "$@"
}

prepare() {
  cd "$pkgname-$pkgver/native/overlay"
  _cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  cmake -S native/qwen -B "$srcdir/worker" -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DLLAMA_CPP_ARCHIVE="$srcdir/llama.cpp-$_llama_rev.tar.gz" \
    -DGGML_NATIVE=OFF \
    -DGGML_VULKAN=ON
  cmake --build "$srcdir/worker"

  (cd native/overlay && _cargo build --release --frozen)

  python -m build --wheel --no-isolation --outdir "$srcdir/dist" .
}

check() {
  cd "$pkgname-$pkgver"
  # Nothing is beside the test binary, so Inter comes from inter-font through fontconfig.
  (cd native/overlay && _cargo test --release --frozen)
  # Away from the builder's own Voxmasq and Keymasq settings.
  local home="$srcdir/check-home"
  mkdir -p "$home"
  env HOME="$home" XDG_CONFIG_HOME="$home/.config" XDG_DATA_HOME="$home/.local/share" \
    XDG_STATE_HOME="$home/.local/state" XDG_CACHE_HOME="$home/.cache" \
    python -m pytest -q -p no:cacheprovider tests
}

package() {
  cd "$pkgname-$pkgver"
  # The worker, its llama.cpp libraries, and the ggml backends, in /usr/lib/voxmasq.
  DESTDIR="$pkgdir" cmake --install "$srcdir/worker" --component worker
  install -Dm755 native/overlay/target/release/voxmasq-overlay -t "$pkgdir/usr/lib/voxmasq"
  python -m installer --destdir="$pkgdir" "$srcdir/dist/$pkgname-$pkgver-py3-none-any.whl"

  sed 's|@executable@|/usr/bin/voxmasq|' packaging/systemd/voxmasq.service \
    | install -Dm644 /dev/stdin "$pkgdir/usr/lib/systemd/user/voxmasq.service"
  sed -i 's|^Exec=voxmasq |Exec=/usr/bin/voxmasq |' \
    "$pkgdir/usr/share/applications/tools.keymasq.Voxmasq.desktop"

  local licenses="$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 LICENSE THIRD_PARTY.md native/LICENSE.qwen-asr native/LICENSE.model -t "$licenses"
  # llama.cpp's license, and those of the code it vendors. miniaudio, stb_image,
  # and subprocess.h, which libmtmd compiles in, carry theirs in the header.
  local llama="$srcdir/worker/_deps/llama_cpp-src" header
  (cd "$llama" && find LICENSE licenses vendor -type f -iname 'LICENSE*' \
    -exec install -Dm644 {} "$licenses/llama.cpp/{}" \;)
  for header in miniaudio/miniaudio.h stb/stb_image.h; do
    sed -n '/^This software is available/,$p' "$llama/vendor/$header" \
      | install -Dm644 /dev/stdin "$licenses/llama.cpp/vendor/${header%%/*}/LICENSE"
  done
  sed -n '1,/unlicense\.org/p' "$llama/vendor/sheredom/subprocess.h" \
    | install -Dm644 /dev/stdin "$licenses/llama.cpp/vendor/sheredom/LICENSE"
  for header in miniaudio stb sheredom; do
    [[ -s $licenses/llama.cpp/vendor/$header/LICENSE ]] || return 1
  done
  # The Rust standard library, also linked into the overlay: Arch's rust
  # package has its copyright report, and the license texts unless pacman
  # skips documentation, a rustup toolchain the notices in its sysroot.
  local rust=/usr/share/licenses/rust/COPYRIGHT-library.html.rustc sysroot
  sysroot=$(rustc --print sysroot)
  if [[ -f $rust ]]; then
    install -Dm644 "$rust" "$licenses/rust/COPYRIGHT-library.html"
    if compgen -G '/usr/share/doc/rustc/licenses/*.txt' >/dev/null; then
      install -Dm644 /usr/share/doc/rustc/licenses/*.txt -t "$licenses/rust/licenses"
    fi
  elif [[ -f $sysroot/share/doc/rust/COPYRIGHT ]]; then
    install -Dm644 "$sysroot"/share/doc/rust/{COPYRIGHT,LICENSE-APACHE,LICENSE-MIT} -t "$licenses/rust"
  else
    warning "No license notices of the Rust standard library found"
  fi
  # The crates linked into the overlay.
  (cd native/overlay && _cargo metadata --format-version 1 --frozen \
    --filter-platform "$(rustc -vV | sed -n 's/^host: //p')") \
    | python packaging/aur/crate-licenses.py "$licenses/crates"
}
