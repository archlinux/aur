# Maintainer: adogecheems <adogecheems@outlook.com>
#
# Generated from the already-validated Arch package in the matching GitHub
# release. Do not edit the generated PKGBUILD; update the source package and
# rerun packaging/linux/scripts/generate-aur-bin.sh instead.

pkgname=panasonic-posture-manager-bin
pkgver=3.2.0
pkgrel=1
pkgdesc='Prebuilt posture management and screen orientation for convertible Linux 2-in-1 laptops'
arch=('x86_64')
url='https://github.com/adogecheems/panasonic-posture-manager'
license=('AGPL-3.0-or-later')
depends=(
  'python-cairo'
  'gtk4>=4.12'
  'libadwaita>=1.4'
  'python>=3.11'
  'python-gobject'
  'systemd'
  'polkit'
  'dbus'
  'iio-sensor-proxy'
)
optdepends=(
  'gnome-shell: GNOME session notification server and desktop integration'
  'mutter: display rotation and orientation lock on GNOME Wayland'
  'gnome-settings-daemon: touchscreen orientation-lock GSettings schema on GNOME'
  'kscreen: display rotation and auto-rotate policy on Plasma 6.8+ (kscreenctl)'
  'libkscreen: display rotation and auto-rotate policy on Plasma 6.0-6.7 (kscreen-doctor)'
)
provides=('panasonic-posture-manager')
conflicts=('panasonic-posture-manager')
options=('!strip' '!debug')
install="${pkgname}.install"

_archive="panasonic-posture-manager-${pkgver}-1-x86_64.pkg.tar.zst"
source=("${_archive}::https://github.com/adogecheems/panasonic-posture-manager/releases/download/v${pkgver}/${_archive}")
sha256sums=('dae73209209a43f08da16ef1e79d0aa087347e4d11fa8b884e38a0597aaeb158')

package() {
  bsdtar --no-same-owner -xf "${srcdir}/${_archive}" -C "${pkgdir}" usr
  if [[ ! -f ${pkgdir}/usr/lib/panasonic-posture-manager/python/panasonic_posture/__init__.py ]]; then
    echo 'error: release archive lacks the version-independent Python payload; rebuild it from source' >&2
    return 1
  fi
}
