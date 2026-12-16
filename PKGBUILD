# Maintainer: Akira Lyu <akira.uestc@gmail.com>

_pkgname=noctalia-desktop
pkgname=${_pkgname}-git
pkgver=0.1.0.r1800.g2b562bc
pkgrel=2
pkgdesc='Transparent Wayland desktop icon layer for Noctalia Shell'
arch=('x86_64' 'aarch64')
url='https://github.com/AkiraLyu/noctalia-desktop'
license=('GPL-2.0-or-later')
depends=(
  'glib2'
  'glibc'
  'kwindowsystem'
  'layer-shell-qt'
  'libfm-qt'
  'libgcc'
  'libstdc++'
  'qt6-base'
  'wayland'
)
makedepends=(
  'cmake'
  'git'
  'ninja'
  'qt6-tools'
)
optdepends=(
  'gvfs: trash monitoring and virtual/remote volume support'
  'noctalia: theme palette sync, wallpaper picker, and desktop widget avoidance'
  'sushi: external Quick Look file previewer'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source=("${_pkgname}::git+https://github.com/AkiraLyu/noctalia-desktop.git")
sha256sums=('SKIP')

pkgver() {
  cd "${_pkgname}"
  if git describe --long --tags --abbrev=7 >/dev/null 2>&1; then
    git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
  else
    local _ver
    _ver="$(sed -nE 's/^[[:space:]]*VERSION[[:space:]]+([0-9]+\.[0-9]+\.[0-9]+).*/\1/p' CMakeLists.txt | head -n1)"
    printf '%s.r%s.g%s' "${_ver:-0.1.0}" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

build() {
  local cmake_options=(
    -B build
    -S "${_pkgname}"
    -G Ninja
    -DCMAKE_BUILD_TYPE=None
    -DCMAKE_INSTALL_PREFIX=/usr
    -DCMAKE_INSTALL_SYSCONFDIR=/etc
    -DBUILD_TESTING=ON
    -DQT_NO_PRIVATE_MODULE_WARNING=ON
    -Wno-author
  )
  cmake "${cmake_options[@]}"
  cmake --build build
}

check() {
  QT_QPA_PLATFORM=offscreen ctest --test-dir build --output-on-failure
}

package() {
  depends+=('libfm-qt6.so')

  DESTDIR="${pkgdir}" cmake --install build

  # Upstream ships /etc/xdg/autostart/noctalia-desktop.desktop with
  # X-GNOME-Autostart-enabled=false, which systemd-xdg-autostart-generator
  # ignores (causing unwanted startup in KDE/GNOME). Remove the autostart entry
  # and install it as a hidden desktop entry so xdg-desktop-portal can resolve
  # the noctalia-desktop app ID.
  local _autostart="${pkgdir}/etc/xdg/autostart/${_pkgname}.desktop"
  if [[ -f "${_autostart}" ]]; then
    if [[ ! -f "${pkgdir}/usr/share/applications/${_pkgname}.desktop" ]]; then
      install -dm755 "${pkgdir}/usr/share/applications"
      sed '/^X-GNOME-Autostart-enabled=/d' "${_autostart}" \
        > "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
      chmod 644 "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
    fi
    rm -f "${_autostart}"
    rmdir --ignore-fail-on-non-empty \
      "${pkgdir}/etc/xdg/autostart" \
      "${pkgdir}/etc/xdg" \
      "${pkgdir}/etc" 2>/dev/null || true
  fi

  install -Dm644 "${_pkgname}/README.md" -t "${pkgdir}/usr/share/doc/${_pkgname}"
}
