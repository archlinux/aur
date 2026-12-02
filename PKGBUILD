# Maintainer: QwerProg
pkgname=bili-tools-bin
pkgver=1.0.4
pkgrel=1
pkgdesc="A multi-functional CLI tool for Bilibili (precompiled binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/qwerprog/bili-tools"
license=('MIT')
depends=('gcc-libs')
provides=('bili-tools')
conflicts=('bili-tools' 'bili-tools-git')
options=('!debug')
source_x86_64=("bit-v${pkgver}-linux-amd64.tar.gz::https://github.com/qwerprog/bili-tools/releases/download/v${pkgver}/bit-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("bit-v${pkgver}-linux-arm64.tar.gz::https://github.com/qwerprog/bili-tools/releases/download/v${pkgver}/bit-v${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('c85c7fd28d9ffccd568a080ac394ad9da9fb47b641be5c4389881e8e7e5dc286')
sha256sums_aarch64=('32a0fc73df8be131594a2b30e555daf8b955a0ade95f81ffe8fc18064a9c02f3')
package() {
  install -Dm755 "${srcdir}/bit" "${pkgdir}/usr/bin/bit"
}
