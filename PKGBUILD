# Maintainer: Timur Bagautdinov <mr.bagautdinov14 at gmail dot com>

pkgname="meitou-launcher"
pkgver=1.28.0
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
    "2c368bb2412cebe3c3b4453ce3065ee25875a49fa10e855781f2ef6fb94b10a1"
    "8b2414ef56db5879c89c37a9ff20d7e9b2a2c4f7ae937d52db34a26f48205b64"
)

prepare() {
    cd "$srcdir/$pkgname"

    # Prepare icons
    for iconSize in "1024x1024" "512x512" "256x256"; do
        magick "$srcdir/$pkgname/assets/branding/meitou-icon-2048.png" -resize $iconSize "$srcdir/meitou-icon-$iconSize.png"
    done
}

build() {
    cd "$srcdir/$pkgname"

    mkdir pub
    dotnet publish "launcher/Meitou.Launcher" --configuration "Release" --runtime "linux-x64" --verbosity minimal --self-contained -p:Version="$pkgver" -o pub
}

package() {
    # Game binary
    install -d "$pkgdir/usr/bin/"
    install -m 755 "$srcdir/$pkgname/pub/$pkgname" "$pkgdir/usr/bin/$pkgname"

    # Icons
    for iconSize in "1024x1024" "512x512" "256x256"; do
        install -d "$pkgdir/usr/share/icons/hicolor/$iconSize/apps/"
        install -m 644 "$srcdir/meitou-icon-$iconSize.png" "$pkgdir/usr/share/icons/hicolor/$iconSize/apps/$pkgname.png"
    done

    # Desktop file
    install -d "$pkgdir/usr/share/applications/"
    install -m 644 "$srcdir/MeitouLauncher.desktop" "$pkgdir/usr/share/applications/MeitouLauncher.desktop"
}
