# Maintainer: clague <clague [at] clague [dot] moe>

pkgname=linux-tomorin-builder
pkgver=0.1.3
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
sha256sums=('c88cbcbcc3a6eea29afb36cc8d3ca6e4cf424f5689db45f459a4673524d49b93')

package() {
    cd "${srcdir}/linux-tomorin-${pkgver}"
    make install DESTDIR="${pkgdir}"
}
