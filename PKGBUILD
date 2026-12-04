# Maintainer: TwilightMC OSS <https://github.com/BlackCatOfficialytb/TwilightMC-OSS>
pkgname=twilightmc-star-bin
pkgver=0.8.0~b2
pkgrel=1
pkgdesc="TwilightMC launcher (Star beta)"
arch=('x86_64')
url="https://github.com/BlackCatOfficialytb/TwilightMC-OSS"
license=('AGPL-3.0-or-later' 'Apache-2.0')
depends=('webkit2gtk-4.1' 'gtk3' 'openssl' 'alsa-lib' 'dbus')
provides=('twilightmc' 'twilightmc-bin')
conflicts=('twilightmc' 'twilightmc-bin')
options=('!strip' '!debug')
source=('twilight-v0.8.0b2-linux-gcc-x86_64.tar.zst::https://github.com/BlackCatOfficialytb/TwilightMC-OSS/releases/download/v0.8.0b2/twilight-v0.8.0b2-linux-gcc-x86_64.tar.zst'
        'logo.png::https://github.com/BlackCatOfficialytb/TwilightMC-OSS/blob/main/crates/twilight-ui/ui/public/logo.png?raw=true')
sha256sums=('b5d845f2d2040934bbb6a52be6f8eac6cd00ff4c283acf21486758706b1d4e5f'
            'SKIP')

package() {
  cd "$srcdir" || return 1
  tar -xf 'twilight-v0.8.0b2-linux-gcc-x86_64.tar.zst'
  local bin
  bin="$(find "$srcdir" -maxdepth 4 -type f -name 'twilight' -perm -u+x -print -quit)"
  if [ -z "$bin" ]; then
    bin="$(find "$srcdir" -maxdepth 4 -type f -name 'twilight' -print -quit)"
  fi
  [ -n "$bin" ] || { echo "twilight binary not found" >&2; return 1; }
  install -Dm755 "$bin" "$pkgdir/usr/bin/twilight"
  local ui
  ui="$(find "$srcdir" -maxdepth 4 -type f -name 'twilight-ui' -perm -u+x -print -quit)"
  if [ -n "$ui" ]; then install -Dm755 "$ui" "$pkgdir/usr/bin/twilight-ui"; fi
  install -Dm644 "/logo.png" "/usr/share/icons/hicolor/512x512/apps/twilightmc.png"
  install -dm755 "/usr/share/applications"
  cat > "/usr/share/applications/twilightmc.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=TwilightMC
GenericName=Minecraft Launcher
Comment=TwilightMC launcher
Exec=twilight-ui
TryExec=twilight-ui
Icon=twilightmc
Categories=Game;PackageManager;
Terminal=false
StartupNotify=true
StartupWMClass=twilight-ui
Keywords=Minecraft;Launcher;Mods;
DESKTOP
  chmod 644 "/usr/share/applications/twilightmc.desktop"
  install -Dm644 "$srcdir/logo.png" "$pkgdir/usr/share/pixmaps/twilightmc.png"
  local readme lic
  readme="$(find "$srcdir" -maxdepth 4 -type f -name 'README.md' -print -quit)"
  lic="$(find "$srcdir" -maxdepth 4 -type f -name 'LICENSE.md' -print -quit)"
  if [ -n "$readme" ]; then install -Dm644 "$readme" "$pkgdir/usr/share/doc/twilightmc-star-bin/README.md"; fi
  if [ -n "$lic" ]; then install -Dm644 "$lic" "$pkgdir/usr/share/licenses/twilightmc-star-bin/LICENSE.md"; fi
}
