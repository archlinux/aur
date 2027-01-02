# Maintainer: Oliver Schantz (frequency403)

pkgname=license-me-gui-bin
pkgver=0.9.0 # x-release-please-version
pkgrel=1
pkgdesc="Finds Git repositories without license or README and adds both (GUI, release build)"
arch=('x86_64')
url="https://frequency403.github.io/LicenseMe/"
license=('MIT')
# The X11 libraries and fontconfig are loaded at run time, so namcap does not find them.
depends=('fontconfig' 'gcc-libs' 'glibc' 'hicolor-icon-theme' 'icu' 'krb5' 'libice' 'libsm' 'libx11' 'libxcursor' 'libxext' 'libxi' 'libxrandr' 'openssl')
provides=("license-me-gui=${pkgver}")
conflicts=('license-me-gui')
# The .NET application is attached to the executable. Stripping would remove it.
options=('!strip' '!debug')

_repo="https://github.com/frequency403/LicenseMe"
_raw="https://raw.githubusercontent.com/frequency403/LicenseMe/v${pkgver}"
source=(
  "license-me-gui-${pkgver}::${_repo}/releases/download/v${pkgver}/LicenseMe-linux-x64"
  "license-me-gui-${pkgver}.desktop::${_raw}/aur/license-me-gui.desktop"
  "license-me-gui-${pkgver}.png::${_raw}/packaging/icons/licenseme.256x256.png"
  "LICENSE-${pkgver}::${_raw}/LICENSE"
)
sha256sums=('a2ac770bb053d036dde9e47cd12ff7a6b2042131089684f551a0272c0fe6e886'
            'e739f5617e7afec177d89b1f49fe0166ba9622770b76a8b3e821f46eaaa147db'
            '6f2cb53829ffba2d138012da5db9f273491510db8547092b561e25a9253af48a'
            'f49db151b6d24b9a62ded8a5df4cb22a8ca8fb5a39c564374e30e037463be65a')

package() {
  install -Dm755 "license-me-gui-${pkgver}" "${pkgdir}/usr/bin/license-me-gui"
  install -Dm644 "license-me-gui-${pkgver}.desktop" "${pkgdir}/usr/share/applications/io.github.frequency403.LicenseMe.desktop"
  install -Dm644 "license-me-gui-${pkgver}.png" "${pkgdir}/usr/share/icons/hicolor/256x256/apps/io.github.frequency403.LicenseMe.png"
  install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
