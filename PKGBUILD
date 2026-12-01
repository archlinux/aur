# Maintainer: Albin Alm <your-email@example.com>
pkgname=straumr-bin
pkgver=2026.12.1.49
pkgrel=1
pkgdesc='CLI tool for managing, saving, and sending HTTP requests across workspaces'
arch=('x86_64')
url='https://github.com/albinalm/Straumr'
license=('GPL-3.0-only')
provides=('straumr')
conflicts=('straumr')
options=('!debug')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/albinalm/Straumr/releases/download/v${pkgver}/straumr-${pkgver}-linux-x64.tar.gz")
sha256sums=('216878a970488566232c3c8f05efc1201548211846fadc9ca6655cccaac7f33a')

package() {
    install -Dm755 straumr "${pkgdir}/usr/bin/straumr"
}
