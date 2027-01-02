# Maintainer: TheElevatedOne <adam.mlady@elevated.red>

pkgname=audio-tagger-git
_pkgname=audio-tagger
pkgver=0.1.0_r2_g52109cf
pkgrel=2
pkgdesc='Tag editor for audio files in the style of Mp3tag, with a command line tool (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/TheElevatedOne/audio-tagger'
license=('GPL-3.0-or-later')
depends=('cairo' 'curl' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'libgcc' 'libstdc++' 'pango' 'taglib' 'zlib')
makedepends=('git' 'cmake' 'nlohmann-json')
optdepends=('rsgain: ReplayGain')
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  git describe --tags --long --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/_/g'
}

build() {
  cmake -B build -S "$_pkgname" \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -Wno-dev
  cmake --build build
}

check() {
  # The GUI self-test needs a display; the engine tests do not.
  ./build/attests
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  cd "$_pkgname"
  install -Dm644 README.md CHANGELOG.md docs/CLI.md -t "$pkgdir/usr/share/doc/$_pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
