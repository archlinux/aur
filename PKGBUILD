# Maintainer: Matteo Bonanomi <mbonanomi.dev@proton.me>

pkgname=xfce4-meowmenu-plugin
_upstream_version=1.0.0
pkgver=1.0.0
pkgrel=1
pkgdesc="Modern menu launcher plugin for the Xfce panel"
arch=('x86_64')
url="https://github.com/matteobonanomi/xfce4-meowmenu-plugin"
license=('GPL-2.0-or-later')
depends=('exo' 'garcon' 'glib2' 'gtk3'
         'libxfce4ui' 'libxfce4util' 'xfce4-panel' 'xfconf')
# base-devel is assumed present (standard makepkg requirement) and is NOT
# listed here. meson/ninja are real build inputs not guaranteed by base-devel.
makedepends=('gettext' 'git' 'meson' 'ninja' 'pkgconf')
checkdepends=('dbus' 'xorg-server-xvfb' 'xorg-xauth')
source=("${pkgname}-${_upstream_version}.tar.gz::${url}/archive/refs/tags/v${_upstream_version}.tar.gz")
sha256sums=('b2799e01bb79d3a714ea0a722c49c6eb66e755c7a06a6d9fa96c69029f8d02e4')

build() {
  cd "${srcdir}"
  # Prefer arch-meson (sets Arch's standard prefix/flags). Fall back to an
  # explicit meson setup when the image lacks the helper, without touching the
  # project's own Meson files.
  if command -v arch-meson >/dev/null 2>&1; then
    arch-meson "${pkgname}-${_upstream_version}" build \
      -Daccountsservice=disabled -Dgtk-layer-shell=disabled
  else
    meson setup "${pkgname}-${_upstream_version}" build \
      --prefix=/usr --buildtype=plain --wrap-mode=nodownload \
      -Daccountsservice=disabled -Dgtk-layer-shell=disabled
  fi
  meson compile -C build
}

check() {
  local status=0
  cd "${srcdir}"
  GTK_THEME=Adwaita \
  GDK_BACKEND=x11 \
  MEOWMENU_REQUIRE_DISPLAY=1 \
  MEOWMENU_REQUIRE_XFCONF=1 \
    xvfb-run -a meson test -C build --print-errorlogs || status=$?
  python3 "${srcdir}/${pkgname}-${_upstream_version}/tests/test_suite_metrics.py" \
    --verify build/meson-info/intro-tests.json build/meson-logs/testlog.json || return 1
  return "${status:-0}"
}

package() {
  cd "${srcdir}"
  meson install -C build --destdir "${pkgdir}"
}
