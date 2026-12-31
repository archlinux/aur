# Maintainer: Sheyiyuan <https://github.com/Sheyiyuan>
pkgname=rakka-runner
pkgver=0.1.0rc3
_tag=v0.1.0-rc.3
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
  'krunner: KDE Plasma Overview and KRunner D-Bus search integration'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${_tag}.tar.gz")
sha256sums=('a59bc0578e0e430fec9651b293c0985443b4cfe38f2ba6b45a53e6c494206a7f')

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
  install -Dm644 "packaging/krunner/rakka-runner.desktop" "${pkgdir}/usr/share/krunner/dbusplugins/rakka-runner.desktop"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "assets/icons/lucide/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-LUCIDE"
  install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
