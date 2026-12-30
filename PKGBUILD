pkgname=retoque-app-bin
pkgver=0.3.7
pkgrel=1
pkgdesc='Desktop app and CLI to install and configure DLSS 5 neural rendering in games via OptiScaler and Proton'
arch=('x86_64')
url='https://github.com/gabrielmaialva33/retoque'
license=('GPL-3.0-only' 'LicenseRef-Retoque-ThirdParty')
depends=(glibc libgcc libstdc++ hicolor-icon-theme dbus libglvnd libx11 libxcb libxcursor libxi
         libxrender libxkbcommon libxkbcommon-x11 wayland)
provides=("retoque-app=$pkgver" "retoque=$pkgver")
conflicts=(retoque-app retoque)
options=('!strip' '!debug')
_release="$url/releases/download/retoque-v$pkgver"
source=("$_release/retoque-app-$pkgver-linux-x64.tar.gz"
        "$_release/Retoque-v$pkgver.zip"
        retoque.desktop
        retoque.svg)
sha256sums=('58ab7e372928a588c791ef0dda72b7feb32038313b32188942822e1510f3969e'
            '2ef8ba8cf4a710caf737c332ecd3673fbe05a7bbd6b822d80fa186b8e7cf5145'
            'a7b5b35cd1117b97324f77e6cef7ef9af5d9e6a53495d247a6eacd00bdea483d'
            '4c28af22817ba20776c7a151ffc34f7033fa9aa7405ebd857f47d4dff74e77a6')

package() {
    local app="retoque-app-$pkgver-linux-x64"
    local lib="$pkgdir/usr/lib/retoque"
    local licenses="$pkgdir/usr/share/licenses/$pkgname"

    # The CLI discovers the game files beside its real executable.
    install -Dm755 -t "$lib" "$app"/{retoque,retoque-app}
    install -Dm644 -t "$lib" OptiScaler.{dll,ini} nvngx.dll_dlssnr.dll RetoqueWindowHost.exe
    cp -r OptiScaler translations "$lib/"
    install -d "$pkgdir/usr/bin"
    ln -s ../lib/retoque/retoque "$pkgdir/usr/bin/retoque"
    ln -s ../lib/retoque/retoque-app "$pkgdir/usr/bin/retoque-app"

    install -Dm644 -t "$licenses" "$app/LICENSE"
    install -Dm644 -t "$licenses/app" "$app"/Licenses/*
    install -Dm644 -t "$licenses/game" Licenses/*
    install -Dm644 -t "$pkgdir/usr/share/applications" retoque.desktop
    install -Dm644 -t "$pkgdir/usr/share/icons/hicolor/scalable/apps" retoque.svg
}
