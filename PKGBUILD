# Maintainer: osha
pkgname=perch-terminal-bin
pkgver=2.5.12
pkgrel=1
pkgdesc='Perch Terminal desktop app (proprietary, prebuilt AppImage)'
arch=('x86_64')
url='https://www.perchai.app'
license=('custom:Perch')
provides=('perch-terminal')
conflicts=('perch-terminal')
depends=(
  'gtk3' 'nss' 'alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'fontconfig'
  'freetype2' 'gdk-pixbuf2' 'glib2' 'gnutls' 'harfbuzz' 'icu' 'libcups'
  'libdrm' 'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext'
  'libxfixes' 'libxkbcommon' 'libxrandr' 'libxrender' 'mesa' 'pango'
  'systemd-libs' 'util-linux-libs' 'libseccomp' 'wayland' 'libsecret'
  'libnotify' 'xdg-utils'
)
options=('!strip' '!debug' 'docs' 'libtool' 'staticlibs' 'emptydirs' '!zipman' '!purge')
source=("https://download.perchai.app/desktop/$pkgver/linux-x64.AppImage")
sha512sums=('e618292fe23909eb73aeac3ea0b9523480e21bb8cd4797227e12d595b18a8378e280042893a66eb2817b7f843b8c34acdf9206cc78426d476307912b3977a2d2')

prepare() {
  local appimage="$srcdir/linux-x64.AppImage"
  chmod +x "$appimage"
  cd "$srcdir"
  "$appimage" --appimage-extract >/dev/null
}

package() {
  install -d "$pkgdir/opt/perch-terminal"
  cp -a "$srcdir/squashfs-root/." "$pkgdir/opt/perch-terminal/"

  # AppImage-extract создаёт каталоги с правами 700 — нормализуем
  find "$pkgdir/opt/perch-terminal" -type d -exec chmod 755 {} +
  find "$pkgdir/opt/perch-terminal" -type f -exec chmod a+rX {} +

  install -d "$pkgdir/usr/bin"
  ln -s /opt/perch-terminal/perch-terminal "$pkgdir/usr/bin/perch-terminal"

  install -Dm644 "$pkgdir/opt/perch-terminal/usr/share/icons/hicolor/0x0/apps/perch-terminal.png" \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/perch-terminal.png"

  install -d "$pkgdir/usr/share/applications"
  cat > "$pkgdir/usr/share/applications/perch-terminal.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=Perch Terminal
Comment=Perch Terminal runs Perch AI agents on your computer, with your files, terminal, MCP servers and CLI agents.
Exec=/opt/perch-terminal/perch-terminal %U
Icon=perch-terminal
Terminal=false
Categories=Development;
StartupWMClass=Perch Terminal
EOF

  chmod 4755 "$pkgdir/opt/perch-terminal/chrome-sandbox"
}
