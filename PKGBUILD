# Maintainer: Julien Turbide <moi at jturbide dot com>
# SPDX-License-Identifier: 0BSD

pkgname=niri-fx-lite
pkgver=0.28.0
pkgrel=1
pkgdesc='NiriFX window effects and Studio for normal Niri: open, close and resize'
arch=('any')
url='https://github.com/jturbide/niri-fx'
license=('MIT AND GPL-3.0-or-later AND 0BSD')
depends=('niri' 'python' 'hicolor-icon-theme')
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools>=77' 'python-wheel')
checkdepends=('desktop-file-utils' 'python-pillow')
optdepends=(
  'chromium: open Studio in an app window'
  'quickshell: optional QML preset picker'
  'gjs: optional GTK preset picker'
  'gtk4: optional GTK preset picker'
  'libadwaita: optional GTK preset picker'
)
# niri-fx-git provides niri-fx, so this covers both complete packages.
conflicts=('niri-fx')
source=(
  "niri-fx::git+https://github.com/jturbide/niri-fx.git#tag=v${pkgver}"
  'niri-fx-studio.desktop'
  'README.Arch'
  'LICENSE'
)
sha256sums=(
  'SKIP'
  '7a3f838400c76a9b4e50749c77b8e8b285d34a19c8f716a5f916af04a12ebb34'
  'bd85c9753c891e077618f4d09e1b74d952cdfb3fa4488e4817023055e93d021f'
  '336feffd8a99323d56058efe2b2deb3480dcf935dbb6813324c95a7e61bbbca3'
)

prepare() {
  # A repeated build must not package stale modules or several wheels.
  git -C "${srcdir}/niri-fx" clean -dfx
}

build() {
  cd niri-fx || return
  python -m build --wheel --no-isolation
}

check() {
  cd niri-fx || return
  env -u NIRI_SOCKET -u WAYLAND_DISPLAY -u DISPLAY -u DBUS_SESSION_BUS_ADDRESS \
    -u PYTHONPATH -u PYTHONHOME PYTHONNOUSERSITE=1 \
    python -m unittest discover -s tests
  desktop-file-validate "${srcdir}/niri-fx-studio.desktop"
}

package() {
  cd niri-fx || return
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 "${srcdir}/niri-fx-studio.desktop" \
    "${pkgdir}/usr/share/applications/niri-fx-studio.desktop"
  install -Dm644 niri_fx/assets/niri-fx.svg \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/niri-fx.svg"
  install -Dm644 LICENSE THIRD_PARTY.md experimental/COPYING-NIRI \
    -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "${srcdir}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.packaging"
  install -Dm644 "${srcdir}/README.Arch" \
    "${pkgdir}/usr/share/doc/niri-fx/README.Arch"
  install -Dm644 examples/profiles/*.json \
    -t "${pkgdir}/usr/share/doc/niri-fx/examples"
}
