# Maintainer: Yunus Emre YILMAZ <yunusemreyl>

pkgname=omen-space-git
_pkgname=Omen-Space
pkgver=2.9.0.r12.b22f070
pkgrel=1
pkgdesc="Advanced HP Omen/Victus laptop manager for Linux with RGB, Fan, and MUX control"
arch=('x86_64')
url="https://github.com/omenspace/omen-space"
license=('GPL-3.0-only')
depends=('dkms' 'polkit' 'gtk4' 'libadwaita' 'gtk4-layer-shell')
optdepends=(
    'iproute2: Network Booster tc qdisc traffic shaping'
    'nftables: Network Booster DSCP packet prioritization'
    'gamemode: GameMode performance integration'
    'fwupd: Firmware update checks'
)
makedepends=('git' 'gcc' 'make' 'pkg-config' 'rust' 'glib2-devel')
provides=('omen-space')
conflicts=('omen-space' 'hp-laptop-manager' 'omenctl')
# makepkg's default 'lto' adds -flto to CFLAGS: the hidapi crate's static C
# code then becomes GCC LTO bytecode the Rust link can't resolve (hid_* undefined).
options=('!lto')
install=omen-space.install
source=('git+https://github.com/omenspace/omen-space.git')
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/${pkgname%-git}"
  git describe --long --tags | sed 's/\([^-]*-\)g/r\1/;s/-/./g' | sed 's/^v//'
}

build() {
  cd "$srcdir/${pkgname%-git}"
  cargo build --release --locked
}

package() {
  cd "$srcdir/${pkgname%-git}"

  # Install directories
  mkdir -p "$pkgdir/usr/libexec/omen-space"
  mkdir -p "$pkgdir/etc/omen-space"
  mkdir -p "$pkgdir/etc/dbus-1/system.d"
  mkdir -p "$pkgdir/usr/share/dbus-1/system-services"
  mkdir -p "$pkgdir/usr/share/polkit-1/actions"
  mkdir -p "$pkgdir/usr/lib/systemd/system"
  mkdir -p "$pkgdir/usr/lib/sysusers.d"
  mkdir -p "$pkgdir/usr/lib/udev/rules.d"
  mkdir -p "$pkgdir/usr/bin"
  mkdir -p "$pkgdir/usr/share/applications"
  mkdir -p "$pkgdir/usr/share/dbus-1/services"
  mkdir -p "$pkgdir/usr/share/pixmaps"
  mkdir -p "$pkgdir/usr/share/icons/hicolor/512x512/apps"
  mkdir -p "$pkgdir/usr/share/omen-space/assets"
  mkdir -p "$pkgdir/etc/xdg/autostart"
  mkdir -p "$pkgdir/usr/lib/modules-load.d"

  # Binaries
  cp target/release/omen-space-daemon "$pkgdir/usr/libexec/omen-space/"
  cp target/release/omen-cli "$pkgdir/usr/bin/"
  cp target/release/omen-tray "$pkgdir/usr/bin/"
  cp target/release/omen-gui "$pkgdir/usr/bin/"
  # Quick HUD overlay (Shift+F2). omen-tray starts it on demand; without this binary
  # the hotkey silently does nothing on a package-based install.
  cp target/release/omen-overlay "$pkgdir/usr/bin/"

  # System configuration files
  cp data/org.hp.omen.conf "$pkgdir/etc/dbus-1/system.d/"
  cp data/org.hp.omen.service "$pkgdir/usr/share/dbus-1/system-services/"
  cp data/org.hp.omen.policy "$pkgdir/usr/share/polkit-1/actions/"
  cp data/omen-space-daemon.service "$pkgdir/usr/lib/systemd/system/"
  cp data/sysusers.d/omen-space.conf "$pkgdir/usr/lib/sysusers.d/"
  cp data/99-omen-space.rules "$pkgdir/usr/lib/udev/rules.d/"

  # Desktop integration and assets
  cp data/org.hp.OmenSpace.desktop "$pkgdir/usr/share/applications/"
  cp data/org.hp.OmenSpace.service "$pkgdir/usr/share/dbus-1/services/"
  cp src/omen-gui/assets/omenspace.png "$pkgdir/usr/share/pixmaps/omenspace.png"
  cp src/omen-gui/assets/omenspace.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/omenspace.png"
  cp -r src/omen-gui/assets/* "$pkgdir/usr/share/omen-space/assets/"

  # Autostart tray
  cat <<EOF > "$pkgdir/etc/xdg/autostart/omenspace-tray.desktop"
[Desktop Entry]
Name=OMENSpace Tray
Comment=OMENSpace System Tray Icon
Exec=/usr/bin/omen-tray
Icon=omenspace
Terminal=false
Type=Application
Categories=Utility;
EOF

  # DKMS Driver
  _dkms_dir="$pkgdir/usr/src/hp-omen-extra-${pkgver}"
  mkdir -p "$_dkms_dir"
  cp driver/hp-wmi.c "$_dkms_dir/"
  cp driver/hp-omen-extra.c "$_dkms_dir/"
  cp driver/Makefile "$_dkms_dir/"
  cp driver/dkms.conf "$_dkms_dir/"

  # Load both drivers at boot (setup.sh writes the same list to
  # /etc/modules-load.d/hp-omen-extra.conf, which takes precedence).
  printf 'hp_wmi\nhp_omen_extra\n' > "$pkgdir/usr/lib/modules-load.d/hp-omen-extra.conf"

  # Set version in dkms.conf
  sed -i "s/PACKAGE_VERSION=.*/PACKAGE_VERSION=\"${pkgver}\"/" "$_dkms_dir/dkms.conf"
}
