# Maintainer: Alex Indigo <iam@alexindigo.com>

pkgname=iput
pkgver=0.1.15
pkgrel=1
pkgdesc='iPod sync tool for music and music videos'
arch=('x86_64')
url='https://github.com/atmosphera-dev/iput'
license=('GPL-3.0-or-later')
depends=('qt6-base>=6.8' 'qt6-declarative>=6.8' 'qt6-svg' 'libgpod' 'taglib>=2.0' 'sqlite' 'ffmpeg' 'glib2' 'udisks2' 'noto-fonts-cjk' 'ttf-liberation')
optdepends=(
    'xdg-desktop-portal: choose folders and cover images in the app'
    'xdg-desktop-portal-gtk: file chooser for GTK-based desktops'
    'xdg-desktop-portal-kde: file chooser for KDE Plasma'
)
makedepends=('cmake>=3.28' 'ninja' 'qt6-tools' 'cppcheck')
provides=('iput-cli')
conflicts=('iput-git' 'iput-bin' 'iput-cli' 'iput-cli-bin' 'iput-cli-git')
options=('!debug')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('a59db26c5221845998e5d6ce1b79f23d0c3f72fb029f2e3f35f64e695c0a0ad6')

build() {
    cd "$srcdir"
    cmake -S "${srcdir}/iput-${pkgver}" -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=Release -DCMAKE_SKIP_RPATH=ON \
        -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_INSTALL_LIBDIR=lib \
        -DCMAKE_INSTALL_DATADIR=share -DBUILD_TESTING=ON
    cmake --build build
}

check() {
    cd "$srcdir"
    QT_QPA_PLATFORM=offscreen ctest --test-dir build --output-on-failure -LE real-device
}

package() {
    cd "$srcdir"
    DESTDIR="$pkgdir" cmake --install build
}
