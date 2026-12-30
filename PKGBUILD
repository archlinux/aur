# Maintainer: ThatOneCalculator (Kainoa Kanter) <kainoakanter@gmail.com>
_pkgname="md4x"
pkgname="${_pkgname}"
pkgver=0.0.25
pkgrel=3
pkgdesc="Fast and small markdown parser and renderer"
arch=('x86_64' 'aarch64')
url="https://github.com/unjs/${_pkgname}"
license=('MIT')
depends=('glibc' 'libyaml')
provides=("${_pkgname}")
conflicts=(
    "${_pkgname}"
    "${_pkgname}-git"
    "${_pkgname}-bin"
)
source=("${url}/archive/refs/tags/v${pkgver}.tar.gz")
noextract=()
sha256sums=('5acdd4e918f6fbdbafa3ed71398120429fab5eb4eab0d95f825c5cc85e5b3748')

build() {
    cd "${srcdir}/${_pkgname}-${pkgver}" || exit

    # Upstream's Zig build script targets Zig 0.15.2. The CLI is pure C.
    local major minor release
    IFS=. read -r major minor release <<< "$pkgver"
    ${CC:-cc} $CPPFLAGS $CFLAGS -Isrc -Isrc/renderers -DMD4X_USE_UTF8 \
        -DMD_VERSION_MAJOR="$major" -DMD_VERSION_MINOR="$minor" -DMD_VERSION_RELEASE="$release" \
        src/md4x.c src/entity.c src/renderers/*.c src/cli/*.c \
        $LDFLAGS -lyaml -o "${_pkgname}"
}

package() {
    install -Dm755 "$srcdir/${_pkgname}-${pkgver}/${_pkgname}" "$pkgdir/usr/bin/${_pkgname}"
    install -Dm644 "$srcdir/$_pkgname-$pkgver/LICENSE.md" -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 "$srcdir/$_pkgname-$pkgver/README.md" -t "$pkgdir/usr/share/doc/$pkgname/"
}
