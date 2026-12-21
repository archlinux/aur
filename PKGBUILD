# Maintainer: czyt <czytcn@gmail.com>

pkgname=ming-cli-bin
pkgver=0.1.23
pkgrel=1
pkgdesc="Command-line client and daemon for MingHub"
arch=('x86_64' 'aarch64')
url="https://ca-x.github.io/minghub-web/"
license=('GPL-3.0-only')
depends=('gcc-libs' 'glibc')
provides=('ming-cli')
conflicts=('ming-cli' 'ming-cli-git')
options=('!strip' '!debug')

_releases_url="https://github.com/ca-x/minghub-web/releases/download/ming-v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_releases_url}/ming-cli-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_releases_url}/ming-cli-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('e5c1471d973bfad54cc6ccc307c8a38edc65dc7cfa6b6a218b2f964ff4b22dd8')
sha256sums_aarch64=('7e05176b79c9a8c993947d0138c7442a060f6581879b66ea21600972a7f948c2')

package() {
    install -Dm755 "${srcdir}/ming-cli" "${pkgdir}/usr/bin/ming-cli"
}
