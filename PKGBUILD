# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=xgrep-sast
pkgver=0.144.0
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
sha256sums_x86_64=('e2edabd2195c9d5aba3cae4491258e47935e7fac2cd5b842144dcd9e8cb1e301')
sha256sums_aarch64=('53cbcb69e996387dc4431b0fcc1efc58532d1d431c55335aee084ce5e73b2bc4')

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
