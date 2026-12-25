# Maintainer: Debba <andrea@tabularis.dev>
# Shared by tabularis-bin (stable) and tabularis-nightly-bin: aur.yml rewrites
# pkgname, pkgver, pkgdesc, _tag and _debver per channel before publishing.
pkgname=tabularis-nightly-bin
_pkgname=tabularis
pkgver=0.38.1.nightly2
pkgrel=1
_tag=nightly-20261225-73d640b
_debver=0.38.1-2
pkgdesc="SQL workspace for MySQL/MariaDB, SQLite and PostgreSQL, with 30+ additional drivers via plugins (nightly build)"
arch=('x86_64')
url="https://github.com/TabularisDB/tabularis"
license=('Apache-2.0')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
depends=('webkit2gtk-4.1' 'gtk3' 'libappindicator-gtk3' 'openssl' 'libsecret')
source=("${_pkgname}_${_debver}_amd64.deb::${url}/releases/download/${_tag}/${_pkgname}_${_debver}_amd64.deb")
sha256sums=('8814e232aae346a07bff5b79e7c48c00acf532d6184f20e41aecc7b95680032b')

package() {
    bsdtar -xf data.tar.* -C "${pkgdir}"
}
