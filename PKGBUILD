# Maintainer: mcpp-community <speak-agent@users.noreply.github.com>
#
# mcpp-m — mcpp built from the source archive of a release, by the release's
# steps: the mcpp the release pins builds this release's engine, and the engine
# packs the ok image of this machine's architecture and its runner. The two
# binary files are those of the release, byte for byte. For the prebuilt
# package, install `mcpp-bin`.
#
# The build needs the network: mcpp downloads its toolchains into the build
# directory and neither reads nor writes ~/.mcpp or a home of xlings.
#
# NB: the AUR/official name `mcpp` is taken by Matsui's C preprocessor
# (extra/mcpp), so this package is `mcpp-m`. It still installs the `mcpp`
# command at /usr/bin/mcpp, hence the conflict with that preprocessor.
#
# A template: .github/workflows/aur-publish.yml writes pkgver, _mcppver and the
# checksums when it publishes the package.

pkgname=mcpp-m
pkgver=2026.12.29.1
pkgrel=1
_mcppver=2026.12.26.1
pkgdesc="Modern C++ build & package management tool (built from source)"
arch=('x86_64' 'aarch64')
url="https://github.com/mcpp-community/mcpp"
license=('Apache-2.0')
# mcpp is an ok image started by a static runner; git is used for package-index sync.
depends=('git')
makedepends=('git')
# mcpp-bin = same tool (mutually exclusive); mcpp = the C preprocessor that
# also owns /usr/bin/mcpp.
conflicts=('mcpp-bin' 'mcpp')
# The image is an ok image whose notes describe its own segments; stripped, it no longer loads.
options=('!strip' '!debug' '!lto')

source=("$url/releases/download/v${pkgver}/mcpp-${pkgver}.tar.gz"
        "$url/releases/download/v${_mcppver}/mcpp-${_mcppver}-openkal-bundle.tar.gz"
        "mcpp.sh")
sha256sums=('4a0a87c6a404af1df91e8a9f1b21156d26a010edeaa0d223f2b98ef64360bdaa'
            'cf9021d968dfc663e2c8629e6f493e1a8ab35032a1a65911df4bfc1ed1170523'
            'SKIP')

build() {
    cd "$srcdir/mcpp-${pkgver}"
    local pinned="$srcdir/mcpp-${_mcppver}-openkal-bundle/bin/mcpp" engine
    # makepkg's flags are for the system's compiler.
    unset CFLAGS CXXFLAGS CPPFLAGS LDFLAGS LTOFLAGS
    # Two homes, as the release has: the pinned mcpp builds in one, the engine packs in the other.
    export MCPP_HOME="$srcdir/mcpp-home" MCPP_XLINGS_PROVIDER=builtin
    engine=$(bash .github/tools/built_artifact.sh "$pinned" mcpp)
    MCPP_HOME="$srcdir/pack-home" "$engine" pack --target "$CARCH-openkal" \
        --mode self-contained --systems linux --pkg-format tar -o "$srcdir/built.tar.gz"
    mkdir -p "$srcdir/built"
    tar -xzf "$srcdir/built.tar.gz" -C "$srcdir/built" --strip-components=1
}

package() {
    local from="$srcdir/built"

    install -Dm755 "$from/bin/mcpp"                          "$pkgdir/opt/mcpp/bin/mcpp"
    install -Dm755 "$from/lib/$CARCH/mcpp.oke"               "$pkgdir/opt/mcpp/lib/$CARCH/mcpp.oke"
    install -Dm755 "$from/libexec/okrun/linux-$CARCH/okrun"  "$pkgdir/opt/mcpp/libexec/okrun/linux-$CARCH/okrun"

    # Per-user launcher on PATH (sets MCPP_HOME).
    install -Dm755 "$srcdir/mcpp.sh" "$pkgdir/usr/bin/mcpp"

    install -Dm644 "$from/LICENSE"   "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$from/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
}
