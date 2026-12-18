# Maintainer: ilovemikael <itsmeguys2247 at gmail dot com>

# PKGBUILD 'forked' from libinput-git [https://aur.archlinux.org/packages/libinput-git] by
# Maintainer: Vincent Grande <shoober420@gmail.com>
# Contributor: Andreas Radke <andyrtr@archlinux.org>
pkgname=libinput-nowacom-git
pkgver=1.33.1.r0.g74f13256
pkgrel=1
pkgdesc="Input device management and event handling library - compiled without support for wacom tablets"
url="https://gitlab.freedesktop.org/libinput/libinput"
arch=(x86_64)
license=(MIT)
depends=('mtdev' 'libevdev' 'glibc')
makedepends=('git' 'gtk4' 'meson' 'wayland-protocols' 'check')
checkdepends=('python-pytest')
optdepends=('gtk4: libinput debug-gui'
  'python-pyudev: libinput measure'
  'python-libevdev: libinput measure'
  'python-yaml: used by various tools')
provides=(libinput)
conflicts=(libinput)
source=(git+https://gitlab.freedesktop.org/libinput/libinput)
b2sums=('SKIP')

pkgver() {
  cd libinput
  git describe --long | sed 's/^foo-//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  arch-meson libinput build \
    -Dudev-dir=/usr/lib/udev \
    -Ddocumentation=false -Dlibwacom=false

  meson configure --no-pager build
  meson compile -C build
}

check() {
  meson test -C build --print-errorlogs
}

package() {
  meson install -C build --destdir "$pkgdir"

  install -Dvm644 libinput/COPYING \
    "$pkgdir/usr/share/licenses/libinput/LICENSE"
}
