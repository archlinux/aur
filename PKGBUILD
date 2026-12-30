# Maintainer: R3dWolfie (https://github.com/R3dWolfie)
# Installs the program that the project builds and signs for each release.
# pacman keeps a copy installed this way up to date; it never replaces itself.
pkgname=r3dbrowser-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="A fast, light web browser built on WebKitGTK (the project's own build)"
arch=('x86_64')
url="https://github.com/R3dWolfie/R3DBrowser"
# Apache-2.0 is for the bundled Readability (reader view). Both are common licences on Arch.
license=('MPL-2.0' 'Apache-2.0')
depends=('webkitgtk-6.0>=2.52' 'libadwaita>=1:1.6' 'gtk4>=1:4.18' 'libsecret' 'libsoup3' 'sqlite'
         'glib2' 'pango' 'cairo' 'graphene' 'libgcc' 'glibc')
optdepends=('nss: import passwords from Firefox' 'gst-plugins-bad: video calls in web pages')
provides=("r3dbrowser=$pkgver")
conflicts=('r3dbrowser')
# The program is stripped already, and is the file its signature was made for.
options=('!strip' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/R3DBrowser-linux-x86_64.tar.gz")
# From the release's signed SHA256SUMS. packaging/aur/update.sh fills it in.
sha256sums=('09a0dbeb205e10cc8cc212f8310c7c5a0ed257b2da1144824f8b4b89d9e24d5e')

package() {
    cd R3DBrowser-linux-x86_64
    install -Dm755 R3DBrowser "$pkgdir/usr/bin/R3DBrowser"
    install -Dm644 com.r3dwolfie.r3dbrowser.desktop -t "$pkgdir/usr/share/applications/"
    install -Dm644 com.r3dwolfie.r3dbrowser.png -t "$pkgdir/usr/share/icons/hicolor/256x256/apps/"
}
