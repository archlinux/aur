# Contributor: Lex Black <autumn-wind@web.de>

## GPG key: https://greenbone.net/GBCommunitySigningKey.asc

pkgname=gsad
pkgver=27.9.0
pkgrel=1
pkgdesc='server talking to the Greenbone Vulnerability Management daemon (gvmd)'
arch=('x86_64')
url="https://github.com/greenbone/gsad"
license=('AGPL-3.0-only')
groups=('greenbone-vulnerability-manager')
depends=(
    'gvmd'
    'gvm-libs'
    'gnutls'
    'libgcrypt'
    'libmicrohttpd'
    'libglib-2.0.so'
    'libxml2.so'
    'zlib'
)
makedepends=('cmake' 'xmltoman')
optdepends=('logrotate: for rotating logs')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "$pkgname-$pkgver.tar.gz.asc::$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz.asc"
        "gsad.tmpfiles")
sha512sums=('d849beccabc12c321ef57fa8f6fed5b67f6c12793fee442bfcdefad62209155d176eb3bd43ecfa9ae372379cc945aeaa6f20cceb3a1cba97aaa12ef2bf01c2c3'
            'SKIP'
            '660b1e31b807e265c219ca801cd50808fb98e644b241aca0aed94a2f94cbec59f47f3d0021db040bfa033ade4966766b468f1f4b20faa30b5d34075e4c264055')
validpgpkeys=('8AE4BE429B60A59B311C2E739823FAA60ED1E580') # Greenbone Community Feed integrity key


prepare() {
    cd "$pkgname-$pkgver"
    sed -i '/-Werror/d' CMakeLists.txt
}

build() {
    cmake \
        -B build \
        -S "$pkgname-$pkgver" \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DSBINDIR=/usr/bin \
        -DLIBDIR=/usr/lib \
        -DSYSCONFDIR=/etc \
        -DLOCALSTATEDIR=/var \
        -DGVMD_RUN_DIR=/run/gvmd \
        -DGSAD_RUN_DIR=/run/gsad
    make -C build
}

package() {
    make DESTDIR="${pkgdir}/" -C build install

    install -Dm 644 ${pkgname}.tmpfiles "${pkgdir}"/usr/lib/tmpfiles.d/${pkgname}.conf
}
