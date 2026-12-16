# Maintainer: novesce <120620395+novesce@users.noreply.github.com>
pkgname=girlie-music-bin
pkgver=0.1+git28.6c2a927
pkgrel=1
pkgdesc='Independent Apple Music client with live radio, music videos and local playback'
arch=('x86_64')
url='https://github.com/novesce/girlie-music'
license=('GPL-3.0-only' 'MIT' 'OFL-1.1' 'BSD-3-Clause')
depends=('alsa-lib' 'ca-certificates' 'dbus' 'ffmpeg' 'gnupg' 'tar' 'xz' 'fontconfig' 'glib2' 'glibc'
         'gtk3' 'icu' 'krb5' 'libgcc' 'libglvnd' 'libice' 'libsm' 'libstdc++'
         'libx11' 'libxcursor' 'libxext' 'libxfixes' 'libxi' 'libxrandr'
         'libxrender' 'mpv' 'openssl' 'util-linux' 'zlib')
optdepends=('firefox: use a system browser instead of installing the private runtime'
            'xorg-xwayland: run on a Wayland desktop'
            'pipewire: stereo spatial effects'
            'pipewire-pulse: route audio through spatial effects'
            'libpulse: control spatial effects with pactl'
            'pipewire-zeroconf: discover compatible AirPlay speakers'
            'avahi: local AirPlay discovery'
            'qrencode: display a phone remote invitation'
            'libsecret: remember Apple Music and Last.fm connections'
            'noto-fonts-cjk: Chinese, Japanese and Korean text')
provides=("girlie-music=$pkgver")
conflicts=('girlie-music')
options=('!strip' '!debug' 'docs')
_deb="girlie-music_${pkgver}_amd64.deb"
source=("https://github.com/novesce/avernella-packaging/releases/download/girlie-music-6c2a927577b825a7be76d2ee38ee60b377281dc1/$_deb")
sha256sums=('762a8fb95ec5aac7a859e0358b40de7fc8169f72fe2b82dacb1955479a64f804')
noextract=("$_deb")

package() {
    set -o pipefail
    bsdtar -xOf "$srcdir/$_deb" data.tar.xz |
        bsdtar --no-same-owner --no-acls --no-xattrs --no-fflags -xf - -C "$pkgdir" \
            ./usr/bin/girlie-music ./usr/lib/girlie-music ./usr/share/doc/girlie-music \
            ./usr/share/applications/girlie-music.desktop ./usr/share/icons/hicolor
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" \
        "$pkgdir/usr/share/doc/girlie-music/"{copyright,google-sans-copyright,kapple-copyright,third-party-notices}
}
