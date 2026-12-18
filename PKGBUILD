# Maintainer: TheElevatedOne <adam.mlady@elevated.ovh>

pkgname=booru-grabber-bin
_pkgname=booru-grabber
pkgver=1.0.0
pkgrel=1
pkgdesc='Imageboard/booru downloader with powerful file naming (prebuilt)'
arch=('x86_64')
url='https://github.com/TheElevatedOne/booru-grabber'
license=('Apache-2.0')
depends=(
  'cairo'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'graphene'
  'gst-plugins-base-libs'
  'gstreamer'
  'gtk4'
  'harfbuzz'
  'libgcc'
  'libsecret'
  'libsoup3'
  'libstdc++'
  'libxml2'
  'nettle'
  'pango'
  'quickjs-ng'
  'sqlite'
  'vulkan-icd-loader'
  'webkitgtk-6.0'
)
optdepends=(
  'ffmpeg: WebM to MP4 and ugoira conversion'
  'gst-libav: MP4 (H.264) video playback'
  'gst-plugins-good: WebM (VP8/VP9) video playback'
  'imagemagick: image format conversion'
  'perl-image-exiftool: write tags and metadata into downloaded files'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
backup=('etc/booru-grabber/settings.ini')
# The release binaries are built on Arch Linux by the GitHub workflow and are already stripped
options=('!debug' '!strip')
# Release tags have no "v" prefix; the tarball is laid out for /usr
source_x86_64=("$url/releases/download/$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
sha256sums_x86_64=('fa94fb087357d5dd3ebbcf7fd3ebfd72dcb2e667d1a680301dea1079984a8394')

package() {
  cd "$_pkgname-$pkgver-linux-x86_64"
  install -Dm755 bin/booru-grabber bin/booru-grabber-cli -t "$pkgdir/usr/bin"
  cp -a lib share "$pkgdir/usr/"
  install -Dm644 etc/booru-grabber/settings.ini -t "$pkgdir/etc/booru-grabber"
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$_pkgname"
  install -Dm644 LICENSE NOTICE -t "$pkgdir/usr/share/licenses/$pkgname"
}
