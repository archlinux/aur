# Maintainer: Timur Bagautdinov <mr.bagautdinov14 at gmail dot com>

pkgname="meitou-launcher-bin"
pkgver=1.26.2
_appimage="MeitouLauncher-linux-x64-$pkgver.AppImage"
pkgrel=3
pkgdesc="Launcher for open-source reimplementation of the Kenshi engine in C# / .NET 10 using a custom Vulkan renderer. Needs your own copy of Kenshi."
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
    "99e0b84fd188cdc13f620dbc2e7f1aef5100d3d1d54b03f3a43271d073c60135"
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
