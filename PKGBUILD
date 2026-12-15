# SPDX-License-Identifier: 0BSD
pkgname=gentle-shell-gpui-bin
_pkgname=gentle-shell-gpui
pkgver=0.1.36
pkgrel=1
pkgdesc='Desktop app for Gentle Shell coding agents (upstream binaries)'
arch=('x86_64')
url='https://github.com/Gentleman-Programming/gentle-shell-gpui'
license=('MIT')
depends=('cairo' 'glib2' 'glibc' 'gst-plugins-base-libs' 'gstreamer' 'gtk3'
         'libgcc' 'libsoup3' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11'
         'vulkan-icd-loader' 'webkit2gtk-4.1')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz"
        'LICENSE.gpui')
sha256sums=('0915d406e2d47daa229d8105dfe534916a95eba46ce2717bed87457befe6bd53'
            '8eac401c1eb950ec8d3dd06904d88caac9ae90ddf5fd3f80db103a0b91c0fc28')

package() {
  cd "$srcdir/$_pkgname-$pkgver"
  install -Dm755 gentle-shell-gpui gentle-shell-server -t "$pkgdir/usr/bin"
  install -Dm644 gentle-shell-gpui.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 gentle-shell-gpui.png \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/$_pkgname.png"
  install -Dm644 "$srcdir/LICENSE.gpui" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
