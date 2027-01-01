# Maintainer: relaxxx89 <67318528+relaxxx89@users.noreply.github.com>
pkgname=metrolist-anticensor-bin
pkgver=14.2.1
pkgrel=35
pkgdesc='YouTube Music desktop client with local recording replacements and SoundCloud fallback'
arch=('x86_64')
url='https://github.com/relaxxx89/Metrolist-Anticensor'
license=('GPL-3.0-only')
depends=('alsa-lib' 'dbus' 'fontconfig' 'gtk3' 'hicolor-icon-theme' 'libglvnd' 'libsecret' 'libxi' 'libxrender' 'libxss' 'libxtst' 'webkit2gtk-4.1')
provides=('metrolist')
conflicts=('metrolist' 'metrolist-bin' 'metrolist-git' 'metrolist-desktop-bin')
options=('!strip' '!debug')
_image="Metrolist-Anticensor-linux-x64-${pkgver}-${pkgrel}.AppImage"
# Same-version fork releases must not reuse the previous AppImage in SRCDEST.
_source="${pkgname}-${pkgver}-${pkgrel}.AppImage"
source_x86_64=("${_source}::${url}/releases/download/aur/${_image}")
sha256sums_x86_64=('c34ebb6c18e0abdc200a2a1a6bea05084fac520db20a9a5805a6a8bae3067237')
noextract=("${_source}")

prepare() {
    rm -rf squashfs-root
    chmod +x "$_source"
    "./$_source" --appimage-extract >/dev/null
    sed -i -e 's|^Exec=.*|Exec=/usr/bin/metrolist %u|' -e 's|^Icon=.*|Icon=metrolist|' squashfs-root/*.desktop
}

package() {
    cd squashfs-root
    install -d "$pkgdir/opt/metrolist" "$pkgdir/usr/bin"
    cp -a bin lib "$pkgdir/opt/metrolist/"
    chmod -R u+rwX,go+rX,go-w "$pkgdir/opt/metrolist"
    ln -s /opt/metrolist/bin/Metrolist "$pkgdir/usr/bin/metrolist"
    install -Dm644 Metrolist.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/metrolist.png"
    install -Dm644 ./*.desktop "$pkgdir/usr/share/applications/com.metrolist.desktop.desktop"
}

# metrolist-source-commit: f97662b29d1dec9fcd1cfa4b5971f3916d4b8c52
