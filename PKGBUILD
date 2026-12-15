# Maintainer: Timur Bagautdinov <mr.bagautdinov14 at gmail dot com>

pkgname="meitou-launcher"
pkgver=1.26.2
pkgrel=1
pkgdesc="Launcher for open-source reimplementation of the Kenshi engine in C# / .NET 11 using a custom Vulkan renderer. Needs your own copy of Kenshi."
url="https://github.com/VlcekM/MeitouClient"
license=("GPL-3.0-or-later")
arch=('x86_64')
options=("strip" "!debug")
depends=("glibc" "hicolor-icon-theme")
makepedends=("imagemagick" "dotnet-sdk-11.0")
provides=("$pkgname")
conflicts=("$pkgname-bin")
source=(
    "$pkgname::git+$url#tag=launcher-v$pkgver"
    "MeitouLauncher.desktop"
)
sha256sums=(
    "6c960af7b369b7f5b3efe5ec05f0e4ca6bb827f8f58ea7d50419978fd811e9e7"
    "8b2414ef56db5879c89c37a9ff20d7e9b2a2c4f7ae937d52db34a26f48205b64"
)

prepare() {
    cd "$srcdir/$pkgname"

    # Prepare icon
    magick "$srcdir/$pkgname/assets/branding/meitou-icon-2048.png" -resize 1024x1024 "$srcdir/meitou-icon-1024.png"
}

build() {
    cd "$srcdir/$pkgname"

    mkdir pub
    dotnet publish "launcher/Meitou.Launcher" --configuration "Release" --runtime "linux-x64" --verbosity minimal --self-contained -p:Version="$pkgver" -o pub
}

package() {
    install -d "$pkgdir/usr/bin/"
    install -d "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/"
    install -d "$pkgdir/usr/share/applications/"

    # Game binary
    install -m 755 "$srcdir/$pkgname/pub/$pkgname" "$pkgdir/usr/bin/$pkgname"

    # Icon
    install -m 644 "$srcdir/meitou-icon-1024.png" "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/$pkgname.png"

    # Desktop file
    install -m 644 "$srcdir/MeitouLauncher.desktop" "$pkgdir/usr/share/applications/MeitouLauncher.desktop"
}
