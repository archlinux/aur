# Maintainer: Chris <goabonga@pm.me>

pkgname=mixer-gpd
pkgver=0.2.0
pkgrel=1
pkgdesc='Audio mixer for the GPD Pocket with a per-application mixing daemon'
arch=('x86_64')
url='https://github.com/goabonga/mixer-gpd'
license=('MIT')
depends=('alsa-lib'
         'ctui'
         'glibc'
         'json-c'
         'libgcc'
         'libstdc++'
         'ncurses')
makedepends=('pkgconf'
             'toml11')
checkdepends=('python')
optdepends=('ttf-meslo-nerd: Powerline glyphs')
# It is the former gpd-pocket-mixer, which owned the same files.
conflicts=('gpd-pocket-mixer' 'pocket-mixer')
replaces=('gpd-pocket-mixer')
options=('!debug')
backup=('etc/alsa/conf.d/99-mixer.conf')
install=mixer-gpd.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
# Provisional: set the checksum of mixer-gpd once the tag v$pkgver exists.
sha256sums=('6f644e48f753acf7188a43b57eb1f0e3f52c140267de447da0be078ad384fac5')

build() {
  cd "$pkgname-$pkgver"
  make WERROR=
}

check() {
  cd "$pkgname-$pkgver"
  # -Werror and the sanitizers are development options of upstream: a new compiler
  # warning must not break the package
  make WERROR= SANITIZE= test
}

package() {
  cd "$pkgname-$pkgver"
  make WERROR= DESTDIR="$pkgdir" PREFIX=/usr install
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
