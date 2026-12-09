# Maintainer: Roam <linux-packages at ro dot am>

pkgname=roam
pkgver=243.0.0.beta001
pkgrel=1
pkgdesc="Roam: Your Cloud HQ"
arch=('x86_64' 'aarch64')
url="https://ro.am"
license=('custom')
depends=('gtk3' 'libsecret' 'libxss' 'nss' 'xdg-utils' 'libappindicator-gtk3' 'org.freedesktop.secrets' 'libpulse')
options=(!debug)
source_x86_64=("https://download.ro.am/Roam/8a86d88cfc9da3551063102e9a4e2a83/linux/debian/binary/243.0.0-beta001-roam_243.0.0-beta001_amd64.deb")
source_aarch64=("https://download.ro.am/Roam/8a86d88cfc9da3551063102e9a4e2a83/linux/debian/binary/243.0.0-beta001-roam_243.0.0-beta001_arm64.deb")
sha256sums_x86_64=("0d002ed0a9ea1ff16b7b58f9e4c050880df755b5aa4263fee13159fc51dba4dd")
sha256sums_aarch64=("3ce08aacbe823215d0f9fa07c87269fe224cb52b94b9f9e5125c51208219f36b")

prepare() {
    tar -xJf data.tar.xz
}
package() {
    cp --parents -a usr/{bin,lib/roam,share} "$pkgdir"
}
