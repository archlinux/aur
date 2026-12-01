# Maintainer: Roam <linux-packages at ro dot am>

pkgname=roam
pkgver=242.0.0.beta001
pkgrel=1
pkgdesc="Roam: Your Cloud HQ"
arch=('x86_64' 'aarch64')
url="https://ro.am"
license=('custom')
depends=('gtk3' 'libsecret' 'libxss' 'nss' 'xdg-utils' 'libappindicator-gtk3' 'org.freedesktop.secrets' 'libpulse')
options=(!debug)
source_x86_64=("https://download.ro.am/Roam/8a86d88cfc9da3551063102e9a4e2a83/linux/debian/binary/242.0.0-beta001-roam_242.0.0-beta001_amd64.deb")
source_aarch64=("https://download.ro.am/Roam/8a86d88cfc9da3551063102e9a4e2a83/linux/debian/binary/242.0.0-beta001-roam_242.0.0-beta001_arm64.deb")
sha256sums_x86_64=("cd3ffb71f217dcbb32662c6ee9ba9f5ceb4c3d31aa7fb48b3bbac9695ce43f2a")
sha256sums_aarch64=("1d70b5a158b74d6152bac2c4fae3fe8c89355558572f6622f1d6152eaac9c7bd")

prepare() {
    tar -xJf data.tar.xz
}
package() {
    cp --parents -a usr/{bin,lib/roam,share} "$pkgdir"
}
