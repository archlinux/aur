# Maintainer: Jaroslav Bolek <jarris@post.cz>
pkgname=lenovo-legion-linux-toolkit-beta
srcname=LenovoLegion
# Development package of the current state of the repository (the release package is lenovo-legion-linux-toolkit-release
# in the AUR, built from the tag release/<version>), version by pkgver(): <last release>.r<commits>.g<commit>
pkgver=2.34.0.beta.7
pkgrel=1
pkgdesc="Lenovo Legion Linux Toolkit - for Lenovo Legion laptops"
arch=("x86_64")
url="git+https://github.com/bolekjar/lenovo-legion-linux-toolkit.git#tag=release/${pkgver}"
license=('GPL-2.0-only')
# make, gcc: DKMS builds the kernel modules for every new kernel; cuda: only nvml.h and the stub library for the build
depends=("qt6-base" "qt6-5compat" "qt6-declarative" "qt6-svg" "protobuf" "hidapi" "dkms" "make" "gcc")
makedepends=("git" "cuda" "rust" "pkgconf")
optdepends=("nvidia-utils: NVIDIA GPU (NVML module: clocks, power, temperature, clock offsets)")
conflicts=("lenovo-legion-linux-toolkit" "lenovo-legion-linux-toolkit-release")
source=("$pkgname-$pkgver::$url")
sha256sums=('SKIP')
install=default.install
qmake=qmake6

package() {

  #prepare directories
  mkdir -p $pkgdir/opt/$pkgname-$pkgver
  mkdir -p $pkgdir/usr/src/$pkgname-$pkgver
  mkdir -p $pkgdir/usr/lib/systemd/system/
  mkdir -p $pkgdir/usr/lib/sysusers.d/
  mkdir -p $pkgdir/usr/lib/tmpfiles.d/
  mkdir -p $pkgdir/etc/modprobe.d/
  mkdir -p $pkgdir/usr/share/applications/
  mkdir -p $pkgdir/etc/udev/rules.d/
  mkdir -p $pkgdir/usr/share/dbus-1/system.d/
  mkdir -p $pkgdir/etc/xdg/autostart/


  ln -s $pkgname-$pkgver $pkgdir/opt/$srcname

  #dms driver
  cp $srcdir/$pkgname-$pkgver/$srcname-dkms/* $pkgdir/usr/src/$pkgname-$pkgver
  # version of the DKMS package and of the kernel modules (MODULE_VERSION)
  sed -i "s/^PACKAGE_VERSION=.*/PACKAGE_VERSION=\"$pkgver\"/" $pkgdir/usr/src/$pkgname-$pkgver/dkms.conf

  #settings
  cp $srcdir/$pkgname-$pkgver/$srcname-dkms/blacklist-lenovo-legion.conf $pkgdir/etc/modprobe.d/
  cp $srcdir/$pkgname-$pkgver/$srcname-dkms/99-rapl-readonly.rules $pkgdir/etc/udev/rules.d
  cp $srcdir/$pkgname-$pkgver/$srcname-dkms/rapl-readonly.sh $pkgdir/opt/$pkgname-$pkgver/
  chmod 755 $pkgdir/opt/$pkgname-$pkgver/rapl-readonly.sh

  #daemon, gui
  $qmake $srcdir/$pkgname-$pkgver/$srcname/ -o $srcdir/$pkgname-$pkgver/$srcname/Makefile
  make -C $srcdir/$pkgname-$pkgver/$srcname/

  #daemon, gui, dkms
  cp -r $srcdir/$pkgname-$pkgver/$srcname/Installation/* $pkgdir/opt/$pkgname-$pkgver
  # settings and logs are outside of the directory of the version (/var/lib/lenovo-legion, /var/log/lenovo-legion,
  # the settings of the GUI and its log in the home of the user), the directories of the build are not packaged
  rm -rf $pkgdir/opt/$pkgname-$pkgver/log $pkgdir/opt/$pkgname-$pkgver/data
  # daemon modules (.so) are loaded by the root daemon: root only, the daemon refuses group/other writable files
  chmod 755 $pkgdir/opt/$pkgname-$pkgver/modules
  chmod 644 $pkgdir/opt/$pkgname-$pkgver/modules/*.so
  # settings of the daemon (readable by the group legion), its logs (readable by the group legion), set by
  # systemd-tmpfiles after the group is created
  printf 'd /var/lib/lenovo-legion 2750 root legion -\nd /var/log/lenovo-legion 2750 root legion -\nd /opt/%s/modules 0755 root root -\n' "$pkgname-$pkgver" > $pkgdir/usr/lib/tmpfiles.d/lenovo-legion.conf

  #daemon setings
  cp $srcdir/$pkgname-$pkgver/$srcname/$srcname-Daemon/lenovo-legion-daemon.service $pkgdir/usr/lib/systemd/system/
  cp $srcdir/$pkgname-$pkgver/$srcname/$srcname-Daemon/lenovo-legion.sysusers $pkgdir/usr/lib/sysusers.d/lenovo-legion.conf
  # D-Bus interface of the daemon on the system bus
  cp $srcdir/$pkgname-$pkgver/$srcname/$srcname-Daemon/io.github.bolekjar.LenovoLegion.conf $pkgdir/usr/share/dbus-1/system.d/

  #notification agent of the user sessions (desktop notifications)
  cp $srcdir/$pkgname-$pkgver/$srcname/$srcname-Agent/lenovo-legion-agent.desktop $pkgdir/etc/xdg/autostart/
  cp $srcdir/$pkgname-$pkgver/$srcname/$srcname-Daemon/lenovo-legion-setup.sh $pkgdir/opt/$pkgname-$pkgver/
  chmod 755 $pkgdir/opt/$pkgname-$pkgver/lenovo-legion-setup.sh
  cp $srcdir/$pkgname-$pkgver/$srcname/$srcname-Daemon/lenovo-legion-cleanup.sh $pkgdir/opt/$pkgname-$pkgver/
  chmod 755 $pkgdir/opt/$pkgname-$pkgver/lenovo-legion-cleanup.sh

  #kde menu entry
  cp $srcdir/$pkgname-$pkgver/$srcname/$srcname-Application/LenovoLegion.desktop $pkgdir/usr/share/applications/
  # AppStream metadata (name, developer, license, description of the software centers)
  install -D -m 644 $srcdir/$pkgname-$pkgver/$srcname/$srcname-Application/io.github.bolekjar.LenovoLegion.metainfo.xml \
      $pkgdir/usr/share/metainfo/io.github.bolekjar.LenovoLegion.metainfo.xml
  # icon of the menu entries and of the software centers
  install -D -m 644 $srcdir/$pkgname-$pkgver/$srcname/$srcname-Application/LenovoLegionIco.png \
      $pkgdir/usr/share/icons/hicolor/256x256/apps/io.github.bolekjar.LenovoLegion.png

  #command line interface
  # debug symbols for the debug package (makepkg option debug): the release profile of cargo strips them, also the ones
  # of DEBUG_RUSTFLAGS, without the debug info of the profile (gdb-add-index: "No debugging symbols")
  CARGO_PROFILE_RELEASE_DEBUG=2 cargo build --manifest-path $srcdir/$pkgname-$pkgver/lenovo-legion-cli/Cargo.toml -r
  cp $srcdir/$pkgname-$pkgver/lenovo-legion-cli/target/release/lenovo-legion-cli $pkgdir/opt/$pkgname-$pkgver
}
