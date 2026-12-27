# Maintainer: crux <crrvx@outlook.com>

pkgname=dsh-bin
_pkgname=dsh
pkgver=0.4.0_alpha.3
pkgrel=1
pkgdesc='DeepSeek-Harness: an open-source agent harness developed by DeepSeek AI'
arch=('x86_64' 'aarch64')
url='https://github.com/deepseek-ai/deepseek-harness'
license=('MIT')
depends=('nodejs' 'pnpm')
makedepends=('npm')
options=('!strip')
provides=("deepseek-harness")
conflicts=("${_pkgname}" "${_pkgname}-git" "deepseek-harness" "deepseek-harness-bin" "deepseek-harness-git")
source=("${_pkgname}-${pkgver}.tgz::https://registry.npmjs.org/@deepseek-ai/dsh/-/dsh-${pkgver//_/-}.tgz")
sha256sums=('6aac78658e82208014b2bb815e9580236bb65bdc50e1ac06c443bc67c09fd4c0')

package() {
  npm i -g \
    --prefix "${pkgdir}/usr" \
    --cache "${srcdir}/npm-cache" \
    --omit=dev \
    --no-audit \
    --no-fund \
    --allow-scripts=@deepseek-ai/dsh-subprocess-local,koffi,node-pty,protobufjs \
    "${srcdir}/${_pkgname}-${pkgver}.tgz"

  install -Dm644 \
    "${srcdir}/package/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
