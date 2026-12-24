# Maintainer: Eternal_night <learnzwk@gmail.com>
pkgname=dsh-next-bin
pkgver=2.0.30_next
pkgrel=1
pkgdesc="DSH Desktop NEXT - desktop client for DeepSeek Harness"
arch=('x86_64')
options=('!strip' '!debug')
url="https://github.com/anywhere-labs/dsh-desktop"
license=('custom')

depends=('gtk3' 'libnotify' 'nss' 'libxss' 'libxtst' 'at-spi2-core' 'xdg-utils' 'util-linux' 'libsecret' 'mesa' 'alsa-lib')

source_x86_64=("${url}/releases/download/v${pkgver//_/-}/DSH-NEXT-${pkgver//_/-}-amd64.deb")
sha256sums_x86_64=('8f84c887ceaa910ff30427b8ffb229d1d94c1d5eb969445cde7b3f9118e7cedb')

package() {
    ar x "${srcdir}/DSH-NEXT-${pkgver//_/-}-amd64.deb"
    bsdtar -xf data.tar.* -C "${pkgdir}"

    mv "${pkgdir}/opt/DSH NEXT" "${pkgdir}/opt/dsh-desktop-next"

    local _desktop="${pkgdir}/usr/share/applications/dsh-desktop-next.desktop"
    if [ -f "${_desktop}" ]; then
        sed -i 's|/opt/DSH NEXT|/opt/dsh-desktop-next|g' "${_desktop}"
    fi
}
