# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=xgrep-sast
pkgver=0.137.0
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
sha256sums_x86_64=('21966bb8315b9eb9f4f67bd9a254932b6ecd8cdba02d95d9359a7ff3f91f0385')
sha256sums_aarch64=('a9a57aaefa2d8f4445a6fa85fa11233604e37c8b7dda09a2cfc95afb7a3791f9')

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
