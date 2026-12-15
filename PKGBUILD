# Maintainer: xtccc <small_parking@outlook.com>
pkgname=miclip-bin
pkgver=0.1.4
pkgrel=1
pkgdesc='Xiaomi HyperConnect clipboard, history, and KDE Dolphin share menu integration'
arch=('x86_64')
url='https://github.com/xtccc/miclip'
license=('MIT')
depends=('gcc-libs' 'glibc' 'gtk4' 'hicolor-icon-theme' 'kcoreaddons' 'libglvnd' 'purpose' 'qt6-base')
optdepends=('libsecret: store secrets in the system keyring' 'dolphin: KDE Dolphin Share menu integration' 'wl-clipboard: Wayland file clipboard support')
provides=('miclip')
conflicts=('miclip')
options=('!strip' '!debug')
source=("https://github.com/xtccc/miclip/releases/download/v${pkgver}/miclip-${pkgver}-linux-amd64.tar.gz")
sha256sums=('97af4ae4d97a4a23ba664db9ecbb32f45efa45516e68e1bf7424eb5435a04f8b')

package() {
	cd "$srcdir"
	install -d "$pkgdir/opt/miclip"
	install -m755 miclip "$pkgdir/opt/miclip/miclip"
	install -m644 icon.png "$pkgdir/opt/miclip/icon.png"
	install -m644 .mygo-files "$pkgdir/opt/miclip/.mygo-files"
	install -d "$pkgdir/usr/bin"
	ln -s ../../opt/miclip/miclip "$pkgdir/usr/bin/miclip"
	install -Dm644 miclip.desktop "$pkgdir/usr/share/applications/miclip.desktop"
	install -Dm644 miclip-256x256.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/miclip.png"
	install -Dm644 miclip-512x512.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/miclip.png"
	install -Dm755 miclip_purpose.so "$pkgdir/usr/lib/qt6/plugins/kf6/purpose/miclip_purpose.so"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
