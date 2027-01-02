# Maintainer: SHORiN <shorin@users.noreply.github.com>
#
# 由 tools/pkg.py fill 照 packaging/aur/mi-agent-bin/PKGBUILD.in 填好版本和校验和，请不要手工修改填出来的这一份。
# 程序是发布的压缩包里的那几个，全静态，没有运行时依赖。它们已经去掉符号，不让 makepkg 再处理，装上的和压缩包里的一样。
# 三个程序要在同一个目录里，旧的命令 litemiyu 是指到 mi 的链接；联网的脚本 web，程序在 /usr/bin 旁边的 ../share/mi-agent/tools 里找。

pkgname=mi-agent-bin
_version=2027.1.1
pkgver=2027.1.1
pkgrel=1
pkgdesc='Extremely Lightweight TUI Agent Harness, yet user-friendly and capable enough for everyday work.'
arch=('x86_64' 'aarch64')
url='https://github.com/miyu-agent/mi'
license=('AGPL-3.0-or-later')
depends=()
# 2026.12.3 及以前叫 litemiyu。mi-agent 2026.12.3 是占名字的包，和 python-model-index 一样自己带着 /usr/bin/mi。
provides=("mi-agent=${pkgver}" "litemiyu=${pkgver}")
conflicts=('litemiyu' 'mi-agent<2026.12.4' 'python-model-index')
replaces=('litemiyu' 'litemiyu-bin')
options=('!strip' '!debug')
install=mi-agent-bin.install
source_x86_64=("mi-agent-${_version}-linux-x86_64.tar.gz::${url}/releases/download/v${_version}/mi-agent-${_version}-linux-x86_64.tar.gz")
source_aarch64=("mi-agent-${_version}-linux-aarch64.tar.gz::${url}/releases/download/v${_version}/mi-agent-${_version}-linux-aarch64.tar.gz")
sha256sums_x86_64=('e55efa0d9ce4c7b74d585ce1130c85c2e797b683329ea5026b4a52dd709ca37c')
sha256sums_aarch64=('45cc179a620e1de5d0f2a42697b005f951a136f4b64a2c52da7ea67097be2a8b')

package() {
  cd "mi-agent-${_version}-linux-${CARCH}"
  install -Dm755 -t "${pkgdir}/usr/bin" mi mi-config mi-mcp
  ln -s mi "${pkgdir}/usr/bin/litemiyu"
  install -Dm755 -t "${pkgdir}/usr/share/mi-agent/tools" tools/web
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" LICENSE THIRD-PARTY-LICENSES.txt
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}/core" core/LICENSE
}
