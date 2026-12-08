# Maintainer: silvertuanzi <126318157+silvertuanzi@users.noreply.github.com>

pkgname="panabit-iwan"
pkgver=2.5.1.b6
pkgrel=1
pkgdesc='iWAN desktop VPN client. Unprivileged Flutter desktop UI and system-managed VPN backend.'
arch=("x86_64" "aarch64")
license=("unknown")
source_x86_64=("${pkgname}-${pkgver}-x86_64.deb::https://download.gsase.com/app/linux/iwan_2.5.1+b6_amd64.deb")
source_aarch64=("${pkgname}-${pkgver}-aarch64.deb::https://download.gsase.com/app/linux/iwan_2.5.1+b6_arm64.deb")
sha256sums_x86_64=('cbf684556623f470ad32848ca8566dd813c78604fed11c5f71d53c9ef7deb441')
sha256sums_aarch64=('319e83774e38e0245f0fa36473f11db6f0c5a62310c1b0765574c0eb1de1c89b')
options=(!strip !debug)

package() {
    depends=('at-spi2-core' 'libayatana-appindicator' 'cairo' 'libepoxy' 'glibc' 'fontconfig' 'gcc-libs' 'glib2' 'gtk3' 'pango' 'libsecret' 'libx11' 'systemd' 'polkit' 'hicolor-icon-theme')
    backup=('etc/iwan/config.yaml')

	bsdtar -xf data.tar.xz -C "$pkgdir/"
    find "$pkgdir/lib" -mindepth 1 -maxdepth 1 -exec mv -t "$pkgdir/usr/lib" -- {} +
    rm -rf "$pkgdir/lib"
}
