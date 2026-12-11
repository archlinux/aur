# Maintainer: osch <oliver@luced.de>
pkgname=lexiftool
pkgver=13.68.1
pkgrel=1
pkgdesc="Lua port of ExifTool: read and write image metadata, command-line tool and C API"
arch=('x86_64' 'aarch64')
url="https://github.com/blitzview-org/lexiftool"
license=('Artistic-1.0-Perl OR GPL-1.0-or-later')
# the Lua modules lexiftool loads at run time (the launcher and the C API
# alike); the C libraries behind them are dependencies of those packages
depends=('lua' 'lua-filesystem' 'lua-lpcre' 'lua-carray' 'lua-digest' 'lua-compress' 'lua-cipher')
makedepends=('git' 'pkgconf')
# git, not the GitHub tarball: its .gitattributes leaves tools/ out of the
# archive, which `make install` needs; no submodule: vendor/exiftool is
# needed for the tests only
source=("$pkgname::git+$url.git#tag=v$pkgver")
sha256sums=('4c4a4490ddf88a08a7455cb33124fbcb13c292b56d50d84d8595dc03d1173391')

build() {
    # lexiftool.sys and the C API as a shared library against the system's
    # Lua (the Lua modules themselves are installed as sources); the version
    # given as on a release build, not as `git describe` (v13.64.1-0-g...)
    make -C "$pkgname" sys5.5 capi-shared LUA_VERSION=5.5 LUA_PC=lua PREFIX=/usr \
        PORT_VERSION="v$pkgver"
}

package() {
    cd "$pkgname"
    make install DESTDIR="$pkgdir" PREFIX=/usr LUA_VERSION=5.5 LUA_PC=lua LUA_BIN=/usr/bin/lua \
        PORT_VERSION="v$pkgver"
    install -Dm644 LICENSE LICENSE-THIRD-PARTY -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 README.md CONTRIBUTING.md -t "$pkgdir/usr/share/doc/$pkgname/"
    install -Dm644 doc/*.md -t "$pkgdir/usr/share/doc/$pkgname/doc/"
}
