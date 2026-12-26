# Maintainer: JohnyRi <honza dot rindt at gmail dot com>
# Contributor: Hugo Osvaldo Barrera <hugo at osvaldobarrera dot com dot ar>

pkgname=hybrid-encoder
pkgver=20261221.1
_appimage_ver=2026.12.21.1
pkgrel=1
pkgdesc="A very complete GUI for video encoding"
arch=('x86_64')
url="https://www.selur.de/"
license=('LicenseRef-Hybrid')
options=(!strip)

depends=(
  'bash'
  'coreutils'
  'file'
  'grep'
  'glibc'
  'gcc-libs'
  'fontconfig'
  'freetype2'
  'libglvnd'
  'libx11'
  'libxcb'
  'libxau'
  'libxdmcp'
  'harfbuzz'
  'graphite'
  'expat'
  'bzip2'
  'zlib'
  'gmp'
  'e2fsprogs'
  'libdrm'
  'alsa-lib'
  'libgpg-error'
)

optdepends=(
  'mencoder: additional video encoding support'
  'mplayer: additional video playback support'
)

_appimage="Hybrid-${_appimage_ver}-x86_64_oldGlibc.AppImage"

source=(
  "${_appimage}::https://www.selur.de/files/hybrid_downloads/${_appimage}"
  "Hybrid-LICENSE"
)

sha256sums=(
  '60aee562d6247a068f02a97da13c50f783dc35037c19e4425f546d0d178df1c9'
  '9b56b57bb0cec33e3964c953f6340004476aad346d9a50dc93b8389ab083c015'
)

prepare() {
  cd "$srcdir"

  chmod +x "$_appimage"
  "./$_appimage" --appimage-extract
}

package() {
  local _appdir="$pkgdir/opt/hybrid-encoder"

  # Install extracted AppImage
  install -d "$_appdir"
  cp -a "$srcdir/squashfs-root/." "$_appdir/"

  # AppImage extraction preserves restrictive directory permissions
  find "$_appdir" -type d -exec chmod 755 {} +
  chmod 755 "$_appdir/AppRun"

  # Helper for bundled 32-bit executables
  install -Dm755 /dev/stdin "$_appdir/launch-32bit" <<'EOF'
#!/bin/bash

APPDIR=/opt/hybrid-encoder
LOADER="$APPDIR/usr/lib32/ld-linux.so.2"
LIBS="$APPDIR/usr/lib32/lib/i386-linux-gnu:$APPDIR/usr/lib32:$APPDIR/usr/lib"

exec "$LOADER" --library-path "$LIBS" "$@"
EOF

  # Replace the two 32-bit executables with wrappers
  for _tool in DivX265 neroAacEnc; do
    mv "$_appdir/usr/bin/$_tool" "$_appdir/usr/bin/$_tool.real"

    cat > "$_appdir/usr/bin/$_tool" <<EOF
#!/bin/sh
exec /opt/hybrid-encoder/launch-32bit \\
  /opt/hybrid-encoder/usr/bin/$_tool.real "\$@"
EOF

    chmod 755 "$_appdir/usr/bin/$_tool"
  done

  # System launcher
  install -Dm755 /dev/stdin "$pkgdir/usr/bin/Hybrid" <<'EOF'
#!/bin/bash

unset APPIMAGE
export PATH="/opt/hybrid-encoder/usr/bin:$PATH"

exec /opt/hybrid-encoder/AppRun "$@"
EOF

  # Desktop integration
  install -Dm644 /dev/stdin \
    "$pkgdir/usr/share/applications/hybrid-encoder.desktop" <<'EOF'
[Desktop Entry]
Name=Hybrid
Comment=Video Encoding Tool
Exec=Hybrid %U
Icon=hybrid
Terminal=false
Type=Application
Categories=AudioVideo;Video;
StartupNotify=true
EOF

  install -Dm644 "$_appdir/hybrid.png" \
    "$pkgdir/usr/share/pixmaps/hybrid.png"

  install -D -m644 "$srcdir/Hybrid-LICENSE" "$pkgdir"/usr/share/licenses/$pkgname/LICENSE
}
