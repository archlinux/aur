# Maintainer: Aarav Maloo <aaravmaloo06@gmail.com>
pkgname=pm-bin
pkgver=12.0.0
pkgrel=1
pkgdesc="Terminal password manager with TOTP, passkeys, encrypted files and optional sync"
arch=('x86_64' 'aarch64')
url="https://github.com/apms-org/cli"
license=('GPL-3.0-only')
optdepends=('xclip: copy to the clipboard'
            'xdg-utils: open links and files'
            'zenity: file picker'
            'kdialog: file picker on KDE')
conflicts=('pm')
options=('!strip' '!debug')

source_x86_64=("${url}/releases/download/v${pkgver}/apm-v${pkgver}-linux_amd64.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/apm-v${pkgver}-linux_arm64.tar.gz")

sha256sums_x86_64=('1eb909cf91b668609f4cc1aae465162328d984f6727bc801a72ef145a374299a')
sha256sums_aarch64=('4d58fcca23dbcc6906f51c5146d427799cac66564f0bd48564598712ccdeba43')

package() {
    if [ "$CARCH" = "x86_64" ]; then
        install -Dm755 "${srcdir}/apm-v${pkgver}-linux_amd64" "${pkgdir}/usr/bin/pm"
    else
        install -Dm755 "${srcdir}/apm-v${pkgver}-linux_arm64" "${pkgdir}/usr/bin/pm"
    fi
}
