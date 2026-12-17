# SPDX-License-Identifier: 0BSD
# Maintainer: alvarosdev
pkgname=gentle-shell-gpui-bin
_pkgname=gentle-shell-gpui
pkgver=0.1.37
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
sha256sums=('e3056a117a69199fc37af87e349aa42fa5135a476a9c10fd07628562cd0c33d1'
            '8eac401c1eb950ec8d3dd06904d88caac9ae90ddf5fd3f80db103a0b91c0fc28')

package() {
  cd "$srcdir/$_pkgname-$pkgver"
  install -Dm755 gentle-shell-gpui gentle-shell-server -t "$pkgdir/usr/bin"
  install -Dm644 gentle-shell-gpui.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 gentle-shell-gpui.png \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/$_pkgname.png"
  install -Dm644 "$srcdir/LICENSE.gpui" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
