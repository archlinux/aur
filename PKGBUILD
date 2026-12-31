# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=GT-STACER
pkgname=${_name,,}
pkgver=26.12
pkgrel=1
pkgdesc='Linux system optimizer and monitor, a modern Qt6 fork of Stacer'
arch=('x86_64' 'aarch64')
url="https://github.com/SalehGNUTUX/$_name"
license=('GPL-3.0-or-later')
depends=('glibc'
         'hicolor-icon-theme'
         'iproute2'
         'libgcc'
         'libstdc++'
         'polkit'
         'procps-ng'
         'qt6-base'
         'qt6-svg'
         'systemd'
         'util-linux')
makedepends=('cmake'
             'qt6-tools')
optdepends=('libnotify: desktop notifications'

            'nvidia-utils: NVIDIA GPU monitoring'

            'flatpak: manage Flatpak applications'

            'pacman-contrib: check for updates without root'

            'squashfs-tools: AppImage integration'

            'ocs-url: install store add-ons'

            'power-profiles-daemon: power profiles'

            'ufw: firewall management'
            'firewalld: firewall management'

            'timeshift: system snapshots'
            'snapper: system snapshots'
            'zfs-utils: system snapshots'

            'rsync: home backup'

            'testdisk: file recovery'

            'udisks2: disk images and removable drives'
            'psmisc: disk images and removable drives'

            '7zip: extract disk images'

            'libisoburn: burn disk images'

            'smartmontools: drive health report'

            'e2fsprogs: surface scan and ext4 formatting'

            'dosfstools: FAT32 formatting'

            'exfatprogs: exFAT formatting'

            'ntfsprogs: NTFS formatting'

            'grub: boot settings'
            'efibootmgr: boot settings'

            'libpulse: keep applications playing audio from being frozen'

            'xorg-xprop: keep the focused window from being frozen on X11')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/${_name}_${pkgver}_STABLE.tar.gz")
sha256sums=('9ae7eda138580493fd45394d154bd6c13398944eb6eebcf47e2749ec4c10411a')

prepare() {
  cd "$_name-${_name}_${pkgver}_STABLE/$_name"
  # Don't search translations in the build directory, only in the installed one
  sed -i '/APP_TRANSLATIONS_BUILD_DIR=/d' gt-stacer/CMakeLists.txt
  # A build chroot runs only a few processes
  sed -i 's/\(procs2\?\.size() >\) 5/\1 1/' tests/core_test.cpp
  # The program leaves out overlay filesystems on purpose, and the root of a build container can be one
  sed -i -e 's/CHECK(hasRoot,/CHECK(hasRoot || QStorageInfo::root().fileSystemType() == "overlay",/' -e 's/^#include <QThread>/&\n#include <QStorageInfo>/' tests/core_test.cpp
}

build() {
  cd "$_name-${_name}_${pkgver}_STABLE/$_name"
  cmake -S . -B build -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=None -Wno-dev
  cmake --build build
}

check() {
  cd "$_name-${_name}_${pkgver}_STABLE/$_name"
  local _qt_modules=(Qt6Core Qt6Network Qt6Concurrent Qt6DBus)
  local _test
  export QT_FORCE_STDERR_LOGGING=1
  for _test in security_test core_test; do
    g++ $CPPFLAGS $CXXFLAGS -std=c++17 -fPIC $(pkg-config --cflags "${_qt_modules[@]}") tests/$_test.cpp -o build/$_test $LDFLAGS build/gt-stacer-core/libgt-stacer-core.a $(pkg-config --libs "${_qt_modules[@]}")
    build/$_test
  done
}

package() {
  cd "$_name-${_name}_${pkgver}_STABLE/$_name"
  DESTDIR="$pkgdir" cmake --install build
}
