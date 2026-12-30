# Maintainer: ThatOneCalculator (Kainoa Kanter) <kainoakanter@gmail.com>
_pkgname="md4x"
pkgname="${_pkgname}-git"
pkgver=v0.0.30.r0.gadc9733
pkgrel=1
pkgdesc="Fast and small markdown parser and renderer"
arch=('x86_64' 'aarch64')
url="https://github.com/unjs/${_pkgname}"
license=('MIT')
depends=('glibc')
makedepends=('git')
provides=("${_pkgname}")
conflicts=(
    "${_pkgname}"
    # "${_pkgname}-git"
    "${_pkgname}-bin"
)
_zigver=0.16.0
_libyaml=893682bb98d5ed663a3e314c46dceaf9b1c8802f
source=(
    "git+$url.git"
    "libyaml-${_libyaml}.tar.gz::https://github.com/yaml/libyaml/archive/${_libyaml}.tar.gz"
)
noextract=("libyaml-${_libyaml}.tar.gz")
sha256sums=('SKIP'
            'cea3d824d5a68053840fd9fb280f7dd784518a67bf0e3fc55eabb9cf9f25e20d')

# Use the compiler from upstream CI without replacing the system Zig.
source_x86_64=("https://ziglang.org/download/${_zigver}/zig-x86_64-linux-${_zigver}.tar.xz")
source_aarch64=("https://ziglang.org/download/${_zigver}/zig-aarch64-linux-${_zigver}.tar.xz")
sha256sums_x86_64=('70e49664a74374b48b51e6f3fdfbf437f6395d42509050588bd49abe52ba3d00')
sha256sums_aarch64=('ea4b09bfb22ec6f6c6ceac57ab63efb6b46e17ab08d21f69f3a48b38e1534f17')

pkgver() {
    cd "$srcdir/${_pkgname}"
    ( set -o pipefail
        git describe --long 2>/dev/null | sed 's/\([^-]*-g\)/r\1/;s/-/./g' ||
        printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
    )
}

build() {
    cd "${srcdir}/${_pkgname}" || exit
    local zig="$srcdir/zig-${CARCH}-linux-${_zigver}/zig"
    export ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-cache"

    # Populate zig-pkg from the verified source and disable network fetches.
    "$zig" fetch "$srcdir/libyaml-${_libyaml}.tar.gz"
    "$zig" build --system zig-pkg
}

package() {
    install -Dm755 "$srcdir/${_pkgname}/zig-out/bin/${_pkgname}" "$pkgdir/usr/bin/${_pkgname}"
    install -Dm644 "$srcdir/$_pkgname/LICENSE.md" -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 "$srcdir/$_pkgname/README.md" -t "$pkgdir/usr/share/doc/$pkgname/"
}
