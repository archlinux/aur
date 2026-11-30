# Maintainer: Felitendo
# This PKGBUILD is updated automatically:
# https://github.com/Felitendo/PKGBUILDS

pkgname=lichii-bin
pkgver=410
pkgrel=2
pkgdesc="Experimental Nintendo Switch and Switch 2 emulator, fork of Eden (upstream AppImage)"
arch=('x86_64' 'aarch64')
url="https://github.com/zortos293/Lichii"
license=('GPL-3.0-or-later')
# the AppImage bundles Qt6, FFmpeg, SDL3, the Vulkan loader and the rest of
# the stack; these are what is left over
depends=('alsa-lib' 'e2fsprogs' 'fontconfig' 'freetype2' 'fribidi' 'glibc' 'gmp'
         'harfbuzz' 'hicolor-icon-theme' 'libdrm' 'libgcc' 'libglvnd' 'libgpg-error'
         'libstdc++' 'libusb' 'libx11' 'libxcb' 'wayland' 'zlib')
optdepends=('vulkan-driver: Vulkan renderer'
            'libpulse: PulseAudio and PipeWire audio output'
            'gamemode: Feral GameMode support')
provides=('lichii')
conflicts=('lichii')
options=('!strip' '!debug')
# the PGO build, which upstream recommends. Some releases lack it for one or
# both arches: then that arch's flavor is empty and the standard build is
# used. Synced by pkg.sh. The flavor is part of the local file name, so a
# switch never reuses a cached download of the other build.
_flavor_x86_64="-pgo"
_flavor_aarch64=""
_appimage_x86_64="${pkgname}-${pkgver}-x86_64${_flavor_x86_64}.AppImage"
_appimage_aarch64="${pkgname}-${pkgver}-aarch64${_flavor_aarch64}.AppImage"
source_x86_64=("${_appimage_x86_64}::${url}/releases/download/build-${pkgver}/lichii-linux-x86_64${_flavor_x86_64}.AppImage")
source_aarch64=("${_appimage_aarch64}::${url}/releases/download/build-${pkgver}/lichii-linux-aarch64${_flavor_aarch64}.AppImage")
noextract=("$_appimage_x86_64" "$_appimage_aarch64")
sha256sums_x86_64=('1d0014c858759dc70abb55cbd1409fd17d09c0914303e6138ef1eaeb99498185')
sha256sums_aarch64=('2a128d5509a729590ffc6ca0d738a6843a7bb7f675307cf0ba9047be7030350f')

prepare() {
  local _appimage="_appimage_$CARCH"
  chmod +x "$srcdir/${!_appimage}"
  "$srcdir/${!_appimage}" --appimage-extract > /dev/null
}

package() {
  local _root="$srcdir/squashfs-root"

  # upstream's AppImage payload, installed unchanged
  install -d "$pkgdir/opt/$pkgname"
  cp -a "$_root/usr/." "$pkgdir/opt/$pkgname/"
  chmod -R u=rwX,go=rX "$pkgdir/opt/$pkgname"

  # the binaries have a RUNPATH into the bundle and read the qt.conf next to
  # them, so they have to be exec'd where they are. eden-cli becomes
  # lichii-cli: the eden packages own /usr/bin/eden-cli.
  install -d "$pkgdir/usr/bin"
  cat > "$pkgdir/usr/bin/lichii" << EOF
#!/bin/sh
exec /opt/$pkgname/bin/lichii "\$@"
EOF
  cat > "$pkgdir/usr/bin/lichii-cli" << EOF
#!/bin/sh
exec /opt/$pkgname/bin/eden-cli "\$@"
EOF
  chmod 755 "$pkgdir/usr/bin/lichii" "$pkgdir/usr/bin/lichii-cli"

  install -Dm644 "$_root/io.github.zortos293.lichii.desktop" \
    "$pkgdir/usr/share/applications/io.github.zortos293.lichii.desktop"
  sed -i '/^X-AppImage-/d' "$pkgdir/usr/share/applications/io.github.zortos293.lichii.desktop"
  install -Dm644 "$_root/usr/share/icons/hicolor/256x256/apps/io.github.zortos293.lichii.png" \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/io.github.zortos293.lichii.png"
}
