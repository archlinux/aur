# Maintainer: Albin Alm <your-email@example.com>
pkgname=straumr-bin
pkgver=2026.12.3.51
pkgrel=1
pkgdesc='CLI tool for managing, saving, and sending HTTP requests across workspaces'
arch=('x86_64')
url='https://github.com/albinalm/Straumr'
license=('GPL-3.0-only')
provides=('straumr')
conflicts=('straumr')
options=('!debug')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/albinalm/Straumr/releases/download/v${pkgver}/straumr-${pkgver}-linux-x64.tar.gz")
sha256sums=('7e88d415918c2f7e7a29fb867ac8a8e90c78ebb30b0afc19d14c777e8745ae69')

package() {
    install -Dm755 straumr "${pkgdir}/usr/bin/straumr"
}
