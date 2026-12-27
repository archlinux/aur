# Copyright (c) 2026 Scott Shumate
# SPDX-License-Identifier: GPL-3.0-or-later

# Maintainer: Scott Shumate

# wiimplay from the binary that GitHub Actions attaches to each release.
# Published to the AUR as `wiimplay-bin`.

pkgname=wiimplay-bin
pkgver=0.3
pkgrel=1
pkgdesc='UPnP control point for WiiM music streamers, with a GTK3 UI, tray icon and MPRIS (prebuilt)'
arch=('x86_64')
url='https://github.com/shumatech/wiimplay'
license=('GPL-3.0-or-later')
depends=('cairo' 'fontconfig' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'pango')
provides=('wiimplay')
conflicts=('wiimplay')
# The release binary is UPX-compressed; stripping it would break it, and it
# carries no debug symbols to split off.
options=('!strip' '!debug')
_raw="https://raw.githubusercontent.com/shumatech/wiimplay/v$pkgver"
source=("wiimplay-$pkgver::$url/releases/download/v$pkgver/wiimplay"
        "wiimplay-$pkgver.png::$_raw/ui/res/wiim_icon.png"
        "wiimplay-$pkgver-README.md::$_raw/README.md"
        'com.shumatech.wiimplay.desktop')
sha256sums=('85284f4d451b418f99453b45f00dd83959e64a4ab8a67d5d85b1af108aa5c105'
            'ffd3e302507177b0ddd7f3467d0f4be46b0d1e7d0081da09d970612ceee760b7'
            '3c93cfd230d41caf9f5e4e6d518e350299f1e3b2ff128c22e72f18bac2fe714e'
            '639fb91b29db10eaa1de60f5fcc4e2d261e1822e55e774421741a6eeb50a063e')

package() {
    install -Dm755 "wiimplay-$pkgver" "$pkgdir/usr/bin/wiimplay"
    install -Dm644 com.shumatech.wiimplay.desktop -t "$pkgdir/usr/share/applications"
    install -Dm644 "wiimplay-$pkgver.png" "$pkgdir/usr/share/icons/hicolor/32x32/apps/wiimplay.png"
    install -Dm644 "wiimplay-$pkgver-README.md" "$pkgdir/usr/share/doc/wiimplay/README.md"
}
