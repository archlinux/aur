# Maintainer: Fred Junior <https://github.com/fredjunior54>
# shellcheck shell=bash
# makepkg reads the package metadata and supplies the build directories.
# shellcheck disable=SC2034,SC2154
pkgname=plugged-bin
pkgver=0.9.9
pkgrel=1
pkgdesc="Inspect hardware and see how it is connected and at what speed"
arch=('x86_64' 'aarch64')
url="https://github.com/TriptoAfsin/plugged"
license=('AGPL-3.0-or-later')
depends=('fontconfig' 'glibc' 'libgcc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'wayland'
         'hicolor-icon-theme' 'ttf-dejavu' 'vulkan-icd-loader' 'vulkan-driver')
provides=("plugged=$pkgver")
conflicts=('plugged')
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/Plugged_${pkgver}_x86_64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/Plugged_${pkgver}_aarch64.tar.gz")
sha256sums_x86_64=('fb019be5946aca8a40e17bd0a166ea56e8639be076b9c4d05bc184cfc10ab1de')
sha256sums_aarch64=('6de9860e02399cdf2b3d0dca45a8a2b2842ff65d30825b0ee5921661b82a8c26')

package() {
    cd "$srcdir/Plugged_${pkgver}_${CARCH}" || return
    local desktop=io.github.TriptoAfsin.Plugged.desktop icon
    install -Dm755 plugged "$pkgdir/usr/bin/plugged"
    install -Dm644 "share/applications/$desktop" "$pkgdir/usr/share/applications/$desktop"
    for icon in share/icons/hicolor/*/apps/*; do
        install -Dm644 "$icon" "$pkgdir/usr/$icon"
    done
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE NOTICE
}
