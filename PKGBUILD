# Maintainer: SHORiN <shorin@users.noreply.github.com>
#
# 由 tools/pkg.py fill 照 packaging/aur/mi-agent-bin/PKGBUILD.in 填好版本和校验和，请不要手工修改填出来的这一份。
# 程序是发布的压缩包里的那几个，全静态，没有运行时依赖。它们已经去掉符号，不让 makepkg 再处理，装上的和压缩包里的一样。
# 三个程序要在同一个目录里，旧的命令 litemiyu 是指到 mi 的链接；联网的脚本 web，程序在 /usr/bin 旁边的 ../share/mi-agent/tools 里找。

pkgname=mi-agent-bin
_version=2027.1.0
pkgver=2027.1.0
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
sha256sums_x86_64=('f5a1219ee22b6455586d4776b982bbd10c1eb9318f8e28f82d25f1beeaf9a31a')
sha256sums_aarch64=('e464f0748ab7eefb824bca6d85797a8cd3e9ac65185eefabc0744f618deae9e4')

package() {
  cd "mi-agent-${_version}-linux-${CARCH}"
  install -Dm755 -t "${pkgdir}/usr/bin" mi mi-config mi-mcp
  ln -s mi "${pkgdir}/usr/bin/litemiyu"
  install -Dm755 -t "${pkgdir}/usr/share/mi-agent/tools" tools/web
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" LICENSE THIRD-PARTY-LICENSES.txt
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}/core" core/LICENSE
}
