# Maintainer: Ash <xash at riseup d0t net>
pkgname=xboxctl-bin
pkgver=0.9.0
pkgrel=1
pkgdesc='Inspect and update Xbox controller firmware from Linux'
arch=('x86_64' 'aarch64')
url='https://github.com/bb441db/xboxctl'
license=('0BSD')
provides=('xboxctl')
conflicts=('xboxctl')
source=("LICENSE::https://raw.githubusercontent.com/bb441db/xboxctl/${pkgver}/LICENSE"
        '70-xboxctl.rules')
source_x86_64=("xboxctl-linux-x86_64::${url}/releases/download/${pkgver}/xboxctl-linux-x86_64")
source_aarch64=("xboxctl-linux-aarch64::${url}/releases/download/${pkgver}/xboxctl-linux-aarch64")
noextract=('xboxctl-linux-x86_64' 'xboxctl-linux-aarch64')
sha256sums=('baa67eb77534c4ce0b27788877a9cb47ddb71fc398d51120697b9055110e0da8'
            '812623d9be1b0c26d2166eca634c9edb9ab108c31be875edeecd063b7edd4d7a')
sha256sums_x86_64=('c528f0f20d14fee08407e36fdd24bc1c5987858a6cd8bb26dade1bbfdb02e38b')
sha256sums_aarch64=('b82334ceab9bbc22c881bc8bfeb77ed35da1068ff960c49e6e2452403dda0f62')

package() {
    install -Dm755 "${srcdir}/xboxctl-linux-${CARCH}" "${pkgdir}/usr/bin/xboxctl"
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/xboxctl/LICENSE"
    install -Dm644 "${srcdir}/70-xboxctl.rules" "${pkgdir}/usr/lib/udev/rules.d/70-xboxctl.rules"
}
