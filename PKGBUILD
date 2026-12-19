# Maintainer: Gillwilljam <gillbilljam@gmail.com>
pkgname=mk8-online-bin 
_name=MK8-online
pkgver=0.8.1
pkgrel=1
epoch=
pkgdesc="Experimental static recompilation of Mario Kart 8 deluxe for online play. (Binary version)"
arch=("x86_64")
url="https://github.com/Vnnc1/MK8-online" 
license=('GPL-3.0-or-later' 'GPL3' 'MIT' 'LGPL-2.1-or-later')
depends=('vulkan-driver' 'gtk3' 'libsoup3' 'webkit2gtk-4.1')
makedepends=()
checkdepends=()
optdepends=()
provides=("mk8-online")
conflicts=("mk8-online")
replaces=()
backup=()
options=()
source=("$pkgname-$pkgver.tar.gz::${url}/releases/download/v$pkgver/$_name-${pkgver}-linux-$CARCH.tar.gz"
	"io.github.mk8online.launcher.desktop")
noextract=()
sha256sums=('00b673d611c5410799372506e987bc07ae40cde68746ecc0a4ca00c3721ef7f9'
            'SKIP')

package() {
    cd "$srcdir/" 
    install -Dm644 "io.github.mk8online.launcher.desktop" "${pkgdir}/usr/share/applications/io.github.mk8online.launcher.desktop"
    cd "$_name"
    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${_name}/LICENSE"
    install -Dm644 "io.github.mk8online.launcher.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/io.github.mk8online.launcher.png"
    install -Dm755 "usr/bin/Launcher" "$pkgdir/usr/bin/MK8-online"
}
