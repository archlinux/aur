# Maintainer: saleh <salehjamaligolzar at gmail dot com>
pkgname=bibterm
pkgver=0.1.0
pkgrel=1
pkgdesc='Bibliography and PDF manager with a full-screen terminal program, usable over ssh'
arch=('x86_64')
url='https://github.com/salehjg/bibterm'
license=('AGPL-3.0-only')
depends=('glibc')
makedepends=('cmake')
optdepends=('openssh: use a library on another machine'
            'wl-clipboard: copy to the clipboard on Wayland'
            'xclip: copy to the clipboard on X11')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        'https://www.sqlite.org/2026/sqlite-amalgamation-3550000.zip'
        'https://github.com/nlohmann/json/releases/download/v3.12.0/json.tar.xz'
        'https://github.com/CLIUtils/CLI11/releases/download/v2.7.2/CLI11.hpp'
        'https://github.com/Mbed-TLS/mbedtls/releases/download/mbedtls-3.6.8/mbedtls-3.6.8.tar.bz2'
        'https://raw.githubusercontent.com/yhirose/cpp-httplib/v0.72.0/httplib.h'
        'https://raw.githubusercontent.com/fktn-k/fkYAML/v0.4.2/single_include/fkYAML/node.hpp'
        'https://github.com/ArthurSonzogni/FTXUI/archive/refs/tags/v6.1.9.tar.gz'
        'https://curl.se/ca/cacert-2026-12-03.pem'
        'https://mupdf.com/downloads/archive/mupdf-1.28.7-source.tar.gz')
noextract=('sqlite-amalgamation-3550000.zip'
           'json.tar.xz'
           'mbedtls-3.6.8.tar.bz2'
           'v6.1.9.tar.gz'
           'mupdf-1.28.7-source.tar.gz')
sha256sums=('06f702e25eb28f381c95988e99de32613fc072c7a14af19f69069034b146ef1d'
            'c3408626159420e3096ff78825648787eb92e3e1250ecbae1ea096cfeb1fd782'
            '42f6e95cad6ec532fd372391373363b62a14af6d771056dbfc86160e6dfff7aa'
            'ffa9a30da295c5858fb5f91f9f45771bab09471d7010a34c7c68c857a330dd76'
            'bc54b818e87f49c0b3281dd85d24adaede0e63b4e822e3fbd49c005a38b9595b'
            'f80415b523826eba32ce12cbcea998e90b0af70074216335baa1b61c677e5ed6'
            'bff5c74a025568a7561b131068056cac5061540d7712a24814c5b7c119e39e88'
            '45819c1e54914783d4a1ca5633885035d74146778a1f74e1213cdb7b76340e71'
            'e356a5219f234da64b8589947e3a6f1ed9fc0906358c8d354d804bf3c0ff2f12'
            '4052527c5064dc15033f8c2d842665afd409be520c9f52945ef703e5dec9d3ea')

build() {
    cmake -B build -S "$pkgname-$pkgver" \
        -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX=/usr \
        -DBIBTERM_TESTS=OFF -DBIBTERM_DEPS_DIR="$srcdir"
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
