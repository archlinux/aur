# Maintainer: Alex Indigo <iam@alexindigo.com>

pkgname=iput-git
pkgver=0.1.17.r0.gceb1347efeff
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
makedepends=('cmake>=3.28' 'ninja' 'qt6-tools' 'git' 'cppcheck')
provides=('iput' 'iput-cli')
conflicts=('iput' 'iput-bin' 'iput-cli' 'iput-cli-bin' 'iput-cli-git')
options=('!debug')
source=("${pkgname}::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
    cd "${srcdir}/${pkgname}"
    local version commit_count revision
    if version=$(git describe --long --tags --match 'v[0-9]*' --abbrev=12 2>/dev/null); then
        version=${version#v}
        printf '%s\n' "$version" | sed -E 's/-([0-9]+)-g/.r\1.g/; s/-/./g'
    else
        commit_count=$(git rev-list --count HEAD)
        revision=$(git rev-parse --short=12 HEAD)
        printf '0.r%s.g%s\n' "$commit_count" "$revision"
    fi
}

build() {
    cd "$srcdir"
    cmake -S "${srcdir}/iput-git" -B build -G Ninja \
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
