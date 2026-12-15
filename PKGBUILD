# Maintainer: Timur Bagautdinov <mr.bagautdinov14 at gmail dot com>

pkgname="meitou-launcher-bin"
pkgver=1.26.2
_appimage="MeitouLauncher-linux-x64-$pkgver.AppImage"
pkgrel=4
pkgdesc="Launcher for open-source reimplementation of the Kenshi engine in C# / .NET 11 using a custom Vulkan renderer. Needs your own copy of Kenshi."
url="https://github.com/VlcekM/MeitouClient"
license=("GPL-3.0-or-later")
arch=('x86_64')
options=("strip" "!debug")
depends=("glibc" "hicolor-icon-theme")
makepedends=("imagemagick")
provides=("meitou-launcher")
conflicts=('meitou-launcher')
source=(
    "$_appimage::$url/releases/download/launcher-v$pkgver/MeitouLauncher-linux-x64.AppImage"
    "https://raw.githubusercontent.com/VlcekM/MeitouClient/refs/tags/launcher-v$pkgver/assets/branding/meitou-icon-2048.png"
    "MeitouLauncher.desktop"
)
sha256sums=(
    "9cc03d8403d4f1262e9ec3073fae11f65bbc9fe64b8a9927836fe22ad3d25120"
    "1835ba8738375ade3f958e5a793fdcb9dc860febefc14e82fd8b6e6aae8e0691"
    "8b2414ef56db5879c89c37a9ff20d7e9b2a2c4f7ae937d52db34a26f48205b64"
)

prepare() {
    cd "$srcdir"

    chmod +x "$_appimage"
    "./$_appimage" --appimage-extract

    # Prepare icon
    magick "$srcdir/meitou-icon-2048.png" -resize 1024x1024 "$srcdir/meitou-icon-1024.png"
}

package() {
    install -d "$pkgdir/usr/bin/"
    install -d "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/"
    install -d "$pkgdir/usr/share/applications/"

    # Game binary
    install -m 755 "$srcdir/squashfs-root/usr/bin/meitou-launcher" "$pkgdir/usr/bin/meitou-launcher"

    # Icon
    install -m 644 "$srcdir/meitou-icon-1024.png" "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/meitou-launcher.png"

    # Desktop file
    install -m 644 "$srcdir/MeitouLauncher.desktop" "$pkgdir/usr/share/applications/MeitouLauncher.desktop"
}
