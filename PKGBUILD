# Maintainer: Felitendo
# This PKGBUILD is updated automatically:
# https://github.com/Felitendo/PKGBUILDS

pkgname=waydroid-helper-bin
pkgver=0.3.2
pkgrel=1
pkgdesc="GUI application for Waydroid configuration and extension installation (upstream AppImage)"
arch=('x86_64')
url="https://github.com/waydroid-helper/waydroid-helper"
license=('GPL-3.0-or-later')
# the AppImage bundles Python, GTK4, VTE, adb and fakeroot; these are what is
# left over
depends=('glibc' 'wayland' 'libxcb' 'polkit' 'hicolor-icon-theme')
optdepends=('bindfs: shared folders support'
            'waydroid: the container this tool configures')
provides=('waydroid-helper')
conflicts=('waydroid-helper')
options=('!strip' '!debug')
source=("${pkgname}-${pkgver}.AppImage::${url}/releases/download/v${pkgver}/waydroid-helper-${pkgver}-x86_64.AppImage")
noextract=("${pkgname}-${pkgver}.AppImage")
sha256sums=('7c476d1ca2771df8ee851c830b1b6e082c3d60a2a2a1032128c7ad97b60b936e')

prepare() {
  chmod +x "$srcdir/${pkgname}-${pkgver}.AppImage"
  "$srcdir/${pkgname}-${pkgver}.AppImage" --appimage-extract > /dev/null
}

package() {
  local _root="$srcdir/squashfs-root"

  # upstream's AppImage payload, installed unchanged
  install -d "$pkgdir/opt/$pkgname"
  cp -a "$_root/." "$pkgdir/opt/$pkgname/"
  rm -f "$pkgdir/opt/$pkgname/.DirIcon"

  # The payload is a sharun bundle (since 0.3.2). AppRun runs bin/waydroid-helper
  # with the bundled Python, and waydroid-cli finds the bundled fakeroot next to
  # itself, so both are exec'd by their real path from a wrapper. The paths
  # match what upstream's systemd units and D-Bus service
  # (/usr/bin/waydroid-helper) and polkit policy (/usr/bin/waydroid-cli)
  # expect, so those files can be installed unmodified.
  install -d "$pkgdir/usr/bin"
  cat > "$pkgdir/usr/bin/waydroid-helper" << EOF
#!/bin/sh
export APPDIR=/opt/$pkgname
exec "\$APPDIR/AppRun" "\$@"
EOF
  cat > "$pkgdir/usr/bin/waydroid-cli" << EOF
#!/bin/sh
export APPDIR=/opt/$pkgname
exec "\$APPDIR/bin/waydroid-cli" "\$@"
EOF
  chmod 755 "$pkgdir/usr/bin/waydroid-helper" "$pkgdir/usr/bin/waydroid-cli"

  # desktop integration has to live in the system tree to have any effect.
  # The D-Bus service starts waydroid-mount.service, so the system unit is
  # needed too.
  local _f
  for _f in \
    share/applications/com.jaoushingan.WaydroidHelper.desktop \
    share/metainfo/com.jaoushingan.WaydroidHelper.metainfo.xml \
    share/icons/hicolor/scalable/apps/com.jaoushingan.WaydroidHelper.svg \
    share/polkit-1/actions/com.jaoushingan.WaydroidHelper.policy \
    share/dbus-1/system.d/id.waydro.Mount.conf \
    share/dbus-1/system-services/id.waydro.Mount.service \
    lib/systemd/system/waydroid-mount.service \
    lib/systemd/user/waydroid-monitor.service
  do
    install -Dm644 "$_root/$_f" "$pkgdir/usr/$_f"
  done
  # the bundle ships no license text. GPL-3.0-or-later is in Arch's licenses
  # package, so none is needed here.
}
