# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=xgrep-sast
pkgver=0.142.0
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
sha256sums_x86_64=('8b05439ec75015cf774ea91bd5ff89f3154e103ac7bec9b232ec67862bee5311')
sha256sums_aarch64=('0b3918efdf0b7bc7542be84e7cfadba1a3763a2f77f53c967c9a208465bdff9b')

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
