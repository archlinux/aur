# Maintainer: Offbeat <offbeatdx at pm dot me>
pkgname=marqueelauncher-bin
pkgver=2026.12.21.2
pkgrel=1
pkgdesc="Arcade-focused game launcher for spice2x, segatools, Steam and desktop games (prebuilt)"
arch=('x86_64')
url="https://github.com/OffbeatDX/MarqueeLauncher"
license=('GPL-3.0-only')
depends=(fontconfig freetype2 glibc hicolor-icon-theme libgcc libglvnd libx11 libxcb
         libxcursor libxi libxkbcommon libxkbcommon-x11 libxrender openssl-3 wayland
         xdg-desktop-portal xdg-utils)
optdepends=(
    'spice2tux: run Spice2x games with PipeWire ASIO and isolated prefixes'
    'wine: fallback runner for Windows games without spice2tux'
    'libpulse: interface sounds on PipeWire and PulseAudio'
    'alsa-lib: ALSA fallback for interface sounds'
    'noto-fonts-cjk: Chinese, Japanese and Korean text'
    'vulkan-icd-loader: Vulkan rendering when OpenGL is unavailable'
    'ydotool: Wayland fallback for Second Screen on-screen keypads'
    'xdotool: X11 fallback for Second Screen on-screen keypads'
)
provides=("marqueelauncher=$pkgver")
conflicts=('marqueelauncher')
options=('!strip' '!debug')
_id=app.marqueelauncher.MarqueeLauncher
_image="MarqueeLauncher-$pkgver-$CARCH.AppImage"
source=("$url/releases/download/v$pkgver/$_image")
noextract=("$_image")
sha256sums=('77f91b7f1b213987c847cdfcd69b8e00cf031e68819779d9eb73dc23b152ee53')

prepare() {
    # Extract without FUSE and leave the download cache untouched.
    install -m755 "$_image" ./launcher.AppImage
    ./launcher.AppImage --appimage-extract >/dev/null
}

check() {
    [[ $(squashfs-root/usr/bin/MarqueeLauncher --version) == "Marquee Launcher $pkgver" ]]
}

package() {
    # Arch supplies the libraries and fonts.
    cd squashfs-root/usr
    install -Dm755 bin/MarqueeLauncher "$pkgdir/usr/bin/MarqueeLauncher"
    ln -s MarqueeLauncher "$pkgdir/usr/bin/marqueelauncher"

    local file
    for file in share/applications/"$_id.desktop" share/metainfo/"$_id.metainfo.xml" \
                share/icons/hicolor/*/apps/"$_id.png" share/doc/marquee-launcher/{README.md,LICENSE.txt,THIRD-PARTY-NOTICES.txt}; do
        install -Dm644 "$file" "$pkgdir/usr/$file"
    done
    for file in "$pkgdir"/usr/share/icons/hicolor/*/apps/"$_id.png"; do
        ln -s "$_id.png" "${file%/*}/marqueelauncher.png"
    done
    install -Dm644 share/doc/marquee-launcher/LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 share/doc/marquee-launcher/THIRD-PARTY-NOTICES.txt \
        "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.txt"
}
