# Maintainer: codingncaffeine <codingncaffeine@users.noreply.github.com>
# AUR binary package for Open City Builder: repackages the GitHub release tarball.
# Submit by pushing this (plus the generated .SRCINFO) to ssh://aur@aur.archlinux.org/open-city-builder-bin.git
#   makepkg --printsrcinfo > .SRCINFO
pkgname=open-city-builder-bin
pkgver=0.2.1
pkgrel=1
pkgdesc="City building on Linux, on your own installed copy of the game (GOG, Steam or disc edition)"
arch=('x86_64')
url="https://github.com/codingncaffeine/Open-City-Builder"
license=('GPL-3.0-or-later')
provides=('open-city-builder')
conflicts=('open-city-builder')
# The game links SDL3, FFmpeg's movie decoders, libjpeg, libmpg123 and libc++ statically; these are the system libraries
# it and the launcher (self-contained .NET) load.
depends=('glibc' 'gcc-libs' 'libepoxy' 'freetype2' 'libpng' 'zlib' 'libglvnd' 'libx11' 'fontconfig' 'libice' 'libsm')
optdepends=('pipewire-audio: sound through PipeWire (else PulseAudio or ALSA)'
            'wayland: a native Wayland window'
            'xdg-desktop-portal: the folder picker through the desktop')
options=('!strip')   # self-contained .NET single file: stripping breaks it
source=("$url/releases/download/v$pkgver/open-city-builder-$pkgver-linux-x64.tar.gz")
sha256sums=('5c803d318db2846a6ebbad3a1462e0059e12d073ae0c818892cb46fe00604f73')
# Unpacked in package() into a folder of its own: makepkg keeps srcdir between builds, so an upgrade built where the last
# version was built would otherwise find the previous version's files there.
noextract=("open-city-builder-$pkgver-linux-x64.tar.gz")

package() {
    local stage="$srcdir/stage-$pkgver" id=io.github.codingncaffeine.OpenCityBuilder
    rm -rf "$stage"; mkdir -p "$stage"
    bsdtar -xf "$srcdir/open-city-builder-$pkgver-linux-x64.tar.gz" -C "$stage"
    install -d "$pkgdir/opt"
    cp -a "$stage/open-city-builder" "$pkgdir/opt/open-city-builder"
    rm "$pkgdir/opt/open-city-builder/$id.desktop" "$pkgdir/opt/open-city-builder/$id.png" "$pkgdir/opt/open-city-builder/LICENSE"
    install -Dm755 /dev/stdin "$pkgdir/usr/bin/open-city-builder" <<'LAUNCH'
#!/bin/sh
exec /opt/open-city-builder/open-city-builder "$@"
LAUNCH
    install -Dm644 "$stage/open-city-builder/$id.desktop" "$pkgdir/usr/share/applications/$id.desktop"
    install -Dm644 "$stage/open-city-builder/$id.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/$id.png"
    install -Dm644 "$stage/open-city-builder/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
