# Maintainer: Chien Wong <m@xv97.com>

pkgname=kurocat
pkgver=1.7.3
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
sha256sums=('901c7901b707dddbbec0426308e372ff5f0cdee013ef45f775b0437d17a54453'
            '96662c952a98d3e3ca1dc47c69c199196c0bac9798fd1509d565032250cd2521')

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
