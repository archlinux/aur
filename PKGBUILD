# Maintainer: Simon Perry <aur [at] sanxion [dot] net>
# Contributor: Jonas Nyrén <jonas.nyren*mindkiller.com>

pkgname=sidplayfp
pkgver=3.4.0
pkgrel=2
pkgdesc="Sidplay2 fork with improved filter emulation"
arch=('x86_64')
url="https://github.com/libsidplayfp/sidplayfp"
license=('GPL-2.0-only')
depends=('libsidplayfp' 'libstdc++')
optdepends=('pipewire-pulse: PulseAudio backend (via PipeWire)'
            'pulseaudio: PulseAudio backend'
            'pipewire-jack: JACK backend (via PipeWire)'
            'jack2: JACK backend'
            'alsa-lib: ALSA backend')
source=("${pkgname}-${pkgver}.tar.gz"::"${url}/archive/refs/tags/v${pkgver}.tar.gz")

sha256sums=('4da7365384774343e23649b6f62ea65b58217f77c25e51408ec8639a18fd7e61')

prepare() {
  cd ${srcdir}/${pkgname}-${pkgver}

  autoreconf -vfi
}

build() {
  cd ${srcdir}/${pkgname}-${pkgver}

  ./configure --prefix=/usr --enable-pulseaudio --enable-jack
  make
}

package() {
  cd ${srcdir}/${pkgname}-${pkgver}

  make DESTDIR="${pkgdir}" install
}

