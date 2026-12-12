# Maintainer: Nils Pukropp <contact@narl.io>
pkgname=axion-gallery-bin
pkgver=0.10.0
pkgrel=1
pkgdesc="Axion Gallery, the Proton Gallery build that also signs in to self-hosted Axion servers; not affiliated with Proton AG (binaries)"
arch=('x86_64')
url="https://github.com/narrrl/proton-gallery"
_repo="https://github.com/narrrl/proton-gallery"
license=('MIT')
depends=('dbus' 'polkit' 'fontconfig' 'libxkbcommon' 'libxkbcommon-x11'
         'libx11' 'libxcursor' 'libxi' 'libxrandr' 'wayland' 'libglvnd'
         'vulkan-icd-loader' 'xdg-utils' 'ca-certificates' 'glib2'
         'gstreamer' 'gst-plugins-base' 'gst-plugins-good' 'gst-plugins-bad' 'gst-libav'
         'gcc-libs' 'glibc')
optdepends=('gnome-keyring: credential storage over the Secret Service API'
            'kwallet: credential storage over the Secret Service API'
            'ttf-dejavu: fallback fonts for the desktop interface'
            'gst-plugin-va: hardware video decoding'
            'gst-plugins-ugly: older video formats')
provides=("${pkgname%-bin}=$pkgver")
conflicts=("${pkgname%-bin}")
# Upstream ships binaries already built on Ubuntu 24.04; do not rewrite them.
options=('!strip' '!debug')
_archive="axion-gallery-$pkgver-x86_64-linux"
# The release tarball holds the binary, the license and a short README. It has
# no icon, so no desktop entry is installed: start it as `axion-gallery`.
source=("$_archive.tar.gz::$_repo/releases/download/v$pkgver/$_archive.tar.gz")
sha256sums=('dfd29ad27ed9b2fadd3805dc609bf7d733ac021b10c6726801f3c63aada6ae59')

package() {
  cd "$srcdir/axion-gallery-$pkgver"
  install -Dm755 axion-gallery "$pkgdir/usr/bin/axion-gallery"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README "$pkgdir/usr/share/doc/$pkgname/README"
}
