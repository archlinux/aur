# Maintainer: czyt <czytcn@gmail.com>

pkgname=ming-cli-bin
pkgver=0.1.29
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
sha256sums_x86_64=('93751731753918b1c1c9febf2516434cfcd77cb051756a85b30f09aa14bcc669')
sha256sums_aarch64=('6be455c1f2c49378152be2ed8a2f7ed1b436ff28eaeff7a7bcae8aecb93a2491')

package() {
    install -Dm755 "${srcdir}/ming-cli" "${pkgdir}/usr/bin/ming-cli"
}
