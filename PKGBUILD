# Maintainer: Vittorino_4213
# Contributor: Felix Yan <felixonmars@archlinux.org>
# Contributor: Antonio Rojas <arojas@archlinux.org>
# Contributor: Andrea Scarpino <andrea@archlinux.org>

pkgname=kwin-osd-bottom
provides=(kwin)
conflicts=(kwin)
pkgver=6.8.4
_dirver=$(echo $pkgver | cut -d. -f1-3)
pkgrel=3
pkgdesc='An easy to use, but flexible, Wayland compositor (with the OSD placed at the bottom of the screen)'
arch=(x86_64)
url='https://kde.org/plasma-desktop/'
license=(LGPL-2.0-or-later)
depends=(
  aurorae
  breeze
  glibc
  iio-sensor-proxy
  plasma-activities
  kauth
  kcmutils
  kcolorscheme
  kconfig
  kcoreaddons
  kcrash
  kdbusaddons
  kdeclarative
  kdecoration
  kglobalaccel
  kglobalacceld
  kguiaddons
  ki18n
  kidletime
  kirigami
  kitemmodels
  knewstuff
  knighttime
  knotifications
  kpackage
  kquickcharts
  krunner
  kscreenlocker
  kservice
  ksvg
  kwayland
  kwidgetsaddons
  kwindowsystem
  kxmlgui
  lcms2
  libcanberra
  libdisplay-info
  libdrm
  libei
  libepoxy
  libevdev
  libgcc
  libinput
  libpipewire
  libqaccessibilityclient-qt6
  libstdc++
  libxcb
  libxcvt
  libxkbcommon
  mesa
  milou
  pipewire-session-manager
  libplasma
  qt6-5compat
  qt6-base
  qt6-declarative
  qt6-svg
  qt6-tools
  systemd-libs
  vulkan-icd-loader
  wayland
  xcb-util-keysyms
  xcb-util-wm
)
makedepends=(
  extra-cmake-modules
  kdoctools
  krunner
  plasma-wayland-protocols
  python
  vulkan-headers
  wayland-protocols
  xorg-xwayland
)
optdepends=(
  'plasma-keyboard: virtual keyboard'
)
groups=(
  plasma
)
source=(
  https://download.kde.org/stable/plasma/$_dirver/kwin-$pkgver.tar.xz{,.sig}
  https://invent.kde.org/plasma/kwin/-/commit/610e4f3b0fa4c97838f28c981321e8ec2068aef2.patch
)
sha256sums=('f5aab060c861f0961b747585da631d7bd781052d5096335af2afbec535daad2b'
            'SKIP'
            '82e522e47e8eb316a6a4c75c602c32226687678d21267889bf6066900022c8f2')
validpgpkeys=('E0A3EB202F8E57528E13E72FD7574483BB57B18D'  # Jonathan Esk-Riddell <jr@jriddell.org>
              '58743C0A93487794BC44ECE873C3D7758E7A544A'  # Bhushan Shah <bshah@kde.org>
              'D07BD8662C56CB291B316EB2F5675605C74E02CF'  # David Edmundson <davidedmundson@kde.org>
              '90A968ACA84537CC27B99EAF2C8DF587A6D4AAC1'  # Nicolas Fella <nicolas.fella@kde.org>
              '1FA881591C26B276D7A5518EEAAF29B42A678C20') # Marco Martin <notmart@gmail.com>

prepare() {
  # Move the OSD (volume/brightness/etc. popups) to the bottom of the screen
  sed -i 's|const int y = area.top() + 2 \* area.height() / 3 - size.height() / 2;|const int y = area.top() + area.height() - size.height() - 60;|' kwin-$pkgver/src/placement.cpp
  grep -qF 'const int y = area.top() + area.height() - size.height() - 60;' kwin-$pkgver/src/placement.cpp || {
    echo "OSD placement patch did not apply: src/placement.cpp changed upstream" >&2
    return 1
  }
  patch -d kwin-$pkgver -p1 < 610e4f3b0fa4c97838f28c981321e8ec2068aef2.patch # Fix screencasting regression
}

build() {
  cmake -B build  -S kwin-$pkgver \
    -DKDE_INSTALL_LIBEXECDIR=lib \
    -DBUILD_TESTING=OFF
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
