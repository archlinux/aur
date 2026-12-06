# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=xgrep-sast
pkgver=0.140.0
pkgrel=1
pkgdesc='Fast SAST, secrets, and SCA scanner with Semgrep-compatible rules'
arch=('x86_64' 'aarch64')
url='https://mondoo.com/xgrep'
# Upstream has no public source repository and ships no license text; npm
# metadata declares LicenseRef-Mondoo-Proprietary.
license=('LicenseRef-Mondoo-Proprietary')
depends=('glibc')
options=('!debug')

source_x86_64=("${pkgname}-${pkgver}-amd64.tar.gz::https://releases.mondoo.com/xgrep/${pkgver}/xgrep_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-arm64.tar.gz::https://releases.mondoo.com/xgrep/${pkgver}/xgrep_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('b89883ddba669f84233059ee914d97a7c3699716d10c87d528350fbd8466390a')
sha256sums_aarch64=('5cf08b7af7a0150d868e4c76abea1df3918e3c1b8380ce3a1b1a06233ce8d478')

latestver() {
    curl -fsSL https://releases.mondoo.com/xgrep/ |
        grep -oE 'href="[0-9]+(\.[0-9]+)+' |
        cut -d'"' -f2 |
        sort -V | tail -1
}

package() {
    # The unrelated AUR xgrep package owns /usr/bin/xgrep, so keep this
    # scanner's command distinct instead of conflicting with it.
    install -Dm755 xgrep "${pkgdir}/usr/bin/xgrep-sast"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
