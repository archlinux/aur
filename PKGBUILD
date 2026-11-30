# Maintainer: Connor Langan <connorjameslangan@gmail.com>
pkgname=mechsim
pkgver=2.0.0
pkgrel=1
pkgdesc="Mechanical keyboard sound simulator"
arch=('x86_64')
url="https://github.com/cjlangan/mechsim"
license=('MIT')

depends=(
  'glibc'
  'libpulse'
  'libsndfile'
  'unzip'
)

optdepends=(
  'libnotify: desktop notifications'
  'pipewire-pulse: audio output through PipeWire'
  'pulseaudio: audio output through PulseAudio'
)

source=("https://github.com/cjlangan/mechsim/releases/download/v${pkgver}/mechsim-${pkgver}.tar.gz")
sha256sums=('abc39a7ae8919ba1b3bf548e59580dd8c820a31e0d1e08a3550d4012c883242e')

build() {
  cd "$srcdir/mechsim-${pkgver}"
  make PREFIX=/usr
}

package() {
  cd "$srcdir/mechsim-${pkgver}"
  make DESTDIR="$pkgdir" PREFIX=/usr install
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
