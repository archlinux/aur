# Maintainer: Rotko Networks <noc@rotko.net>
pkgname=warlok-bin
pkgver=0.9.9
pkgrel=1
pkgdesc="Free 240Hz+ native multiplayer arena brawler: knock warlocks into the lava (pure-Rust wgpu Vulkan/OpenGL)"
arch=('x86_64')
url="https://warlok.xyz"
license=('LicenseRef-proprietary')
provides=('warlok')
conflicts=('warlok')
depends=('alsa-lib' 'vulkan-icd-loader' 'hicolor-icon-theme')
optdepends=(
    'vulkan-radeon: AMD Vulkan driver'
    'vulkan-intel: Intel Vulkan driver'
    'nvidia-utils: NVIDIA Vulkan driver'
    'mesa: OpenGL fallback'
)
options=('!debug')
source=("warlok-linux-x64-$pkgver.tar.gz::https://github.com/rotkonetworks/warlok-releases/releases/download/desktop-v$pkgver/warlok-linux-x64.tar.gz")
sha256sums=('107c6f51b42818b83df5cd9c94d59e0780b681bea20170adb04e15fcdeca0556')

package() {
    install -Dm755 "$srcdir/warlok/warlok" "$pkgdir/usr/bin/warlok"
    install -Dm644 "$srcdir/warlok/warlok.png" "$pkgdir/usr/share/icons/hicolor/128x128/apps/warlok.png"
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/warlok.desktop" <<DESKTOP
[Desktop Entry]
Type=Application
Name=WARLOK
GenericName=Arena brawler
Comment=Knock warlocks into the lava. Last one standing wins.
Exec=warlok
Icon=warlok
Terminal=false
Categories=Game;ActionGame;
Keywords=warlock;arena;brawler;moba;dota;rave;
StartupWMClass=warlok
DESKTOP
}
