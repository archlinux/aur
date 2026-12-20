# Maintainer: Sebastian Krebs <sebastian@krebs.one>
# Contributor: Jener Rasmussen <aur@jener.me>

pkgname=opentofu-bin
pkgver=1.13.10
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
sha256sums_x86_64=('c1f0d6b34d8328f963d3b1ad10896fae30a6c6890596190ffef477dab991090f')
sha256sums_i686=('2e318f2e32f6f2505b0cbefc2e64c0a8753978dda03a16f0d8f346e13b2d457a')
sha256sums_aarch64=('e8febf96590c59f40bda6a3ea152847eebea8ec5efe7a39ba1d53a979e230cb3')
sha256sums_armv7h=('eec4ca5a3a5f56eb3cff9da03060a9511f337a4f58d63b133bf19934447d41e1')

package() {
  install -o root -g root -m 755 -D tofu $pkgdir/usr/bin/tofu
}
