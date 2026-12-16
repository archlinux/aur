# Maintainer: crux <crrvx@outlook.com>

pkgname=dsh-bin
_pkgname=dsh
pkgver=0.3.0_rc.3
pkgrel=1
pkgdesc='DeepSeek Harness: Everything is a Plugin'
arch=('x86_64' 'aarch64')
url='https://github.com/deepseek-ai/deepseek-harness'
license=('MIT')
depends=('nodejs' 'pnpm')
makedepends=('npm')
options=('!strip')
provides=("deepseek-harness")
conflicts=("${_pkgname}" "${_pkgname}-git" "deepseek-harness" "deepseek-harness-bin" "deepseek-harness-git")
source=("${_pkgname}-${pkgver}.tgz::https://registry.npmjs.org/@deepseek-ai/dsh/-/dsh-${pkgver//_/-}.tgz")
sha256sums=('1a2b525d5892a1a5c76558d15d1cc599b2dae3c4fe5266e27172c3d15ddc7b8d')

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
