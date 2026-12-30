# Maintainer: codingncaffeine <codingncaffeine@users.noreply.github.com>
# AUR binary package for VPX Studio: repackages the official GitHub release tarball. packaging/release.sh sets the
# version and the checksum, and pushes this with its .SRCINFO to ssh://aur@aur.archlinux.org/vpx-studio-bin.git
pkgname=vpx-studio-bin
pkgver=0.0.11
pkgrel=1
pkgdesc="Browse, install and play tables for Visual Pinball X"
arch=('x86_64')
url="https://github.com/codingncaffeine/VPX-Studio"
license=('GPL-3.0-or-later')
provides=('vpx-studio')
conflicts=('vpx-studio')
# The publish is self-contained (.NET, Skia and HarfBuzz are in the tarball). Avalonia draws through X11 and EGL/OpenGL;
# icu is for .NET's text handling, and openssl for its secure connections.
depends=('fontconfig' 'freetype2' 'libglvnd' 'libx11' 'libxi' 'libxcursor' 'libxext' 'libxrandr' 'libxrender'
         'libice' 'libsm' 'icu' 'zlib' 'gcc-libs' 'openssl')
optdepends=('libsecret: keep site logins in the desktop keyring'
            'glib2: move removed tables to the trash'
            'ffmpeg: record your games'
            'libpulse: record the sound of your games')
options=('!strip')   # a self-contained .NET bundle: stripping breaks it
source=("$url/releases/download/v$pkgver/VPXStudio-$pkgver-linux-x64.tar.gz")
sha256sums=('e8a6c7375c0812e65ac852cc1eadf386a38e7b30d208d2d19289e52b59f8d9be')

package() {
    local _from="$srcdir/VPXStudio-$pkgver" _lib="$pkgdir/usr/lib/vpx-studio" _id=io.github.codingncaffeine.VPXStudio
    install -dm755 "$_lib" "$pkgdir/usr/bin"

    # Copy the whole publish output, never a list of names: a narrowed copy installs cleanly and fails at launch.
    cp -a "$_from/." "$_lib/"
    rm -rf "$_lib/share"

    local _f _size
    for _f in vpxstudio vpxstudio.dll VpxStudio.Core.dll vpxstudio.runtimeconfig.json vpxstudio.deps.json libcoreclr.so \
              libSkiaSharp.so vpx-plugin/plugin-vpxstudio-live.so vpx-plugin/plugin.cfg LICENSE; do
        if [[ ! -f "$_lib/$_f" ]]; then
            echo "==> ERROR: $_f is missing from the package payload." >&2
            return 1
        fi
    done

    printf '#!/bin/sh\nexec /usr/lib/vpx-studio/vpxstudio "$@"\n' > "$pkgdir/usr/bin/vpxstudio"
    chmod 755 "$pkgdir/usr/bin/vpxstudio"
    for _size in 16 24 32 48 64 128 256; do
        install -Dm644 "$_from/share/vpxstudio-$_size.png" "$pkgdir/usr/share/icons/hicolor/${_size}x${_size}/apps/$_id.png"
    done
    install -Dm644 "$_from/share/$_id.desktop" "$pkgdir/usr/share/applications/$_id.desktop"
    install -Dm644 "$_from/README.txt" "$pkgdir/usr/share/doc/vpx-studio/README.txt"
    install -Dm644 "$_from/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
