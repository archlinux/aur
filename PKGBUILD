# Maintainer: novesce <120620395+novesce@users.noreply.github.com>
pkgname=pear-music-bin
pkgver=0.1+git43.e14c65e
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
            'pipewire-zeroconf: discover compatible AirPlay speakers'
            'webkitgtk-6.0: Cider plugin windows'
            'bubblewrap: isolate Cider plugins'
            'avahi: local AirPlay discovery'
            'qrencode: display a phone remote invitation'
            'libsecret: remember Apple Music and Last.fm connections'
            'noto-fonts-cjk: Chinese, Japanese and Korean text')
_native=true
if [[ $_native == true ]]; then
    pkgdesc='Apple Music client with Avalonia and native Wayland/Vulkan interfaces'
    license+=('IJG' 'Zlib')
    depends+=('curl' 'freetype2' 'jansson' 'libpng' 'libpulse' 'libxkbcommon'
              'openssl-3' 'vulkan-icd-loader' 'wayland')
    optdepends+=('vulkan-driver: GPU support for the native Wayland player')
else
    optdepends+=('libpulse: control spatial effects with pactl')
fi
provides=("pear-music=$pkgver")
conflicts=('pear-music')
options=('!strip' '!debug' 'docs')
_deb="pear-music_${pkgver}_amd64.deb"
source=("https://github.com/novesce/avernella-packaging/releases/download/pear-music-e14c65e2a81042a92b113d796d65ad2cbc2fdda9/$_deb")
sha256sums=('4047ac8f7f8b9a95cbe1a3e943435cdd15a81b287e50e5264d7d9cfd8817440b')
noextract=("$_deb")

package() {
    set -o pipefail
    local entries=(./usr/bin/pear-music ./usr/lib/pear-music ./usr/share/doc/pear-music
                   ./usr/share/applications/pear-music.desktop ./usr/share/icons/hicolor)
    if [[ $_native == true ]]; then
        entries+=(./usr/bin/pear-native ./usr/share/applications/pear-music-native.desktop)
    fi
    bsdtar -xOf "$srcdir/$_deb" data.tar.xz |
        bsdtar --no-same-owner --no-acls --no-xattrs --no-fflags -xf - -C "$pkgdir" \
            "${entries[@]}" || return 1
    [[ -x $pkgdir/usr/lib/pear-music/pear-atmos ]] || return 1
    local docs="$pkgdir/usr/share/doc/pear-music"
    if [[ $_native == true ]]; then
        [[ -x $pkgdir/usr/bin/pear-native && -s $docs/native.md ]] || return 1
        local binary
        for binary in pear-native pear-cider-worker pear-studio-worker; do
            [[ -x $pkgdir/usr/lib/pear-music/$binary ]] || return 1
        done
        install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" "$docs/libjpeg-copyright" || return 1
    fi
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" \
        "$docs"/{copyright,google-sans-copyright,kapple-copyright,third-party-notices} \
        "$docs"/{mit-kemar-copyright,decoder-notices,liquid-glass-copyright,sharpcaster-copyright}
}
