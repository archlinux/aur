# SPDX-License-Identifier: 0BSD
# Maintainer: alvarosdev
pkgname=gentle-shell-gpui-bin
_pkgname=gentle-shell-gpui
pkgver=0.2.1
pkgrel=1
pkgdesc='Gentle Shell Desktop for Arch Linux (community package, upstream binaries)'
arch=('x86_64')
url='https://github.com/Gentleman-Programming/gentle-shell-gpui'
license=('MIT')
depends=('cairo' 'glib2' 'glibc' 'gst-plugins-base-libs' 'gstreamer' 'gtk3' 'hicolor-icon-theme'
         'libgcc' 'libsoup3' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11'
         'vulkan-icd-loader' 'webkit2gtk-4.1')
optdepends=('git: Git repository integration'
            'gst-plugins-good: WebM video backgrounds'
            'gst-libav: H.264 and HEVC video backgrounds'
            'xorg-xwayland: X11 integration on Wayland')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-$CARCH.tar.gz"
        'LICENSE.gpui')
sha256sums=('2b3a5753b65d6869469a647163fff0b66513e269a48b86b27467ae704e5d37c1'
            '48c9cc4f0f48812c4efb17e1e335e90fa7f39b8d81fe36ebbfc261f7b9e128bc')

package() {
  cd "$srcdir/$_pkgname-$pkgver"
  install -Dm755 gentle-shell-gpui gentle-shell-server -t "$pkgdir/usr/bin"
  install -Dm644 gentle-shell-gpui.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 gentle-shell-gpui.png \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/$_pkgname.png"
  install -Dm644 "$srcdir/LICENSE.gpui" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
