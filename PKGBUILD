# Maintainer: Gao Zimu <gaozimu_0502@163.com>
pkgname=easytier-gui-bin
pkgver=2.7.2
pkgrel=1
pkgdesc="A simple, decentralized mesh VPN with WireGuard support."
arch=("x86_64" "aarch64")
url="https://github.com/EasyTier/EasyTier"
license=('LGPL-3.0-only')
depends=("webkit2gtk-4.1" "gtk3" "polkit")
options=(!strip)
source_x86_64=("https://github.com/EasyTier/EasyTier/releases/download/v${pkgver}/easytier-gui_${pkgver}_amd64.deb")
sha256sums_x86_64=('cf200f33d3ac2f0a03b0f660ba1dbc42aae8ba7a114cc2729099b7ff45db9847')
sha256sums_aarch64=('7a72dad07ac37460fb2d92a67f993675f2f47cd5d9c429494ca12295f8cb3e2f')
source_aarch64=("https://github.com/EasyTier/EasyTier/releases/download/v${pkgver}/easytier-gui_${pkgver}_arm64.deb")

package() {
	bsdtar -xf data.tar.gz -C "$pkgdir/"

	sed -i 's/^Categories=$/Categories=Utility;Network;/' "$pkgdir/usr/share/applications/easytier-gui.desktop"
}
