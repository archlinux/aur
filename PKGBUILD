# Maintainer: Glucy2 <glucy-2@outlook.com>

_pkgname=whatcable-linux-cli
pkgname=${_pkgname}-git
pkgver=r28.g10c2ba1
pkgrel=1
pkgdesc="Inspect USB devices, cable capabilities and USB-C Power Delivery from the command line (vzaliva's fork)"
arch=('x86_64')
url="https://github.com/vzaliva/${_pkgname}"
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++' 'systemd-libs')
makedepends=('cmake' 'git')
checkdepends=('python')
optdepends=('hwdata: resolve USB vendor names using usb.ids')
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}" 'whatcable-linux')
source=("git+${url}.git")
sha256sums=('SKIP')

pkgver() {
    cd "${_pkgname}"
    printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
    cmake -S "${_pkgname}" -B build \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build
}

check() {
    ctest --test-dir build --output-on-failure
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -Dm644 "${_pkgname}/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
