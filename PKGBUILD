# Maintainer: Amir Zarrinkafsh <nightah at me dot com>

# The release's prebuilt Linux binary. .github/workflows/aur.yml publishes this file to the AUR
# when a release is published, with pkgver and the sha256sums of both architectures set from the
# release's SHA256SUMS.txt.

pkgname=divvy-bin
_pkgname=divvy
pkgver=0.3.3
pkgrel=1
pkgdesc='Path of Exile 2 price-check overlay'
arch=('x86_64' 'aarch64')
url='https://github.com/BorrowedMirror/divvy'
license=('Apache-2.0')
depends=('cairo' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk-layer-shell' 'gtk3' 'libsoup3' 'libx11'
  'libxkbcommon' 'wayland' 'webkit2gtk-4.1')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-aarch64.tar.gz")
sha256sums_x86_64=('b54f564f245f2bdc0ce28efaf61ffece66dfb559fb880132065d4e7c72636c91')
sha256sums_aarch64=('5e58df4a22f05fdd60c7fded0005878b04f3a4ae0055152598f7d01f70461e9f')

package() {
  cd "$_pkgname-$pkgver-linux-$CARCH"
  install -Dm755 divvy "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 divvy.desktop "$pkgdir/usr/share/applications/$_pkgname.desktop"
  install -Dm644 divvy.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/$_pkgname.png"
}
