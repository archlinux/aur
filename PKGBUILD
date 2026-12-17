# Maintainer: Koutheir Attouchi <koutheir at gmail dot com>
# Maintainer: zer0def <zer0def@github>
pkgname=cloud-hypervisor-bin
pkgver=55.0
pkgrel=1
pkgdesc="A Virtual Machine Monitor for modern Cloud workloads"
url="https://github.com/cloud-hypervisor/cloud-hypervisor"
arch=('x86_64' 'aarch64')
license=('Apache-2.0' 'BSD-3-Clause' 'CC-BY-4.0')
depends=('glibc' 'libgcc')
optdepends=(
    'virtiofsd: Rust implementation of virtiofsd'
)
provides=('cloud-hypervisor')
conflicts=('cloud-hypervisor')
options=(!debug !strip)

source=(
    "https://github.com/cloud-hypervisor/cloud-hypervisor/raw/refs/tags/v${pkgver}/LICENSES/Apache-2.0.txt"
    "https://github.com/cloud-hypervisor/cloud-hypervisor/raw/refs/tags/v${pkgver}/LICENSES/BSD-3-Clause.txt"
    "https://github.com/cloud-hypervisor/cloud-hypervisor/raw/refs/tags/v${pkgver}/LICENSES/CC-BY-4.0.txt")
sha256sums=('cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30'
            'a6d3ebd1c2f37d4fd83d0676621f695fc0cc2d8c6e646cdbb831b46e0650c208'
            '5de1515bbd239de392a34f9147d0b5293c6c3521be5ec2b485d6902714e01e6d')

if [[ "$CARCH" == 'x86_64' ]]; then
    source+=(
        "https://github.com/cloud-hypervisor/cloud-hypervisor/releases/download/v${pkgver}/ch-remote"
        "https://github.com/cloud-hypervisor/cloud-hypervisor/releases/download/v${pkgver}/ch-remote-static"
        "https://github.com/cloud-hypervisor/cloud-hypervisor/releases/download/v${pkgver}/cloud-hypervisor-static"
    )
    sha256sums+=('da4c4093d276b8da85422d73c004233fcc82442ca06d5cd094c9683179e9fd16'
            '2a77651c6a628a5a0edf9ec07b79a2996104577662489ec670ae65511f17ba69'
            'ce7133bf535ed5a4e2a63ea1f26025445a5b1241f73ddfb81ff2fbcb2e803a59')

elif [[ "$CARCH" == 'aarch64' ]]; then
    source+=(
        "ch-remote-static::https://github.com/cloud-hypervisor/cloud-hypervisor/releases/download/v${pkgver}/ch-remote-static-${CARCH}"
        "cloud-hypervisor-static::https://github.com/cloud-hypervisor/cloud-hypervisor/releases/download/v${pkgver}/cloud-hypervisor-static-${CARCH}"
    )
    sha256sums+=('b637ca7ecba7e1cbe020926a1137504ad59ff7936f005fe593a9d0353e8583fb'
                 '446de7552dacc83bc86d1137e7ffa7c2d204cdda4850eac4f2d2666d63c0f697')
fi

package() {
    mkdir -p "${pkgdir}/usr"/{bin,share/licenses/${pkgname}}

    install -D --preserve-timestamps --mode=644 \
        "--target-directory=${pkgdir}/usr/share/licenses/${pkgname}" \
        "${srcdir}/"{Apache-2.0.txt,BSD-3-Clause.txt,CC-BY-4.0.txt}

    install -D --preserve-timestamps --mode=755 "--target-directory=${pkgdir}/usr/bin" \
        "${srcdir}/ch-remote-static" "${srcdir}/cloud-hypervisor-static"

    if [[ "$CARCH" == 'x86_64' ]]; then
        install -D --preserve-timestamps --mode=755 "--target-directory=${pkgdir}/usr/bin" \
            "${srcdir}/ch-remote"
    fi
}
