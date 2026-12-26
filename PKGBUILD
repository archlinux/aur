# Maintainer: czyt <czytcn@gmail.com>

pkgname=ming-cli-bin
pkgver=0.1.40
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
sha256sums_x86_64=('9a032ebf0350d6d6f358582e2025932ff8b99c83e56bd99ec60602006b4f3aa8')
sha256sums_aarch64=('509920719c5ce4520998709c3fb25e2b37f3b3ecd22a6dc0728432c218fb3d1b')

package() {
    install -Dm755 "${srcdir}/ming-cli" "${pkgdir}/usr/bin/ming-cli"
}
