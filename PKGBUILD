# Maintainer: Amin Vakil <info AT aminvakil DOT com>

pkgname=hyperframes
pkgver=0.10.82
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
sha256sums=('e0146a59a0607347f9f6865acba0ed18e855d0eb64872c191c0ccf408a3be8cb'
            '90001f1e343e792ea73a5dd241cce58a16237e0c27f51229e713309d37d65fae'
            '0b060ab9a993a6532c5eae105e1ae1600293c3e75534f8b7f7b62fa1bd1c15a6')

package() {
  npm install --global --prefix "${pkgdir}/usr" \
    --ignore-scripts --no-audit --no-fund --cache "${srcdir}/npm-cache" \
    "${srcdir}/${pkgname}-${pkgver}.tgz"

  install -dm755 "${pkgdir}/usr/share/${pkgname}"
  cp -a "${pkgname}"/{plugin.json,skills} "${pkgdir}/usr/share/${pkgname}/"
  patch -Np1 -d "${pkgdir}/usr" < "${srcdir}/system-packages.patch"
}
