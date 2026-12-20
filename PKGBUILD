# Maintainer: Sebastian Krebs <sebastian@krebs.one>
# Contributor: Jener Rasmussen <aur@jener.me>

pkgname=opentofu-bin
pkgver=1.13.12
pkgrel=2
pkgdesc="OpenTofu lets you declaratively manage your cloud infrastructure."
arch=('x86_64' 'i686' 'aarch64' 'armv7h')
url="https://opentofu.org/"
license=('MPL2')
provides=('opentofu')
conflicts=('opentofu' 'opentofu-git')
depends=()
source_x86_64=("https://github.com/opentofu/opentofu/releases/download/v${pkgver//_/-}/tofu_${pkgver//_/-}_linux_amd64.zip")
source_i686=("https://github.com/opentofu/opentofu/releases/download/v${pkgver//_/-}/tofu_${pkgver//_/-}_linux_386.zip")
source_aarch64=("https://github.com/opentofu/opentofu/releases/download/v${pkgver//_/-}/tofu_${pkgver//_/-}_linux_arm64.zip")
source_armv7h=("https://github.com/opentofu/opentofu/releases/download/v${pkgver//_/-}/tofu_${pkgver//_/-}_linux_arm.zip")
sha256sums_x86_64=('8b3aaaedb04ee0744419d9af85b19f86f7c2e9573c1624bb6cadd3d7ed4634db')
sha256sums_i686=('7eecc5d93a93368e51345af170e1a5d8ee59d54c30f8879bf81616c522317d01')
sha256sums_aarch64=('b7e63253f186194c3b6f3a394dc6b80ee3eda728d65014997cc38cec9d40f6cc')
sha256sums_armv7h=('be2b42e03f5fbc25dee1206d5b4f35dfd09340c7c1f4ca933c994b78119e1761')

package() {
  install -o root -g root -m 755 -D tofu $pkgdir/usr/bin/tofu
}
