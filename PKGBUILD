# Maintainer: Sebastian Krebs <sebastian@krebs.one>
# Contributor: Jener Rasmussen <aur@jener.me>

pkgname=opentofu-bin
pkgver=1.13.11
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
sha256sums_x86_64=('3bbd03884e96daa05e11c94ae3d785ba4506d945993c636868eb9b847e3298ba')
sha256sums_i686=('e050c3ca30f1e48520e138f8d87e051e33bb55f55bdf8bbdaa043197afb133db')
sha256sums_aarch64=('9ac9aba534832edfa9d667a818841374ec04c3355dd22d746fc3ca66a50f4c6a')
sha256sums_armv7h=('1c5bbc4b5cd038290c3b939e1592c78f0f599134c021a873b919d3f7209cb433')

package() {
  install -o root -g root -m 755 -D tofu $pkgdir/usr/bin/tofu
}
