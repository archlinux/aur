# Maintainer: Sergio Fernandez (GeiserX) <9169332+GeiserX@users.noreply.github.com>
# The CLI release (.github/workflows/aur.yml) sets pkgver and sha256sums and pushes
# this file with its .SRCINFO to ssh://aur@aur.archlinux.org/lynxprompt.git.
pkgname=lynxprompt
pkgver=5.0.0
pkgrel=1
pkgdesc='Keep, version and share the files that steer coding agents'
arch=('any')
url='https://lynxprompt.com'
license=('AGPL-3.0-or-later')
depends=('nodejs>=22.21')
makedepends=('npm')
source=("https://registry.npmjs.org/${pkgname}/-/${pkgname}-${pkgver}.tgz")
sha256sums=('806cc4685bb876b4615b05a90474a402cd76d1b96641b8ee5dcb0c7c0f9d10fa')
noextract=("${pkgname}-${pkgver}.tgz")

package() {
    npm install -g --cache "${srcdir}/npm-cache" --prefix="${pkgdir}/usr" "${srcdir}/${pkgname}-${pkgver}.tgz"

    # Fix permissions
    find "${pkgdir}/usr" -type d -exec chmod 755 {} +

    # Remove references to pkgdir
    find "${pkgdir}" -name package.json -exec sed -i "s|${pkgdir}||g" {} +

    # Install license
    install -Dm644 "${pkgdir}/usr/lib/node_modules/${pkgname}/LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
