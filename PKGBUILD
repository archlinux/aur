# Maintainer: Azure Zeng <weedycn at outlook dot com>
# Contributor: Pylogmon <pylogmon@outlook.com>

pkgname=clash-verge-rev-bin
_pkgname=clash-verge-rev
pkgver=2.6.0
pkgrel=2
pkgdesc="Continuation of Clash Verge | A Clash Meta GUI based on Tauri"
arch=('x86_64' 'aarch64' 'armv7h')
url="https://github.com/clash-verge-rev/clash-verge-rev"
license=('GPL-3.0-only')
depends=('webkit2gtk-4.1' 'gtk3' 'libayatana-appindicator')
optdepends=(
    'polkit: for installing/uninstalling service mode via GUI'
    'which: for GUI service uninstallation privilege escalation detection'
)
provides=("$_pkgname")
conflicts=("$_pkgname" "$_pkgname-alpha" "$_pkgname-alpha-bin" "$_pkgname-git" "clash-verge" "clash-verge-bin")
options=(!strip)
install=.install

source_x86_64=("${_pkgname}-${pkgver}-x86_64.deb::${url}/releases/download/v${pkgver}/Clash.Verge_${pkgver}_amd64.deb")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.deb::${url}/releases/download/v${pkgver}/Clash.Verge_${pkgver}_arm64.deb")
source_armv7h=("${_pkgname}-${pkgver}-armv7h.deb::${url}/releases/download/v${pkgver}/Clash.Verge_${pkgver}_armhf.deb")

sha512sums_x86_64=('2845c96f4a4f50d656a372509c743a861251e34c112b53c231cc87617e15ce2376e9bd4908cce4280d5fe1a2df306792f3ae4422fada11961ce7ef634adf880a')
sha512sums_aarch64=('e3ad617a6db99fb7f6c428bb9e5eb4dece484576a1e56f78786506748f5f30612d087069141e6053b5a8fa8b75911414dfd68fcf77e031ecc2c64a54f6a283f9')
sha512sums_armv7h=('689cbcaa9af76e44131fe4ba0d6d020709355797215726a4da5d75eb0ed9cef74a5ff1af6345bbffdacf916a1d83db2740cd04ba2faf86c75198313dad999cdb')

package() {
    bsdtar -xpf data.tar.* -C "${pkgdir}"
}
