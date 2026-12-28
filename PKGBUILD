# Maintainer: Sheyiyuan <https://github.com/Sheyiyuan>
pkgname=rakka-runner
pkgver=0.1.0rc2
_tag=v0.1.0-rc.2
pkgrel=1
pkgdesc='Fast Wayland-native application and file launcher built with tiny-skia, cosmic-text, and koakuma'
arch=('x86_64' 'aarch64')
url='https://github.com/Sheyiyuan/rakka'
license=('GPL-3.0-or-later')
depends=('wayland' 'libxkbcommon' 'fontconfig' 'xdg-utils')
makedepends=('cargo')
optdepends=(
  'pachyuri: Pachyuri file manager and matching pastel/chibi file icon themes'
  'fcitx5: CJK input method support via Wayland text-input-v3'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${_tag}.tar.gz")
sha256sums=('331b570749ca1397629e40d7e1c678ae93ab8ddce58b4c0e5bd6dd15fb149c73')

prepare() {
  cd "rakka-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "rakka-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "rakka-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen
}

package() {
  cd "rakka-${_tag#v}"
  install -Dm755 "target/release/rakka" "${pkgdir}/usr/bin/rakka"
  install -Dm644 "assets/com.sheyiyuan.rakka.desktop" "${pkgdir}/usr/share/applications/com.sheyiyuan.rakka.desktop"
  install -Dm644 "assets/icons/com.sheyiyuan.rakka.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/com.sheyiyuan.rakka.svg"
  install -Dm644 "assets/systemd/rakka.service" "${pkgdir}/usr/lib/systemd/user/rakka.service"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "assets/icons/lucide/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-LUCIDE"
  install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
