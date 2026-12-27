# Maintainer: Amin Vakil <info AT aminvakil DOT com>

pkgname=hyperframes
pkgver=0.10.77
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
sha256sums=('e8de58401551272215ca110b27b5759f5c9adf9f504183e12e876b8b43014c94'
            '416a221a02f372bd6a58090f22307cded7dce74d81922ae59480a70a5203f2dc'
            '0b060ab9a993a6532c5eae105e1ae1600293c3e75534f8b7f7b62fa1bd1c15a6')

package() {
  npm install --global --prefix "${pkgdir}/usr" \
    --ignore-scripts --no-audit --no-fund --cache "${srcdir}/npm-cache" \
    "${srcdir}/${pkgname}-${pkgver}.tgz"

  install -dm755 "${pkgdir}/usr/share/${pkgname}"
  cp -a "${pkgname}"/{plugin.json,skills} "${pkgdir}/usr/share/${pkgname}/"
  patch -Np1 -d "${pkgdir}/usr" < "${srcdir}/system-packages.patch"
}
