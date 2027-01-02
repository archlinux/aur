# Maintainer: Fred Junior <https://github.com/fredjunior54>
# shellcheck shell=bash
# makepkg reads the package metadata and supplies the build directories.
# shellcheck disable=SC2034,SC2154
pkgname=plugged-bin
pkgver=1.2.0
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
sha256sums_x86_64=('36b6c8d7233ababf6b943ae8a6c35669a607f0828cf5025352a260241e36d5f6')
sha256sums_aarch64=('a8567168752bab99fc1e7c0c72fffff624844854b25e1b0c09a494f1e76ff435')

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
