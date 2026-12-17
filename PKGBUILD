# Maintainer: novesce <120620395+novesce@users.noreply.github.com>
pkgname=pear-music-bin
pkgver=0.1+git36.afe9c9e
pkgrel=1
pkgdesc='Independent Apple Music client with live radio, music videos and local playback'
arch=('x86_64')
url='https://github.com/novesce/pear-music'
license=('GPL-3.0-only' 'MIT' 'OFL-1.1' 'BSD-3-Clause')
depends=('alsa-lib' 'ca-certificates' 'dbus' 'ffmpeg' 'gnupg' 'tar' 'xz' 'fontconfig' 'glib2' 'glibc'
         'gtk3' 'icu' 'krb5' 'libgcc' 'libglvnd' 'libice' 'libsm' 'libstdc++'
         'libx11' 'libxcursor' 'libxext' 'libxfixes' 'libxi' 'libxrandr'
         'libxrender' 'mpv' 'openssl' 'util-linux' 'zlib')
optdepends=('firefox: use a system browser instead of installing the private runtime'
            'xorg-xwayland: run on a Wayland desktop'
            'pipewire: Auto Mix, stereo spatial effects and live meters'
            'pipewire-pulse: route audio through Auto Mix and spatial effects'
            'libpulse: control spatial effects with pactl'
            'pipewire-zeroconf: discover compatible AirPlay speakers'
            'webkitgtk-6.0: Cider plugin windows'
            'bubblewrap: isolate Cider plugins'
            'avahi: local AirPlay discovery'
            'qrencode: display a phone remote invitation'
            'libsecret: remember Apple Music and Last.fm connections'
            'noto-fonts-cjk: Chinese, Japanese and Korean text')
provides=("pear-music=$pkgver")
conflicts=('pear-music')
options=('!strip' '!debug' 'docs')
_deb="pear-music_${pkgver}_amd64.deb"
source=("https://github.com/novesce/avernella-packaging/releases/download/pear-music-afe9c9ea143b7475362cd030300287b09fe66bdb/$_deb")
sha256sums=('27d3db95f504c1eaec6d80460beb83d63239d0bc9fd86109020e64d85f7c07b6')
noextract=("$_deb")

package() {
    set -o pipefail
    bsdtar -xOf "$srcdir/$_deb" data.tar.xz |
        bsdtar --no-same-owner --no-acls --no-xattrs --no-fflags -xf - -C "$pkgdir" \
            ./usr/bin/pear-music ./usr/lib/pear-music ./usr/share/doc/pear-music \
            ./usr/share/applications/pear-music.desktop ./usr/share/icons/hicolor
    [[ -x $pkgdir/usr/lib/pear-music/pear-atmos ]] || return 1
    local docs="$pkgdir/usr/share/doc/pear-music"
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" \
        "$docs"/{copyright,google-sans-copyright,kapple-copyright,third-party-notices} \
        "$docs"/{mit-kemar-copyright,decoder-notices,liquid-glass-copyright,sharpcaster-copyright}
}
