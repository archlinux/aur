# Maintainer: Roam <linux-packages at ro dot am>

pkgname=roam
pkgver=244.0.0.beta001
pkgrel=1
pkgdesc="Roam: Your Cloud HQ"
arch=('x86_64' 'aarch64')
url="https://ro.am"
license=('custom')
depends=('gtk3' 'libsecret' 'libxss' 'nss' 'xdg-utils' 'libappindicator-gtk3' 'org.freedesktop.secrets' 'libpulse')
options=(!debug)
source_x86_64=("https://download.ro.am/Roam/8a86d88cfc9da3551063102e9a4e2a83/linux/debian/binary/244.0.0-beta001-roam_244.0.0-beta001_amd64.deb")
source_aarch64=("https://download.ro.am/Roam/8a86d88cfc9da3551063102e9a4e2a83/linux/debian/binary/244.0.0-beta001-roam_244.0.0-beta001_arm64.deb")
sha256sums_x86_64=("63492d1d6b798c88f1bef50e437ed87800dc33b16c78d08f0afad7d7ef6d5a87")
sha256sums_aarch64=("f43a48d0ee5e42377d9f208f9a57828dbb4433865d094bc4ff5d45d59ab5be4b")

prepare() {
    tar -xJf data.tar.xz
}
package() {
    cp --parents -a usr/{bin,lib/roam,share} "$pkgdir"
}
