# Maintainer: Amin Vakil <info AT aminvakil DOT com>

pkgname=hyperframes
pkgver=0.10.63
pkgrel=1
pkgdesc="Render HTML, CSS and JavaScript to video with a local CLI and agent skills"
arch=('x86_64' 'aarch64')
url="https://github.com/heygen-com/hyperframes"
license=('Apache-2.0')
depends=('nodejs' 'npm' 'chromium' 'ffmpeg')
optdepends=('pi: load the bundled skills with pi install /usr/share/hyperframes')
options=('!strip' '!debug')
source=("https://registry.npmjs.org/${pkgname}/-/${pkgname}-${pkgver}.tgz"
        "${pkgname}-agent-plugin-${pkgver}.zip::${url}/releases/download/v${pkgver}/${pkgname}-agent-plugin.zip"
        'system-packages.patch')
noextract=("${pkgname}-${pkgver}.tgz")
sha256sums=('384e39112b88f830d29ce877bc7d763ac86210ebf84430af16afc525c5020fb5'
            '3d710d2e7cb705919acd696472a1da5b2121720d37dbfe55a7331592efbfe879'
            '0b060ab9a993a6532c5eae105e1ae1600293c3e75534f8b7f7b62fa1bd1c15a6')

package() {
  npm install --global --prefix "${pkgdir}/usr" \
    --ignore-scripts --no-audit --no-fund --cache "${srcdir}/npm-cache" \
    "${srcdir}/${pkgname}-${pkgver}.tgz"

  install -dm755 "${pkgdir}/usr/share/${pkgname}"
  cp -a "${pkgname}"/{plugin.json,skills} "${pkgdir}/usr/share/${pkgname}/"
  patch -Np1 -d "${pkgdir}/usr" < "${srcdir}/system-packages.patch"
}
