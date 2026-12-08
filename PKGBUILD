# Maintainer: JasonLandbridge
# Packaging repository: https://github.com/JasonLandbridge/Arch-Linux-AUR-Packages-Updater/tree/main/hadolint-bin

pkgname=hadolint-bin
pkgver=2.16.1 # renovate: datasource=github-releases depName=hadolint/hadolint versioning=semver-coerced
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
sha256sums_x86_64=('a61d39d96e6567f80066a978f37374116392ebae7024f1e09130eb1c96402244')
sha256sums_aarch64=('a61d39d96e6567f80066a978f37374116392ebae7024f1e09130eb1c96402244')

package() {
  install -Dm755 "${srcdir}/${pkgname}-${pkgver}" "${pkgdir}/usr/bin/hadolint"
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
