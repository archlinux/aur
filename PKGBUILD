# Maintainer: Timur Bagautdinov <mr.bagautdinov14 at gmail dot com>

pkgname="meitou-launcher-bin"
pkgver=1.23.0
_appimage="MeitouLauncher-linux-x64-$pkgver.AppImage"
pkgrel=1
pkgdesc="Launcher for open-source reimplementation of the Kenshi engine in C# / .NET 10 using a custom Vulkan renderer. Needs your own copy of Kenshi."
url="https://github.com/VlcekM/MeitouClient"
license=("GPL-3.0-or-later")
arch=('x86_64')
options=("strip" "!debug")
depends=("glibc" "hicolor-icon-theme")
source=(
    "$_appimage::$url/releases/download/launcher-v$pkgver/MeitouLauncher-linux-x64.AppImage"
    "MeitouLauncher.desktop"
)
sha256sums=(
    "43f7b6e91a3a9e88e730f00e440c016ca5aa11f4331c0691cce93db9a767f723"
    "99e0b84fd188cdc13f620dbc2e7f1aef5100d3d1d54b03f3a43271d073c60135"
)

prepare() {
    cd "$srcdir"

    chmod +x "$_appimage"
    "./$_appimage" --appimage-extract
}

package() {
    install -d "$pkgdir/usr/bin/"
    install -d "$pkgdir/usr/share/icons/hicolor/scalable/apps/"
    install -d "$pkgdir/usr/share/applications/"

    # Game binary
    install -m 755 "$srcdir/squashfs-root/usr/bin/meitou-launcher" "$pkgdir/usr/bin/meitou-launcher"

    # Icon
    install -m 644 "$srcdir/squashfs-root/usr/share/icons/hicolor/scalable/apps/MeitouLauncher.png" "$pkgdir/usr/share/icons/hicolor/scalable/apps/meitou-launcher.png"

    # Desktop file
    install -m 644 "$srcdir/MeitouLauncher.desktop" "$pkgdir/usr/share/applications/MeitouLauncher.desktop"
}
