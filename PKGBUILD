# Maintainer: Roam <linux-packages at ro dot am>

pkgname=roam
pkgver=245.0.0.beta001
pkgrel=1
pkgdesc="Roam: Your Cloud HQ"
arch=('x86_64' 'aarch64')
url="https://ro.am"
license=('custom')
depends=('gtk3' 'libsecret' 'libxss' 'nss' 'xdg-utils' 'libappindicator-gtk3' 'org.freedesktop.secrets' 'libpulse')
options=(!debug)
source_x86_64=("https://download.ro.am/Roam/8a86d88cfc9da3551063102e9a4e2a83/linux/debian/binary/245.0.0-beta001-roam_245.0.0-beta001_amd64.deb")
source_aarch64=("https://download.ro.am/Roam/8a86d88cfc9da3551063102e9a4e2a83/linux/debian/binary/245.0.0-beta001-roam_245.0.0-beta001_arm64.deb")
sha256sums_x86_64=("d38cc600652193f7ae57a7ddffda83815213b9e1cd00129024932881ac22175b")
sha256sums_aarch64=("1fe7e48de9e9935c66991c6fb708c4cdc8da00138867c5b95b250cbc7f180f84")

prepare() {
    tar -xJf data.tar.xz
}
package() {
    cp --parents -a usr/{bin,lib/roam,share} "$pkgdir"
}
