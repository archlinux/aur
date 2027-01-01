# Maintainer: TwilightMC OSS <https://github.com/BlackCatOfficialytb/TwilightMC-OSS>
pkgname=twilightmc-snapshot-bin
pkgver=0.2.0~snapshot.20270101.5215382
pkgrel=1
epoch=1
pkgdesc="TwilightMC launcher (snapshot)"
arch=('x86_64')
url="https://github.com/BlackCatOfficialytb/TwilightMC-OSS"
license=('AGPL-3.0-or-later' 'Apache-2.0')
depends=('glibc' 'libgcc' 'webkit2gtk-4.1' 'gtk3' 'openssl' 'alsa-lib' 'dbus')
provides=('twilightmc' 'twilightmc-bin')
conflicts=('twilightmc' 'twilightmc-bin')
options=('!strip' '!debug')
source=('twilight-snapshot-v0.2.0-01012027-5215382-linux-gcc-x86_64.tar.zst::https://github.com/BlackCatOfficialytb/TwilightMC-OSS/releases/download/snapshot-20270101-5215382/twilight-snapshot-v0.2.0-01012027-5215382-linux-gcc-x86_64.tar.zst'
        'logo.png::https://github.com/BlackCatOfficialytb/TwilightMC-OSS/blob/main/crates/twilight-ui/ui/public/logo.png?raw=true')
sha256sums=('d8a5b1b8db69692c67c1d1f9f8a14315b4fec6e1a32f70b2758844bcb79e9a39'
            '4be2d2796ba5d85713db617bd22a9330ad76b0ee40a66bb06395c4615a3fdc5a')

package() {
  cd "${srcdir}" || return 1
  tar -xf 'twilight-snapshot-v0.2.0-01012027-5215382-linux-gcc-x86_64.tar.zst'
  local bin
  bin="$(find "${srcdir}" -maxdepth 4 -type f -name 'twilight' -perm -u+x -print -quit)"
  if [ -z "$bin" ]; then
    bin="$(find "${srcdir}" -maxdepth 4 -type f -name 'twilight' -print -quit)"
  fi
  [ -n "$bin" ] || { echo "twilight binary not found" >&2; return 1; }
  install -Dm755 "$bin" "${pkgdir}/usr/bin/twilight"
  local ui
  ui="$(find "${srcdir}" -maxdepth 4 -type f -name 'twilight-ui' -perm -u+x -print -quit)"
  if [ -n "$ui" ]; then install -Dm755 "$ui" "${pkgdir}/usr/bin/twilight-ui"; fi

  # application icon from the bundled logo (real source path, into pkgdir)
  install -Dm644 "${srcdir}/logo.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/twilightmc.png"
  install -Dm644 "${srcdir}/logo.png" "${pkgdir}/usr/share/pixmaps/twilightmc.png"

  install -dm755 "${pkgdir}/usr/share/applications"
  cat > "${pkgdir}/usr/share/applications/twilightmc.desktop" <<'DESKTOP'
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
  chmod 644 "${pkgdir}/usr/share/applications/twilightmc.desktop"

  local readme lic
  readme="$(find "${srcdir}" -maxdepth 4 -type f -name 'README.md' -print -quit)"
  lic="$(find "${srcdir}" -maxdepth 4 -type f -name 'LICENSE.md' -print -quit)"
  if [ -n "$readme" ]; then install -Dm644 "$readme" "${pkgdir}/usr/share/doc/${pkgname}/README.md"; fi
  if [ -n "$lic" ]; then install -Dm644 "$lic" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.md"; fi
}
