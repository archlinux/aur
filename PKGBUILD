# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=xgrep-sast
pkgver=0.147.0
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
sha256sums_x86_64=('f07168846b70a18280725bd0147c4792a152bba6c0791e52cb94ad4b50b813ae')
sha256sums_aarch64=('9ccf0afe7642692c1a65ccd771e70f04ae9b335deb6c743785a90128fa9b7562')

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
