# Maintainer: novesce <120620395+novesce@users.noreply.github.com>
pkgname=girlie-music-bin
pkgver=0.1+git27.dbad2a7
pkgrel=1
pkgdesc='Independent Apple Music client with live radio, music videos and local playback'
arch=('x86_64')
url='https://github.com/novesce/girlie-music'
license=('GPL-3.0-only' 'MIT' 'OFL-1.1')
depends=('alsa-lib' 'ca-certificates' 'dbus' 'ffmpeg' 'gnupg' 'tar' 'xz' 'fontconfig' 'glib2' 'glibc'
         'gtk3' 'icu' 'krb5' 'libgcc' 'libglvnd' 'libice' 'libsm' 'libstdc++'
         'libx11' 'libxcursor' 'libxext' 'libxfixes' 'libxi' 'libxrandr'
         'libxrender' 'mpv' 'openssl' 'util-linux' 'zlib')
optdepends=('firefox: use a system browser instead of installing the private runtime'
            'xorg-xwayland: run on a Wayland desktop'
            'pipewire: stereo spatial effects'
            'pipewire-pulse: route audio through spatial effects'
            'libpulse: control spatial effects with pactl'
            'libsecret: remember Apple Music API tokens in the desktop keyring'
            'noto-fonts-cjk: Chinese, Japanese and Korean text')
provides=("girlie-music=$pkgver")
conflicts=('girlie-music')
options=('!strip' '!debug' 'docs')
_deb="girlie-music_${pkgver}_amd64.deb"
source=("https://github.com/novesce/avernella-packaging/releases/download/girlie-music-dbad2a7891ffac01e289271d4261b92ac512ddee/$_deb")
sha256sums=('e65a152964a0fc9a58a098acecce705f1f7b53aee4263312365193e0f8b97b95')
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
