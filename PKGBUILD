# Maintainer: Adityarup Laha <me@adityaruplaha.me>
pkgname=plink2
_pkgver=2.0.0-b.1.5
pkgver=2.0.0b.1.5
pkgrel=1
pkgdesc="whole-genome association analysis toolset, version 2.0"
arch=(x86_64)
license=(GPL-3.0-or-later LGPL-3.0-or-later)
url="https://www.cog-genomics.org/plink/2.0/"
source=("plink-ng-${_pkgver}.tar.gz::https://github.com/chrchang/plink-ng/archive/refs/tags/v${_pkgver}.tar.gz")
depends=(glibc libstdc++ cblas lapack zlib zstd)
makedepends=(lapacke)
sha256sums=('8443b4e41c6c7d7245884645ce202b0e18227a8e0b41c03e651bb7261c7550bc')

build() {
    cd "plink-ng-$_pkgver/2.0/build_dynamic"
    # pgen_compress is linked by a rule that ignores LDFLAGS
    CFLAGS+=" $(pkg-config --cflags cblas lapacke)" \
    CXXFLAGS+=" $(pkg-config --cflags cblas lapacke) ${LDFLAGS}" \
        make SFX= CBLAS_LAPACKE=1 STATIC_ZSTD=
}

package() {
    cd "plink-ng-$_pkgver/2.0/build_dynamic"
    install -Dm755 -t "$pkgdir/usr/bin" plink2 pgen_compress
}
