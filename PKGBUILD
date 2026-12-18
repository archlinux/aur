# Maintainer: novesce <120620395+novesce@users.noreply.github.com>
pkgname=pear-music-bin
pkgver=0.1+git62.adc86b1
pkgrel=1
pkgdesc='Independent Apple Music client for Wayland with live radio, music videos and local playback'
arch=('x86_64')
url='https://github.com/novesce/pear-music'
license=('GPL-3.0-only' 'MIT' 'OFL-1.1' 'IJG' 'Zlib')
depends=('ca-certificates' 'curl' 'dbus' 'ffmpeg' 'freetype2' 'glibc' 'gnupg' 'jansson' 'libpng'
         'libpulse' 'libxkbcommon' 'mpv' 'openssl-3' 'tar' 'vulkan-icd-loader' 'wayland' 'xz' 'zlib')
optdepends=('vulkan-driver: render the interface on your GPU (Vulkan 1.4 with VK_EXT_descriptor_heap)'
            'firefox: use a system browser instead of installing the private runtime'
            'pipewire: Auto Mix, stereo spatial effects and live meters'
            'pipewire-pulse: route audio through Auto Mix and spatial effects'
            'pipewire-zeroconf: discover compatible AirPlay speakers'
            'avahi: discover Cast devices'
            'webkitgtk-6.0: Cider plugin windows'
            'bubblewrap: isolate Cider plugins'
            'libsecret: remember Apple Music and Last.fm connections'
            'noto-fonts-cjk: Chinese, Japanese and Korean text')
provides=("pear-music=$pkgver")
conflicts=('pear-music')
options=('!strip' '!debug' 'docs')
_deb="pear-music_${pkgver}_amd64.deb"
source=("https://github.com/novesce/avernella-packaging/releases/download/pear-music-adc86b1379efc2b7c3a82c479912eb7e0013fbe7/$_deb")
sha256sums=('b741ba7536bb8d80fb1430e8329dbb1da8069e816669a176ff19f11eb49753a3')
noextract=("$_deb")

package() {
    set -o pipefail
    bsdtar -xOf "$srcdir/$_deb" data.tar.xz |
        bsdtar --no-same-owner --no-acls --no-xattrs --no-fflags -xf - -C "$pkgdir" \
            ./usr/bin/pear-music ./usr/bin/pear-native ./usr/lib/pear-music ./usr/share/doc/pear-music \
            ./usr/share/applications/pear-music.desktop ./usr/share/icons/hicolor || return 1
    local app="$pkgdir/usr/lib/pear-music" docs="$pkgdir/usr/share/doc/pear-music" binary
    for binary in pear-native pear-cider-worker pear-studio-worker pear-atmos; do
        [[ -f $app/$binary && -x $app/$binary ]] || return 1
    done
    [[ -L $pkgdir/usr/bin/pear-music && -x $pkgdir/usr/bin/pear-music && -s $docs/native.md ]] || return 1
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" \
        "$docs"/{copyright,google-sans-copyright,kapple-copyright,liquid-glass-copyright} \
        "$docs"/{mit-kemar-copyright,decoder-notices,libjpeg-copyright}
}
