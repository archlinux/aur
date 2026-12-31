# Maintainer: JasonLandbridge
# Packaging repository: https://github.com/JasonLandbridge/Arch-Linux-AUR-Packages-Updater/tree/main/hadolint-bin

pkgname=hadolint-bin
pkgver=2.20.0 # renovate: datasource=github-releases depName=hadolint/hadolint versioning=semver-coerced
pkgrel=1
pkgdesc="Dockerfile linter, validate inline bash, written in Haskell"
arch=('x86_64' 'aarch64')
url="https://github.com/hadolint/hadolint"
license=('GPL-3.0-or-later')
provides=('hadolint')
conflicts=('hadolint')
options=('!strip')

source=("LICENSE::https://raw.githubusercontent.com/hadolint/hadolint/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}::${url}/releases/download/v${pkgver}/hadolint-linux-x86_64")
source_aarch64=("${pkgname}-${pkgver}::${url}/releases/download/v${pkgver}/hadolint-linux-arm64")
sha256sums=('589ed823e9a84c56feb95ac58e7cf384626b9cbf4fda2a907bc36e103de1bad2')
sha256sums_x86_64=('dd80566ef40c34262073b2a01cef83e1d7c7aabafcc389723cc8e2d8a1688c3a')
sha256sums_aarch64=('dd80566ef40c34262073b2a01cef83e1d7c7aabafcc389723cc8e2d8a1688c3a')

package() {
  install -Dm755 "${srcdir}/${pkgname}-${pkgver}" "${pkgdir}/usr/bin/hadolint"
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
