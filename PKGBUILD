# Maintainer: Fred Mitchell <fred at atomlogik dot de>

pkgname=mitchell-gravity-set
pkgver=0.2.2.2
pkgrel=1
pkgdesc="The Mitchell Gravity Set: explore a 3D fractal of Newtonian gravity, live"
arch=('x86_64')
url="https://github.com/flajann2/mitchell-gravity-set-hs"
license=('MIT')
# Haskell libraries are linked statically (needs ghc-static), so updates to
# Arch's dynamic ghc-libs can't break mgs. C libraries stay dynamic.
# raylib (built from source inside h-raylib) uses GLFW on X11 (XWayland
# under Wayland) and OpenGL 3.3. GLFW loads the X11 and GL libraries
# with dlopen at run time, so they are needed even though the binary
# doesn't link them (namcap would call them unused).
depends=('glibc' 'gmp'
         'libglvnd' 'libx11' 'libxcursor' 'libxext' 'libxi' 'libxinerama' 'libxrandr')
makedepends=('ghc' 'ghc-static' 'cabal-install')
# GHC binaries carry no debug info: a -debug package would be empty.
options=('!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('72adb3c5b18359646157f9da4045e4ed285e7d3ff9b260fa0b03d1f2bcd11098')

_srcdir() { echo "$srcdir/mitchell-gravity-set-hs-$pkgver"; }

# Full RELRO, and only the shared libraries actually used get linked.
# (No PIE: the static Haskell libraries aren't position-independent.)
_ghcflags='-optl-Wl,-z,relro,-z,now -optl-Wl,--as-needed'

prepare() {
    cd "$(_srcdir)"
    # Remove any pinned compiler
    sed -i '/^with-compiler:/d' cabal.project 2>/dev/null || true
    # Pre-download and build dependencies (speeds up build)
    cabal update
    cabal build exe:mgs --only-dependencies -j"$(nproc)" --disable-executable-dynamic \
        --ghc-options="$_ghcflags"
}

build() {
    cd "$(_srcdir)"
    cabal build exe:mgs -j"$(nproc)" --disable-executable-dynamic \
        --ghc-options="$_ghcflags"
}

check() {
    cd "$(_srcdir)"
    # Fail the build if mgs links any Haskell shared library: those vanish
    # or change ABI whenever Arch updates ghc-libs.
    local bin
    bin="$(cabal list-bin exe:mgs)"
    if ldd "$bin" | grep -q 'libHS'; then
        echo "ERROR: mgs is dynamically linked against Haskell libraries:"
        ldd "$bin" | grep 'libHS'
        return 1
    fi
}

package() {
    cd "$(_srcdir)"
    install -Dm755 "$(cabal list-bin exe:mgs)" "$pkgdir/usr/bin/mgs"
    install -Dm644 packaging/mitchell-gravity-set.desktop \
        "$pkgdir/usr/share/applications/mitchell-gravity-set.desktop"
    local size
    for size in 16 24 32 48 64 128 256 512; do
        install -Dm644 "packaging/icons/hicolor/${size}x${size}/apps/mitchell-gravity-set.png" \
            "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/mitchell-gravity-set.png"
    done
    install -Dm644 README.org "$pkgdir/usr/share/doc/$pkgname/README.org"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
