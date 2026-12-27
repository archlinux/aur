# Maintainer: Wyrd Company <support@wyrd.company>
pkgname='dcbuild-bin'
pkgver='0.5.0'
pkgrel=1
pkgdesc='Build and run development containers'
arch=('x86_64' 'aarch64')
url='https://github.com/wyrd-company/devcontainer-builder'
license=('MIT')
provides=('dcbuild')
conflicts=('dcbuild')
options=('!strip')
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://repo.wyrd.foo/artifacts/dcbuild/0.5.0/dcbuild_0.5.0_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://repo.wyrd.foo/artifacts/dcbuild/0.5.0/dcbuild_0.5.0_linux_aarch64.tar.gz")
sha256sums_x86_64=('1449f11050aaa310e152434170367e7caf351bf6f532beb7224c13c38acbadb5')
sha256sums_aarch64=('04b2cee8c935c68022072e756a1fa9ef3b73d0fe636144766b4161198e9cfb3a')

package() {
  install -Dm755 "${srcdir}/dcbuild" "${pkgdir}/usr/bin/dcbuild"
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/README.md" "${pkgdir}/usr/share/doc/dcbuild/README.md"
}
