# Maintainer: TheElevatedOne <adam.mlady@elevated.ovh>

pkgname=booru-grabber-git
_pkgname=booru-grabber
pkgver=1.0.0_r2_gedcfc77
pkgrel=1
pkgdesc='Imageboard/booru downloader with powerful file naming (git version)'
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
makedepends=(
  'cmake'
  'git'
  'ninja'
  'nlohmann-json'
  'typescript'
)
optdepends=(
  'ffmpeg: WebM to MP4 and ugoira conversion'
  'gst-libav: MP4 (H.264) video playback'
  'gst-plugins-good: WebM (VP8/VP9) video playback'
  'imagemagick: image format conversion'
  'perl-image-exiftool: write tags and metadata into downloaded files'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
backup=('etc/booru-grabber/settings.ini')
# The repository holds the desktop program in desktop/ and the Android app in mobile/; only desktop/ is built
source=(
  "$_pkgname::git+$url.git"
  'lexbor::git+https://github.com/lexbor/lexbor.git'
)
sha256sums=(
  'SKIP'
  'SKIP'
)

pkgver() {
  cd "$_pkgname"
  git describe --tags --long --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/_/g'
}

prepare() {
  cd "$_pkgname"
  # The HTML parser is a git submodule (named lib/vendor/lexbor, checked out in desktop/vendor/lexbor)
  git submodule init
  git config submodule.lib/vendor/lexbor.url "$srcdir/lexbor"
  git -c protocol.file.allow=always submodule update
}

build() {
  cmake -B build -S "$_pkgname/desktop" -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DBOORU_GRABBER_RELOCATABLE=OFF \
    -DBOORU_GRABBER_FETCH_QUICKJS=OFF \
    -Wno-dev
  cmake --build build
}

check() {
  ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  cd "$_pkgname"
  install -Dm644 desktop/README.md desktop/CHANGELOG.md -t "$pkgdir/usr/share/doc/$_pkgname"
  install -Dm644 LICENSE desktop/NOTICE -t "$pkgdir/usr/share/licenses/$pkgname"
}
