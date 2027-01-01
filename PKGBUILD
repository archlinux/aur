# Maintainer: Ammonium <diego.garcia.cr@gmail.com>

pkgname=niri-kdeconnect-fix-git
pkgver=r1.3a23d7d
pkgrel=1
pkgdesc="RemoteDesktop portal backend for KDE Connect and Deskflow remote input on niri"
arch=(x86_64 aarch64)
url="https://github.com/risenburn/niri-kdeconnect-fix"
license=(MIT)
depends=(glibc libei libgcc libstdc++ libxkbcommon qt6-base wayland xdg-desktop-portal)
makedepends=(cmake git)
checkdepends=(dbus)
optdepends=('kdeconnect: control this machine from a phone'
            'deskflow: share a keyboard and mouse between machines')
provides=("${pkgname%-git}=${pkgver}")
conflicts=("${pkgname%-git}")
install="${pkgname%-git}.install"
source=("${pkgname%-git}::git+${url}.git")
b2sums=('SKIP')

pkgver() {
  cd "${pkgname%-git}"
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  # The libei submodule is only needed when the system libei is older than 1.6.
  cmake -S "${pkgname%-git}" -B build \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DNKCF_USE_BUNDLED_LIBEI=OFF \
    -Wno-dev
  cmake --build build --parallel "$(nproc)"
}

check() {
  ctest --test-dir build --output-on-failure --parallel "$(nproc)"
}

package() {
  DESTDIR="${pkgdir}" cmake --install build

  # Arch keeps packaged user units in /usr/lib/systemd/user.
  install -d "${pkgdir}/usr/lib/systemd"
  mv "${pkgdir}/usr/share/systemd/user" "${pkgdir}/usr/lib/systemd/user"
  rmdir "${pkgdir}/usr/share/systemd"

  install -Dm644 "${pkgname%-git}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
  install -Dm644 "${pkgname%-git}/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}/"
}
