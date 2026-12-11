# Maintainer: novica <nnovica@gmail.com>

pkgname=rpx-bin
pkgver=2.2.0 # renovate: datasource=github-releases depName=scalerail-solutions/rpx
pkgrel=1
pkgdesc="A performant package manager for R"
arch=('x86_64' 'aarch64')
url="https://github.com/scalerail-solutions/rpx"
license=('MIT')
depends=('glibc' 'gcc-libs' 'zlib')
conflicts=('rpx')
options=('!debug')
provides_x86_64=("rpx=${pkgver}")
provides_aarch64=("rpx=${pkgver}")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::https://github.com/scalerail-solutions/rpx/releases/download/v${pkgver}/rpx-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::https://github.com/scalerail-solutions/rpx/releases/download/v${pkgver}/rpx-aarch64-unknown-linux-gnu.tar.xz")

package() {
    cd "$srcdir"/rpx-*-unknown-linux-gnu

    install -Dm755 rpx "$pkgdir/usr/bin/rpx"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

sha256sums_x86_64=('7c5735d6e736dd6b6af9a4d888457e57f3017e672f4c4b9365c2131fe365b4ab')
sha256sums_aarch64=('6cc50f5b4f1740a5ecaa1ba5379337ad354da6c549ac9cd1ba52abbeff74711b')
