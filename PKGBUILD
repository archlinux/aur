# Maintainer: Albin Alm <your-email@example.com>
pkgname=straumr-bin
pkgver=2026.12.2.50
pkgrel=1
pkgdesc='CLI tool for managing, saving, and sending HTTP requests across workspaces'
arch=('x86_64')
url='https://github.com/albinalm/Straumr'
license=('GPL-3.0-only')
provides=('straumr')
conflicts=('straumr')
options=('!debug')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/albinalm/Straumr/releases/download/v${pkgver}/straumr-${pkgver}-linux-x64.tar.gz")
sha256sums=('05b2887013e07b49bb8994b076bfcf68bda35c80a28648d479a8c54fa74f824f')

package() {
    install -Dm755 straumr "${pkgdir}/usr/bin/straumr"
}
