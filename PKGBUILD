# Maintainer: Offbeat <offbeatdx at pm dot me>
pkgname=marqueeplayer-bin
pkgver=2026.12.22.1
pkgrel=1
pkgdesc="Music player for local libraries, Plex and Subsonic, with a focus on album art (prebuilt)"
arch=('x86_64')
url="https://github.com/OffbeatDX/MarqueePlayer"
license=('GPL-3.0-or-later')
depends=(alsa-lib fontconfig freetype2 glibc hicolor-icon-theme libgcc libglvnd libpipewire 'libstdc++'
         libx11 libxcb libxcursor libxi libxkbcommon libxkbcommon-x11 libxrender
         wayland xdg-desktop-portal xdg-utils)
optdepends=('noto-fonts-cjk: Chinese, Japanese and Korean text'
            'pipewire-audio: PipeWire playback and device selection'
            'vulkan-icd-loader: Vulkan rendering when OpenGL is unavailable')
provides=("marqueeplayer=$pkgver")
conflicts=('marqueeplayer')
options=('!strip' '!debug')
_id=app.marqueeplayer.MarqueePlayer
_image="MarqueePlayer-$pkgver-$CARCH.AppImage"
source=("$url/releases/download/v$pkgver/$_image")
noextract=("$_image")
sha256sums=('b4e0edddb03d75e1331b065e938043938071fc42d3fb249359e7fc5b9a1536c6')
source+=("${source[0]}.asc")
sha256sums+=('bdf191d3e09e2a492f0705ab9c919f3c5039d7c4fb4532e46cab2910ecbecc3f')
validpgpkeys=('48B1E7E2F80F65B91B57693907B235974CFD7C23')

prepare() {
    # Leave the download cache untouched. Extraction doesn't need FUSE.
    install -m755 "$_image" ./player.AppImage
    ./player.AppImage --appimage-extract >/dev/null
}

check() {
    [[ $(squashfs-root/usr/bin/MarqueePlayer --version) == "Marquee Player $pkgver" ]]
}

package() {
    # Only the player and its desktop files and docs. Arch supplies libraries and fonts.
    cd squashfs-root/usr
    install -Dm755 bin/MarqueePlayer "$pkgdir/usr/bin/MarqueePlayer"
    ln -s MarqueePlayer "$pkgdir/usr/bin/marqueeplayer"
    local file
    for file in share/applications/"$_id.desktop" share/metainfo/"$_id.metainfo.xml" \
                share/icons/hicolor/*/apps/"$_id.png" share/doc/marquee-player/{README.md,LICENSE.txt,THIRD-PARTY-NOTICES.txt}; do
        install -Dm644 "$file" "$pkgdir/usr/$file"
    done
    for file in "$pkgdir"/usr/share/icons/hicolor/*/apps/"$_id.png"; do
        ln -s "$_id.png" "${file%/*}/marqueeplayer.png"
    done
    if [[ $pkgver == 2026.12.19.1 ]]; then
        sed -i "/<project_license>/a\\  <url type=\"homepage\">$url</url>" "$pkgdir/usr/share/metainfo/$_id.metainfo.xml"
    fi
}
