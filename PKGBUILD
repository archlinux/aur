# Maintainer: crux <crrvx@outlook.com>

pkgname=dsh-bin
_pkgname=dsh
pkgver=0.3.0_rc.4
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
sha256sums=('b4fb1d441a2249ad0fbfdadbe43962dc9361ec90186921b9c8e93d615ace8382')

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
