# Maintainer: Debba <andrea@tabularis.dev>
# Shared by tabularis-bin (stable) and tabularis-nightly-bin: aur.yml rewrites
# pkgname, pkgver, pkgdesc, _tag and _debver per channel before publishing.
pkgname=tabularis-nightly-bin
_pkgname=tabularis
pkgver=0.39.1.nightly3
pkgrel=1
_tag=nightly-20270101-33e2e0c
_debver=0.39.1-3
pkgdesc="SQL workspace for MySQL/MariaDB, SQLite and PostgreSQL, with 30+ additional drivers via plugins (nightly build)"
arch=('x86_64')
url="https://github.com/TabularisDB/tabularis"
license=('Apache-2.0')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
depends=('webkit2gtk-4.1' 'gtk3' 'libappindicator-gtk3' 'openssl' 'libsecret')
source=("${_pkgname}_${_debver}_amd64.deb::${url}/releases/download/${_tag}/${_pkgname}_${_debver}_amd64.deb")
sha256sums=('d4f630d25d955ef777b8f5585666bae0fcea6e833b93109037c717bb79c6c68a')

package() {
    bsdtar -xf data.tar.* -C "${pkgdir}"
}
