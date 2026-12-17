pkgname=vleer
pkgver=0.4.0
pkgrel=1
pkgdesc='Music, but without the subscription'
arch=('x86_64' 'aarch64')
url='https://vleer.app'
license=('AGPL-3.0-only')
depends=('alsa-lib' 'libpipewire' 'fontconfig' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader')
makedepends=('cargo' 'clang' 'git')
optdepends=('wayland: Wayland support')
conflicts=('vleer-bin' 'vleer-nightly-bin' 'vleer-git')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/vleerapp/vleer/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('c4f821f89969cd2d4e64b32223516ebbce4cee43223c4ebec9c19f2ae6f1d7d0')

prepare() {
  cd "vleer-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
  sed -i "0,/^version = \".*\"$/s//version = \"${pkgver}\"/" Cargo.toml
}

build() {
  cd "vleer-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo build --profile dist --offline -p vleer
}

package() {
  cd "vleer-${pkgver}"

  install -Dm755 target/dist/vleer "${pkgdir}/usr/bin/vleer"
  for size in 128 256 512; do
    install -Dm644 "assets/images/icon-${size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/vleer.png"
  done
  install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/vleer.desktop" <<DESKTOP
[Desktop Entry]
Type=Application
Name=Vleer
Comment=Music, but without the subscription.
Exec=vleer %U
Icon=vleer
Terminal=false
Categories=AudioVideo;Audio;Player;
StartupWMClass=vleer
DESKTOP
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
