# Maintainer: nlsdt <nlsdt@archlinuxcn.org>

pkgname=vuetorrent
pkgver=2.42.0
pkgrel=1
pkgdesc="The sleekest looking WEBUI for qBittorrent made with Vuejs!"
arch=('any')
url="https://github.com/VueTorrent/VueTorrent"
license=('GPL-3.0-only')
makedepends=('nodejs' 'npm')
optdepends=('qbittorrent: qBittorrent WebUI host'
            'qbittorrent-nox: qBittorrent headless WebUI host')
install=vuetorrent.install
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/VueTorrent/VueTorrent/archive/refs/tags/v${pkgver}.tar.gz")
sha512sums=('16da9a887ba3ef1dc17c21fd9d406aa8fa105ef95114ee2f7a4198752046f034aa9a379983a9486739267ef0b686ebe5ca1e0a05297f20d6051a931832cafd1f')

build() {
  cd "VueTorrent-${pkgver}"
  npm ci
  npm run build
}

package() {
  cd "VueTorrent-${pkgver}/vuetorrent"
  find . -type f -exec install -Dm644 '{}' "${pkgdir}/usr/share/vuetorrent/{}" \;
}
