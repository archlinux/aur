# Maintainer: czyt <czytcn@gmail.com>

pkgname=ming-cli-bin
pkgver=0.1.15
pkgrel=1
pkgdesc="Command-line client and daemon for MingHub"
arch=('x86_64' 'aarch64')
url="https://github.com/ca-x/minghub"
license=('GPL-3.0-only')
depends=('gcc-libs' 'glibc')
provides=('ming-cli')
conflicts=('ming-cli' 'ming-cli-git')
options=('!strip' '!debug')

_releases_url="https://github.com/ca-x/minghub/releases/download/ming-v${pkgver}"
source=("LICENSE-${pkgver}::https://raw.githubusercontent.com/ca-x/minghub/ming-v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_releases_url}/ming-cli-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_releases_url}/ming-cli-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('031984f4980d372640500bb88d421e2c5b5c17ad416c3d052e065fd7f7731367')
sha256sums_aarch64=('ba1dad91be48071882e02aea7240deec57a45f07ec53109ccec3a3f2ab10de5b')

package() {
    install -Dm755 "${srcdir}/ming-cli" "${pkgdir}/usr/bin/ming-cli"
    install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
