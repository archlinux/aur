# Maintainer: sphekes <sphekes@qq.com>

pkgname=kerything-bin
_pkgname=kerything
pkgver=2.10.0
pkgrel=1
pkgdesc='Fast file search for Linux block devices (prebuilt binary)'
arch=('x86_64')
url='https://github.com/Reikooters/kerything'
license=('GPL-3.0-or-later')
depends=(
  'abseil-cpp'
  'e2fsprogs'
  'glibc'
  'hicolor-icon-theme'
  'kcolorscheme'
  'kcompletion'
  'kconfig'
  'kconfigwidgets'
  'kcoreaddons'
  'kguiaddons'
  'kio'
  'kjobwidgets'
  'kservice'
  'kwidgetsaddons'
  'kxmlgui'
  'libgcc'
  'libglvnd'
  'libstdc++'
  'onetbb'
  'qt6-base'
  're2'
  'systemd-libs'
  'util-linux-libs'
)
checkdepends=('desktop-file-utils')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
install='kerything.install'
source=(
  "${_pkgname}-${pkgver}-archlinux-x86_64.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-archlinux-x86_64.tar.gz"
  'kerything.sysusers'
)
noextract=("${_pkgname}-${pkgver}-archlinux-x86_64.tar.gz")
sha256sums=(
  'd9dbed8a119831d18eece0ca4f3307c4bca7d8750d7982d22fd70e8646dbdade'
  '48c7f0f33eb8fd13c05fe26c2447b9f275061ee286e86b1b80cea98ba3c1503c'
)

prepare() {
  rm -rf extracted
  mkdir -p extracted
  bsdtar --no-same-owner -xf "${_pkgname}-${pkgver}-archlinux-x86_64.tar.gz" -C extracted
}

check() {
  desktop-file-validate extracted/usr/share/applications/net.reikooters.kerything.desktop
}

package() {
  install -Dm755 extracted/usr/bin/kerything "$pkgdir/usr/bin/kerything"
  install -Dm755 extracted/usr/bin/kerythingd "$pkgdir/usr/bin/kerythingd"

  install -Dm644 extracted/usr/lib/systemd/system/kerythingd.service \
    "$pkgdir/usr/lib/systemd/system/kerythingd.service"
  install -Dm644 extracted/usr/lib/systemd/system/kerythingd.socket \
    "$pkgdir/usr/lib/systemd/system/kerythingd.socket"

  install -Dm644 kerything.sysusers "$pkgdir/usr/lib/sysusers.d/kerything.conf"

  install -Dm644 extracted/usr/share/applications/net.reikooters.kerything.desktop \
    "$pkgdir/usr/share/applications/net.reikooters.kerything.desktop"

  local size
  for size in 16 32 48 256; do
    install -Dm644 "extracted/usr/share/icons/hicolor/${size}x${size}/apps/kerything.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/kerything.png"
  done

  install -Dm644 extracted/usr/share/licenses/kerything/LICENSE \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
