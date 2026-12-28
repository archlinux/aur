# Maintainer: willow <willow@purring.fyi>

_pkgname=foreman
pkgname=foreman-bin
pkgver=1.7.3
pkgrel=3
pkgdesc='Toolchain manager for Roblox projects'
arch=('aarch64' 'x86_64')
url='https://github.com/Roblox/foreman'
license=('MIT')
depends=('bzip2' 'glibc' 'libgcc' 'openssl-3')
makedepends=('unzip')
provides=("${_pkgname}=${pkgver}")
conflicts=($_pkgname)
source_aarch64=("${_pkgname}-${pkgver}-aarch64.zip::${url}/releases/download/v${pkgver}/foreman-linux-arm64.zip")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.zip::${url}/releases/download/v${pkgver}/foreman-linux-x86_64.zip")
b2sums_aarch64=('7d2fffb5448cc6168cb537868a7d1704de623df0ad943f9a6baae8f49a5fa245ea57f4d170e4c062e5a5c16c5bf9f6d15360fa6d7ab2180c6d26758b95cf66cd')
b2sums_x86_64=('d2bc812eb24f25ab2fe6428ef53c779cd2756b7d72a31708a5b924b98d867ce6e78bff7d40776406d5dd3c2acbb46094a5ddf9ffa1dd6d9747368159ba310b70')

prepare() {
    unzip -q -o -j "${_pkgname}-${pkgver}-${CARCH}.zip"
}

package() {
    install -Dm755 -t "${pkgdir}/usr/bin" $_pkgname
}
