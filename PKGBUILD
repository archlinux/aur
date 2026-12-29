# Maintainer: Fred Mitchell <fred at atomlogik dot de>

pkgname=powerdeck
pkgver=0.1.2.0
pkgrel=1
# Postillon, for the plugins, is not on Hackage yet. `make aur-prepare` copies the
# version from cabal.plugins.project.
_postillon=0.1.0.1
pkgdesc="Set up and run Elgato Stream Decks, with animated keys and a GTK window"
arch=('x86_64')
url="https://github.com/flajann2/powerdeck"
license=('MIT')
# Haskell libraries are linked statically (needs ghc-static), so updates to
# Arch's dynamic ghc-libs can't break it. C libraries stay dynamic.
depends=('cairo' 'fontconfig' 'glib2' 'glibc' 'gmp' 'gtk4' 'hicolor-icon-theme'
         'hidapi' 'librsvg' 'libwebp' 'pango' 'zeromq')
makedepends=('ghc' 'ghc-static' 'cabal-install')
# GHC binaries carry no debug info: a -debug package would be empty.
options=('!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "postillon-$_postillon.tar.gz::https://github.com/flajann2/postillon/archive/refs/tags/v$_postillon.tar.gz")
# Filled in by `make aur-prepare`, once the tag is on GitHub
sha256sums=('53271c71579325dd5e9e7f53dc5a87b4a6a9fbe48db786a7234c223a3fc6819c'
            'aa0a7d3f6a93d8438714a76f2bd91b1503f7939255c6a51ae4584ac1364cb2b9')

# Full RELRO, and only the shared libraries actually used get linked.
# (No PIE: the static Haskell libraries aren't position-independent.)
_flags=(--disable-executable-dynamic
        --ghc-options='-optl-Wl,-z,relro,-z,now -optl-Wl,--as-needed')
_exes=(powerdeck powerdeck-ui)

# Plugins are on, with the Postillon downloaded above.
#
# Arch's haskell-* packages, which cabal-install brings along, only have what
# dynamic linking needs. Cabal would pick them up and fail, so have it build
# its own of any that lack the static interfaces.
_project() {
    local package dir
    echo "packages: . ../postillon-$_postillon"
    printf 'package powerdeck\n  flags: +plugins\n'
    for package in $(ghc-pkg list --global --simple-output); do
        dir="$(ghc-pkg field --global "$package" import-dirs --simple-output)"
        if [[ -d $dir && -z $(find "$dir" -name '*.hi' -print -quit) ]]; then
            echo "constraints: ${package%-*} source"
        fi
    done
}

prepare() {
    cd "$pkgname-$pkgver"
    if ! grep -q "tag: *v$_postillon\$" cabal.plugins.project; then
        echo "ERROR: cabal.plugins.project wants another Postillon than $_postillon"
        return 1
    fi
    _project > cabal.project
    cat cabal.project
    cabal update
    cabal build "${_exes[@]/#/exe:}" --only-dependencies -j"$(nproc)" "${_flags[@]}"
}

build() {
    cd "$pkgname-$pkgver"
    cabal build "${_exes[@]/#/exe:}" -j"$(nproc)" "${_flags[@]}"
}

check() {
    cd "$pkgname-$pkgver"
    # Fail the build if either links any Haskell shared library: those vanish
    # or change ABI whenever Arch updates ghc-libs.
    local exe bin
    for exe in "${_exes[@]}"; do
        bin="$(cabal list-bin "exe:$exe" "${_flags[@]}")"
        if ldd "$bin" | grep 'libHS'; then
            echo "ERROR: $exe is dynamically linked against Haskell libraries"
            return 1
        fi
    done
}

package() {
    cd "$pkgname-$pkgver"
    local exe app=de.atomlogik.PowerDeck
    for exe in "${_exes[@]}"; do
        install -Dm755 "$(cabal list-bin "exe:$exe" "${_flags[@]}")" "$pkgdir/usr/bin/$exe"
    done
    install -Dm644 "packaging/$app.desktop" "$pkgdir/usr/share/applications/$app.desktop"
    install -Dm644 "packaging/$app.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/$app.svg"
    install -Dm644 "packaging/$app.metainfo.xml" "$pkgdir/usr/share/metainfo/$app.metainfo.xml"
    install -Dm644 packaging/70-powerdeck.rules "$pkgdir/usr/lib/udev/rules.d/70-powerdeck.rules"
    install -Dm644 packaging/powerdeck.service "$pkgdir/usr/lib/systemd/user/powerdeck.service"
    sed -i 's|^ExecStart=.*/powerdeck-ui|ExecStart=/usr/bin/powerdeck-ui|' \
        "$pkgdir/usr/lib/systemd/user/powerdeck.service"
    install -Dm644 README.org "$pkgdir/usr/share/doc/$pkgname/README.org"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
