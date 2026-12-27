# Maintainer: hellopoisonx <x1665341912@gmail.com>

pkgname=lilt-qqmusic-bin
pkgver=0.8.2
pkgrel=1
pkgdesc="Third-party native desktop client for QQ Music built with MyGo"
arch=('x86_64' 'aarch64')
url="https://github.com/Amamiya23/Lilt"
license=('AGPL-3.0-only')
depends=(
  'alsa-lib'
  'gtk4'
  'libpulse'
  'libsecret'
)
optdepends=(
  'gtk4-layer-shell: Wayland layer-shell support'
  'libayatana-appindicator: system tray icon'
  'gnome-keyring: Secret Service backend for credential storage'
  'kwallet: KWallet Secret Service backend for credential storage (Plasma 6)'
)
provides=('lilt-qqmusic')
conflicts=('lilt-qqmusic' 'lilt-qqmusic-git' 'lilt-qqmusic-commit-bin' 'lilt-qqmusic-nightly-bin')
options=('!strip' '!debug')

source_x86_64=(
  "lilt-${pkgver}-linux-amd64.tar.gz::${url}/releases/download/v${pkgver}/lilt-${pkgver}-linux-amd64.tar.gz"
)
source_aarch64=(
  "lilt-${pkgver}-linux-arm64.tar.gz::${url}/releases/download/v${pkgver}/lilt-${pkgver}-linux-arm64.tar.gz"
)
sha256sums_x86_64=('df02abde4378fcf6b37a00ea4371208226b8d7544c7f0337d893d285be16969a')
sha256sums_aarch64=('32cb14461ae7ed8b6a3b66c4859a3dfad301266e0521421ded6fecc72288c907')

package() {
  cd "${srcdir}"

  install -Dm755 lilt "${pkgdir}/usr/bin/lilt"
  install -Dm644 lilt.desktop "${pkgdir}/usr/share/applications/lilt.desktop"
  install -Dm644 lilt.png "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/lilt.png"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 THIRD_PARTY_NOTICES.md "${pkgdir}/usr/share/doc/${pkgname}/THIRD_PARTY_NOTICES.md"
}
