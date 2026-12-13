# Maintainer: MCbabel <https://github.com/MCbabel>
pkgname=steam-manifest-downloader
pkgver=2.0.0
pkgrel=1
pkgdesc="Download Steam game depots and manifests with a native desktop app"
arch=('x86_64')
url="https://github.com/MCbabel/Steam-Manifest-Downloader"
license=('GPL-2.0-or-later')
depends=(
  'gcc-libs'
  'glibc'
  'libxkbcommon'
  'hicolor-icon-theme'
)
optdepends=(
  'vulkan-driver: hardware accelerated rendering'
  'xdg-desktop-portal: file and folder dialogs'
  'zenity: file and folder dialogs without a desktop portal'
)
options=(!lto)
makedepends=(
  'rust'
  'cargo'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('d69501aa68670dfbf94c517c2b55178734d8139599dc5af5dadba28181a9c78e')

prepare() {
  cd "Steam-Manifest-Downloader-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "Steam-Manifest-Downloader-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export SMD_BUILD_CHANNEL=stable
  export SMD_BUILD_DATE="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
  cargo build --release --frozen -p smd-gui
}

package() {
  cd "Steam-Manifest-Downloader-${pkgver}"

  install -Dm755 "target/release/steam-manifest-downloader" "${pkgdir}/usr/bin/${pkgname}"

  install -Dm644 "assets/icon.png" "${pkgdir}/usr/share/icons/hicolor/256x256/apps/${pkgname}.png"

  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/${pkgname}.desktop" <<EOF
[Desktop Entry]
Categories=Utility;Game;
Exec=${pkgname}
Icon=${pkgname}
Name=Steam Manifest Downloader
Type=Application
Terminal=false
Comment=Download Steam game depots and manifests
EOF
}
