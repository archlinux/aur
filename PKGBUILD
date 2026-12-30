# Maintainer: Roam <linux-packages at ro dot am>

pkgname=roam
pkgver=246.1.0.beta001
pkgrel=1
pkgdesc="Roam: Your Cloud HQ"
arch=('x86_64' 'aarch64')
url="https://ro.am"
license=('custom')
depends=('gtk3' 'libsecret' 'libxss' 'nss' 'xdg-utils' 'libappindicator-gtk3' 'org.freedesktop.secrets' 'libpulse')
options=(!debug)
source_x86_64=("https://download.ro.am/Roam/8a86d88cfc9da3551063102e9a4e2a83/linux/debian/binary/246.1.0-beta001-roam_246.1.0-beta001_amd64.deb")
source_aarch64=("https://download.ro.am/Roam/8a86d88cfc9da3551063102e9a4e2a83/linux/debian/binary/246.1.0-beta001-roam_246.1.0-beta001_arm64.deb")
sha256sums_x86_64=("e99d0f2eb485cd52b9b4306862fab32daf9fb2e83aa803e1b3b0c51bdf920527")
sha256sums_aarch64=("a5badadb2136d9f26b38b8321cb0ff2847525bd22ec8f0fe19644945d42502d8")

prepare() {
    tar -xJf data.tar.xz
}
package() {
    cp --parents -a usr/{bin,lib/roam,share} "$pkgdir"
}
