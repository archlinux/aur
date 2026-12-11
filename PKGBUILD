# Maintainer: Marcus Baw <marcus@bawmedical.co.uk>

pkgname=gitehr
pkgver=0.6.0
pkgrel=1
pkgdesc="A Git-based Electronic Health Record system - patient-owned, local-first, plain files and git"
arch=('x86_64' 'aarch64')
url="https://gitehr.org"
license=('AGPL-3.0-or-later')
depends=('git' 'glibc')
provides=('gitehr')
conflicts=('gitehr')
source_x86_64=("https://github.com/gitehr/gitehr/releases/download/v$pkgver/gitehr-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("https://github.com/gitehr/gitehr/releases/download/v$pkgver/gitehr-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('7afe4df63d09098aec209f1cc5c3c69d8cc56f421f20315a3c9eab5b03d9c3e3')
sha256sums_aarch64=('1d43c6b8c388fb0b66440c8c0356fd118d616392059e566cc9f4368ec5b731c4')

package() {
    install -Dm755 gitehr "${pkgdir}/usr/bin/gitehr"
}
