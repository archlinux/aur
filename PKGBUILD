# Maintainer: Artyom Ivanov <zuodleq at gmail dot com>

pkgname=matterleast-bin
_pkgname=matterleast
pkgver=3.1.1
pkgrel=1
pkgdesc='Native Qt desktop client for Mattermost (official AppImage)'
arch=('x86_64')
url='https://github.com/Ri0n/matterleast'
license=('LGPL-3.0-or-later AND GPL-3.0-or-later AND MIT')
depends=(
    'bash'
    'ca-certificates'
    'coreutils'
    'dbus'
    'e2fsprogs'
    'fontconfig'
    'freetype2'
    'fuse2'
    'glibc'
    'hicolor-icon-theme'
    'libgcc'
    'libglvnd'
    'libgpg-error'
    'libstdc++'
    'libx11'
    'libxcb'
    'wayland'
    'zlib'
)
optdepends=(
    'gnome-keyring: secure session storage and encrypted local cache'
    'kwallet: secure session storage in KDE Plasma'
    'keepassxc: alternative Secret Service provider (requires configuration)'
    'hunspell-en_us: English spelling dictionary'
)
provides=("$_pkgname=$pkgver")
conflicts=('matterleast' 'mattermost-qt')
# Stripping the AppImage would damage its embedded filesystem.
options=('!strip' '!debug')

_appimage="$_pkgname-$pkgver-linux-${CARCH}.AppImage"
_desktop_id='io.github.Ri0n.MatterLeast'
source=(
    "$url/releases/download/v$pkgver/$_appimage"
    "$url/releases/download/v$pkgver/$_pkgname-$pkgver-source.tar.gz"
)
noextract=("$_appimage")
sha256sums=(
    'eed18b1b1aa87dae0f6150a4c6c577636948fd22d8d2f20a7c52347d68c4e0bd'
    '01c45dd37989de5effd3e9d472f04c13b5de2df665cf99afa51f3ff1f4f74378'
)

prepare() {
    cd "$srcdir"
    chmod +x "$_appimage"
    # Extract only to obtain upstream desktop integration files, not to rebuild.
    "./$_appimage" --appimage-extract >/dev/null
}

package() {
    local appdir="$srcdir/squashfs-root/usr/share"
    local license_dir="$pkgdir/usr/share/licenses/$pkgname"

    install -Dm755 "$srcdir/$_appimage" \
        "$pkgdir/opt/$_pkgname/$_pkgname.AppImage"
    install -dm755 "$pkgdir/usr/bin"
    ln -s "/opt/$_pkgname/$_pkgname.AppImage" "$pkgdir/usr/bin/$_pkgname"

    # The upstream desktop file already uses Exec=matterleast %u.
    install -Dm644 "$appdir/applications/$_desktop_id.desktop" \
        "$pkgdir/usr/share/applications/$_desktop_id.desktop"
    install -Dm644 "$appdir/icons/hicolor/scalable/apps/$_desktop_id.svg" \
        "$pkgdir/usr/share/icons/hicolor/scalable/apps/$_desktop_id.svg"
    install -Dm644 "$appdir/metainfo/$_desktop_id.appdata.xml" \
        "$pkgdir/usr/share/metainfo/$_desktop_id.appdata.xml"

    # Use the release source archive solely for upstream license notices.
    cd "$srcdir/$_pkgname-$pkgver"
    install -Dm644 COPYING "$license_dir/COPYING"
    install -Dm644 COPYING.LESSER "$license_dir/COPYING.LESSER"
    install -Dm644 LICENSES/MIT.txt "$license_dir/MatterLeast-MIT.txt"
    install -Dm644 sources/settings-form/LICENSE "$license_dir/settings-form-LICENSE"
    install -Dm644 third_party/QSourceHighlite/LICENSE "$license_dir/QSourceHighlite-LICENSE"
    install -Dm644 img/LICENSE.compass-icons "$license_dir/compass-icons-LICENSE"
}
