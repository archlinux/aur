# Maintainer: Alex Indigo <ai@aegis.one>

pkgname=vostop-git
pkgver=0.1.0.r0.g42a4d5f
pkgrel=1
pkgdesc='System monitor and process manager with customizable QML widgets (git)'
arch=('x86_64' 'aarch64')
url='https://github.com/alexindigo/vostop'
license=('GPL-3.0-only')
depends=('glibc' 'libgcc' 'libstdc++' 'qt6-base>=6.10' 'qt6-declarative>=6.10' 'qt6-topqml>=0.3.0')
makedepends=('cmake' 'git')
provides=("vostop=$pkgver")
conflicts=('vostop' 'vostop-bin')
options=('!debug')
source=("vostop::git+$url.git#branch=master" 'vostop.desktop')
sha256sums=('SKIP'
            '0c0f0ad4e3b195f3173e3226ad531f83f538b4fe45fd621ab301760d0cacfc69')

pkgver() {
    cd vostop
    local version
    if version=$(git describe --tags --long --match 'v[0-9]*'); then
        printf '%s' "$version" | sed -E 's/^v//;s/-([0-9]+)-g/.r\1.g/;s/-/./g'
    else
        printf '0.1.0.r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
    fi
}

build() {
    cmake -S vostop -B build \
        -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_SKIP_RPATH=ON -DBUILD_TESTING=OFF
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -Dm644 vostop.desktop "$pkgdir/usr/share/applications/vostop.desktop"
}
