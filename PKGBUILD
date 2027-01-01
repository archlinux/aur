# Maintainer: clague <clague [at] clague [dot] moe>

pkgname=linux-tomorin-builder
pkgver=0.1.5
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
sha256sums=('18a687dfb6916291bc9de7c6ecec0a74259ebd7ad4ff8309ce7f902d3721d4d2')

package() {
    cd "${srcdir}/linux-tomorin-${pkgver}"
    make install DESTDIR="${pkgdir}"
}
