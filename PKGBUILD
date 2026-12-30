pkgname=zestmate
pkgver=0.1.0
_tag=v0.1.0
pkgrel=1
pkgdesc="Animated character at the edge of a Wayland screen"
arch=('x86_64')
url="https://github.com/lemonxah/zestmate"
license=('MIT' 'Apache-2.0' 'CC0-1.0' 'MPL-2.0' 'OFL-1.1' 'LicenseRef-model1')
options=('!lto' '!debug')
depends=(
  'alsa-lib'
  'bubblewrap'
  'curl'
  'fontconfig'
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'libxkbcommon'
  'onnxruntime'
  'vulkan-icd-loader'
  'wayland'
)
optdepends=(
  'ollama: her own chat model'
  'ollama-cuda: her own chat model on an NVIDIA card'
  'ollama-rocm: her own chat model on an AMD card'
  'xdg-desktop-portal: file dialog for characters and dances'
  'xdg-utils: open links and the personality file'
  'zestwm: choice of the main monitor and the way between monitors'
)
makedepends=('cargo' 'clang' 'cmake' 'shaderc' 'vulkan-headers')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('9591c989ca57ae9e1130b7a3c32adad07852f6f5035e6cb4461a497c76474fcf')

prepare() {
  cd "$pkgname-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export GGML_NATIVE=OFF GGML_SSE42=ON GGML_AVX=ON GGML_AVX2=ON GGML_BMI2=ON GGML_FMA=ON GGML_F16C=ON
  cargo build --frozen --release
}

package() {
  cd "$pkgname-${_tag#v}"
  install -Dm755 target/release/zestmate "$pkgdir/usr/bin/zestmate"
  install -Dm644 packaging/zestmate.png "$pkgdir/usr/share/icons/hicolor/128x128/apps/zestmate.png"
  install -dm755 "$pkgdir/usr/share/applications"
  sed 's|@PROGRAM@|zestmate|; s|@ICON@|zestmate|' packaging/zestmate.desktop > "$pkgdir/usr/share/applications/zestmate.desktop"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE licences/*
}
