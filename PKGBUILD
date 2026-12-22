# Maintainer: mikilimj <milosz@medportal.pl>
# pkgver is bumped automatically by .github/workflows/build.yml on each
# GitHub release; checksums are refreshed there with updpkgsums.
pkgname=snippit-bin
pkgver=1.5.0
pkgrel=1
pkgdesc="Desktop clip-trimming tool with live multi-track audio mixing and lossless export (prebuilt binary)"
arch=('x86_64')
url="https://github.com/mikilimj/Snippit"
license=('LicenseRef-proprietary')
depends=('webkit2gtk-4.1' 'gtk3' 'libayatana-appindicator' 'ffmpeg'
         'gst-plugins-good' 'gst-libav' 'hicolor-icon-theme')
provides=('snippit')
conflicts=('snippit')
source=("$url/releases/download/v$pkgver/Snippit_1.5.0_amd64.deb")
sha256sums=('3614cd834700e90840f82c88d26c17980e986feb386590d1b15e7d50ba379efd')

package() {
  # makepkg has already unpacked the .deb (an ar archive) into $srcdir;
  # Keep the private sync binary. Arch supplies FFmpeg and FFprobe.
  bsdtar -xf "$srcdir"/data.tar.* -C "$pkgdir"
  rm -f "$pkgdir"/usr/bin/{ffmpeg,ffprobe}
  test -x "$pkgdir/usr/bin/snippit-rclone"
  chmod -R u+rwX,go+rX,go-w "$pkgdir/usr"
}
