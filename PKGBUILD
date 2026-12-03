# Maintainer: osha
pkgname=deepai-code-bin
pkgver=0.3.56
pkgrel=1
pkgdesc='DeepAI Code desktop app (proprietary, prebuilt AppImage)'
arch=('x86_64')
url='https://deepai.org'
license=('custom:DeepAI')
provides=('deepai-code')
conflicts=('deepai-code')
depends=(
  'gtk3' 'nss' 'alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'fontconfig'
  'freetype2' 'gdk-pixbuf2' 'glib2' 'gnutls' 'harfbuzz' 'icu' 'libcups'
  'libdrm' 'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext'
  'libxfixes' 'libxkbcommon' 'libxrandr' 'libxrender' 'mesa' 'pango'
  'systemd-libs' 'util-linux-libs' 'libseccomp' 'wayland' 'libsecret'
  'libnotify' 'xdg-utils'
)
options=('!strip' '!debug' 'docs' 'libtool' 'staticlibs' 'emptydirs' '!zipman' '!purge')
source=("https://downloads.deepai.org/deepai-code/releases/DeepAI-Code-$pkgver-x86_64.AppImage")
sha512sums=('5ecb4b8a9f6fb93dee9946e88ff75ecf351d3f8a71213caa72d13277432a8b8cdbe87bb5d03804949ede80403dcb0ac0c5161d7132566a0fe8cc1a7dde6c1470')

prepare() {
  local appimage="$srcdir/DeepAI-Code-$pkgver-x86_64.AppImage"
  chmod +x "$appimage"
  cd "$srcdir"
  "$appimage" --appimage-extract >/dev/null
}

package() {
  install -d "$pkgdir/opt/deepai-code"
  cp -a "$srcdir/squashfs-root/." "$pkgdir/opt/deepai-code/"

  install -d "$pkgdir/usr/bin"
  ln -s /opt/deepai-code/deepai-code "$pkgdir/usr/bin/deepai-code"

  install -Dm644 "$pkgdir/opt/deepai-code/deepai-code.png" \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/deepai-code.png"

  install -d "$pkgdir/usr/share/applications"
  cat > "$pkgdir/usr/share/applications/deepai-code.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=DeepAI Code
Comment=Desktop app for coding agents: work with DeepAI or your own provider connections, review code changes, and run commands in your projects.
Exec=/opt/deepai-code/deepai-code %U
Icon=deepai-code
Terminal=false
Categories=Development;
MimeType=x-scheme-handler/deepai-code;
StartupWMClass=deepai-code
EOF

  chmod 4755 "$pkgdir/opt/deepai-code/chrome-sandbox"
}
