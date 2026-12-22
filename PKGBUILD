# Maintainer: Chien Wong <m@xv97.com>

pkgname=kurocat
pkgver=1.9.2
pkgrel=1
pkgdesc='Free open-source native desktop cat pet & OBS overlay'
arch=('x86_64' 'aarch64')
url='https://github.com/chanke17/KuroCat'
license=('MIT')
depends=('cairo' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'libgcc'
         'libstdc++' 'libx11' 'libxi' 'pango')
makedepends=('pkgconf')
optdepends=('alsa-lib: sound output through ALSA'
            'libpulse: sound output through PulseAudio or PipeWire'
            'xdg-utils: open the website and skin workshop')
conflicts=('kurocat-bin')
provides=('kurocat')
source=("KuroCat-cpp-${pkgver}.tar.gz::https://github.com/chanke17/KuroCat/archive/refs/tags/v${pkgver}.tar.gz"
        'disable-updates.patch')
sha256sums=('5a74d91004ef13c1c7361408b28890d5b7bb5099a1b224e714f98c5b2ad81168'
            'cf35647da3baac3abe50df8496bfc0ebcb612c5be3c23695ec9d00b0a1271d81')

prepare() {
  cd "KuroCat-${pkgver}"
  patch -Np1 -i "$srcdir/disable-updates.patch"
}

build() {
  cd "KuroCat-${pkgver}"
  ${CXX:-g++} ${CPPFLAGS} ${CXXFLAGS} -std=c++17 linux/src/main.cpp \
    -o kurocat ${LDFLAGS} $(pkg-config --cflags --libs gtk+-3.0 cairo x11 xi) \
    -lpthread -ldl
}

package() {
  cd "KuroCat-${pkgver}"
  install -Dm755 kurocat "$pkgdir/usr/bin/kurocat"
  install -Dm644 linux/kurocat.desktop "$pkgdir/usr/share/applications/kurocat.desktop"
  install -Dm644 linux/kurocat.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/kurocat.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
