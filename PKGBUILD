# Maintainer: mxaddict <mxaddict@kryptic.sh>
#
# Auto-generated. Source: https://github.com/kryptic-sh/buffr
# Edits made directly to the AUR repo will be overwritten on the next
# release. To change this PKGBUILD, edit `pkg/aur/PKGBUILD-bin.in` in
# the upstream repo and let the `aur-bin` job of `.github/workflows/ci.yml`
# republish. kryptic-sh/actions' aur-bin fills in the placeholders: the
# version and checksums from the release, the rest from the `buffr`
# package's Cargo.toml.
pkgname=buffr-bin
_pkgname=buffr
pkgver=0.15.0
pkgrel=1
pkgdesc="Vim-inspired, GPU-accelerated web browser built on CEF (binary release)"
arch=('x86_64' 'aarch64')
url="https://www.kryptic.sh/projects/buffr/"
license=('MIT')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
depends=('gtk3' 'nss' 'libxss' 'alsa-lib' 'mesa' 'libxshmfence' 'libxkbcommon' 'libxkbcommon-x11' 'libglvnd')
# `!strip` because libcef.so is already stripped upstream; re-stripping
# a prebuilt CEF has been observed to break dlsym lookups in some builds.
# `!debug` because the runtime tarball ships no .debug/ tree, so the
# debug-package split would create an empty `buffr-bin-debug` package.
options=(!strip !debug)

source_x86_64=("buffr-${pkgver}-x86_64.tar.gz::https://github.com/kryptic-sh/buffr/releases/download/v${pkgver}/buffr-${pkgver}-x86_64.tar.gz")
source_aarch64=("buffr-${pkgver}-aarch64.tar.gz::https://github.com/kryptic-sh/buffr/releases/download/v${pkgver}/buffr-${pkgver}-aarch64.tar.gz")
sha256sums_x86_64=('c059fc44c4eddf5ebac0a5a4181df9c484d36e8f1701f81830507e9114bf674f')
sha256sums_aarch64=('f35073f6d3d9bf5850b7951d5812cd1e2f5ba02ed93e564abcaf2dd3bd20fdea')

package() {
    local _arch
    case "$CARCH" in
        x86_64)  _arch=x86_64 ;;
        aarch64) _arch=aarch64 ;;
    esac

    # Whole runtime tree drops into /opt/buffr (libcef.so resolves via
    # rpath/$ORIGIN, and the CEF paks/locales must sit beside the
    # binaries). /usr/bin symlinks expose all three binaries to $PATH.
    cd "$srcdir/buffr-${pkgver}-${_arch}"
    install -dm755 "$pkgdir/opt/buffr"
    cp -a . "$pkgdir/opt/buffr/"
    install -dm755 "$pkgdir/usr/bin"
    ln -sf /opt/buffr/buffr "$pkgdir/usr/bin/buffr"
    ln -sf /opt/buffr/buffr-app "$pkgdir/usr/bin/buffr-app"
    ln -sf /opt/buffr/buffr-helper "$pkgdir/usr/bin/buffr-helper"

    # `.desktop` + icon ship inside the runtime tarball (xtask
    # `build_tarball`). Hoist them out of /opt/buffr/ into the standard
    # XDG locations so desktop launchers + icon themes pick them up.
    install -Dm644 "$pkgdir/opt/buffr/buffr.desktop" \
        "$pkgdir/usr/share/applications/buffr.desktop"
    install -Dm644 "$pkgdir/opt/buffr/buffr.png" \
        "$pkgdir/usr/share/icons/hicolor/512x512/apps/buffr.png"
    rm "$pkgdir/opt/buffr/buffr.desktop" "$pkgdir/opt/buffr/buffr.png"

    # The completions and man page ship inside the tarball too.
    install -Dm644 "$pkgdir/opt/buffr/completions/buffr.bash" \
        "$pkgdir/usr/share/bash-completion/completions/buffr"
    install -Dm644 "$pkgdir/opt/buffr/completions/_buffr" \
        "$pkgdir/usr/share/zsh/site-functions/_buffr"
    install -Dm644 "$pkgdir/opt/buffr/completions/buffr.fish" \
        "$pkgdir/usr/share/fish/vendor_completions.d/buffr.fish"
    install -Dm644 "$pkgdir/opt/buffr/man/buffr.1" \
        "$pkgdir/usr/share/man/man1/buffr.1"
    rm "$pkgdir/opt/buffr/completions/buffr.bash" \
        "$pkgdir/opt/buffr/completions/_buffr" \
        "$pkgdir/opt/buffr/completions/buffr.fish" \
        "$pkgdir/opt/buffr/man/buffr.1"
    rmdir "$pkgdir/opt/buffr/completions" "$pkgdir/opt/buffr/man"
    install -Dm644 "$pkgdir/opt/buffr/LICENSE" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
