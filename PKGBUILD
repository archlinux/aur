# Maintainer: Chien Wong <m@xv97.com>

pkgname=kurocat
pkgver=1.10.0
pkgrel=1
pkgdesc='Free open-source native desktop cat pet & OBS overlay'
arch=('x86_64' 'aarch64')
url='https://github.com/chanke17/KuroCat'
license=('MIT')
depends=('cairo' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'libgcc'
         'libstdc++' 'libx11' 'libxi' 'pango')
makedepends=('pkgconf')
optdepends=('alsa-lib: sound output through ALSA'
            'libpulse: sound output through PulseAudio or PipeWire'
            'xdg-utils: open the website and skin workshop')
conflicts=('kurocat-bin')
provides=('kurocat')
source=("KuroCat-cpp-${pkgver}.tar.gz::https://github.com/chanke17/KuroCat/archive/refs/tags/v${pkgver}.tar.gz"
        'disable-updates.patch')
sha256sums=('5f9812deb26f450c02dbfe734368ca387404759a69cfb4ca54abf20a65e314ae'
            'c8b5e7ce9b82fecaf93008ab3ef7bd3d9a2c578d8d8e11646965e57bf989e846')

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
