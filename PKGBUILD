# Maintainer: Debba <andrea@tabularis.dev>
# Shared by tabularis-bin (stable) and tabularis-nightly-bin: aur.yml rewrites
# pkgname, pkgver, pkgdesc, _tag and _debver per channel before publishing.
pkgname=tabularis-bin
_pkgname=tabularis
pkgver=0.38.0
pkgrel=1
_tag=v0.38.0
_debver=0.38.0
pkgdesc="SQL workspace for MySQL/MariaDB, SQLite and PostgreSQL, with 30+ additional drivers via plugins"
arch=('x86_64')
url="https://github.com/TabularisDB/tabularis"
license=('Apache-2.0')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
depends=('webkit2gtk-4.1' 'gtk3' 'libappindicator-gtk3' 'openssl' 'libsecret')
source=("${_pkgname}_${_debver}_amd64.deb::${url}/releases/download/${_tag}/${_pkgname}_${_debver}_amd64.deb")
sha256sums=('7da5bbf0b914c9a41c075469b8d80a3c9e9855a0e94133eced7b1a17e69c00d0')

package() {
    bsdtar -xf data.tar.* -C "${pkgdir}"
}
