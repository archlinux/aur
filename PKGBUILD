# Maintainer: clague <clague [at] clague [dot] moe>

pkgname=linux-tomorin-builder
pkgver=0.1.0
pkgrel=1
pkgdesc="Build and optimize custom linux-tomorin Arch kernel with modprobed-db union and Clang AutoFDO/Propeller PGO"
arch=('any')
url="https://github.com/clague/linux-tomorin"
license=('MIT')
depends=(
    'bash'
    'coreutils'
    'git'
    'python'
    'pacman-contrib'
    'gnupg'
    'clang'
    'lld'
    'llvm'
    'perf'
    'zstd'
)
makedepends=('make')
optdepends=(
    'modprobed-db: record loaded kernel modules for union/prune config'
    'llvm-propeller: optional Propeller post-link layout optimization'
    'autofdo-bin: optional create_llvm_prof profile converter'
)
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/clague/linux-tomorin/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('28d8f5bcf01d43a4ca725a53346e6e5516ccce6f5b3e3143b6e7b43a49074935')

package() {
    cd "${srcdir}/linux-tomorin-${pkgver}"
    make install DESTDIR="${pkgdir}"
}
