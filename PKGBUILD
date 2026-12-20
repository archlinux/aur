# Maintainer: Sebastian Krebs <sebastian@krebs.one>
# Contributor: Jener Rasmussen <aur@jener.me>

pkgname=opentofu-bin
pkgver=1.13.9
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
sha256sums_x86_64=('bc44eb6b06446ba83bd4072114891987f590f66cca712737a7f1147c50c539ce')
sha256sums_i686=('b8138e80fa024a2ae01a9c5017c29571a71f389aea0c540668645063738c736f')
sha256sums_aarch64=('04f7c93828b859d420269ed30f923ffebf09157b5d7fb95bf8d88a4d208b7fa3')
sha256sums_armv7h=('74639215b3c9d7e8017a03b2ac3fa0a1be373d371842fcba63607fd143308ab1')

package() {
  install -o root -g root -m 755 -D tofu $pkgdir/usr/bin/tofu
}
