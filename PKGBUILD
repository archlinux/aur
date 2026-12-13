# Maintainer: silvertuanzi <126318157+silvertuanzi@users.noreply.github.com>

pkgname="panabit-iwan"

_mainpkgver=3.0.1
_betapkgver=b3

pkgver="${_mainpkgver}.${_betapkgver}"
_pkgver="${_mainpkgver}+${_betapkgver}"
pkgrel=1
pkgdesc='iWAN desktop VPN client. Unprivileged Flutter desktop UI and system-managed VPN backend.'
arch=("x86_64" "aarch64")
license=("unknown")
source_x86_64=("${pkgname}-${pkgver}-x86_64.deb::https://download.gsase.com/app/linux/iwan_${_pkgver}_amd64.deb")
source_aarch64=("${pkgname}-${pkgver}-aarch64.deb::https://download.gsase.com/app/linux/iwan_${_pkgver}_arm64.deb")
sha256sums_x86_64=('6f0bb026e745587f01a761d7c2c3e1307e222f60b98ec0b3ec4849ce938caaf2')
sha256sums_aarch64=('4b5521d8abe51fc1ffca16261bae4a8a1f095ccd632df7c35a6a79d6e32a6463')
options=(!strip !debug)

package() {
    depends=('at-spi2-core' 'libayatana-appindicator' 'cairo' 'libepoxy' 'glibc' 'fontconfig' 'gcc-libs' 'glib2' 'gtk3' 'pango' 'libsecret' 'libx11' 'systemd' 'polkit' 'hicolor-icon-theme')
    backup=('etc/iwan/config.yaml')

	bsdtar -xf data.tar.xz -C "$pkgdir/"
    find "$pkgdir/lib" -mindepth 1 -maxdepth 1 -exec mv -t "$pkgdir/usr/lib" -- {} +
    rm -rf "$pkgdir/lib"
}
