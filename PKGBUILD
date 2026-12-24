# Maintainer: Amin Vakil <info AT aminvakil DOT com>

pkgname=hyperframes
pkgver=0.10.68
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
sha256sums=('8475bd42a05e5b350c6ec45381b2fc7a774f6dcf88d79d5cb2aa8e81f80602c3'
            '5b364323290bc7a6742ba2cf116de8d1b387f041d49a53c824b8ea7a25e9b406'
            '0b060ab9a993a6532c5eae105e1ae1600293c3e75534f8b7f7b62fa1bd1c15a6')

package() {
  npm install --global --prefix "${pkgdir}/usr" \
    --ignore-scripts --no-audit --no-fund --cache "${srcdir}/npm-cache" \
    "${srcdir}/${pkgname}-${pkgver}.tgz"

  install -dm755 "${pkgdir}/usr/share/${pkgname}"
  cp -a "${pkgname}"/{plugin.json,skills} "${pkgdir}/usr/share/${pkgname}/"
  patch -Np1 -d "${pkgdir}/usr" < "${srcdir}/system-packages.patch"
}
