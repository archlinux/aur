# Maintainer: MuseDashCustom contributors <alterkeyy@users.noreply.github.com>
# Issues: https://github.com/alterkeyy/MuseDashCustom/issues
# SPDX-License-Identifier: MIT
pkgname=musedashcustom-bin
pkgver=1.0.0
pkgrel=1
pkgdesc='Offline two-lane rhythm chart editor and CLI for CustomAlbums'
arch=('x86_64')
url='https://github.com/alterkeyy/MuseDashCustom'
license=('MIT')
depends=('cairo' 'dbus' 'ffmpeg' 'libgcc' 'gdk-pixbuf2' 'glib2' 'glibc'
         'gst-plugins-base' 'gst-plugins-good' 'gtk3' 'hicolor-icon-theme' 'libsoup3' 'webkit2gtk-4.1')
provides=("musedashcustom=$pkgver")
conflicts=('musedashcustom')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/MuseDashCustom-$pkgver-linux-x64.tar.gz")
sha256sums=('077d9c6a429a8560bb0837de8ef3ededda3981186325a33107a178eed648669a')

package() {
    cd "MuseDashCustom-$pkgver-linux-x64"
    install -Dm755 -t "$pkgdir/usr/bin/" mdc musedash-studio
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/" LICENSE THIRD_PARTY_NOTICES.txt
    install -Dm644 musedash-studio.desktop "$pkgdir/usr/share/applications/musedash-studio.desktop"
    install -Dm644 musedash-studio.xml "$pkgdir/usr/share/mime/packages/musedash-studio.xml"
    install -Dm644 icon.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/musedash-studio.png"
    install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname/" README.md COMPATIBILITY.md BUILD.json
    for img in images/*/*.png; do
        install -Dm644 "$img" "$pkgdir/usr/share/doc/$pkgname/$img"
    done
    install -Dm644 -t "$pkgdir/usr/share/$pkgname/examples/" Orbit.mdc Orbit.mdm Orbit-practice.mdm Orbit-guide-3.ogg
}
