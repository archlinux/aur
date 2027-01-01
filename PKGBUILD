# Maintainer: SHORiN <shorin@users.noreply.github.com>
#
# mi 是一个极其轻量的终端 AI Agent Harness，目前的名字是 LiteMiyu。
# 新名字的版本发布以前，这个包安装 LiteMiyu，并提供 mi 命令。

pkgname=mi-agent-bin
pkgver=2026.12.3
pkgrel=1
pkgdesc='Extremely lightweight TUI agent harness, currently named LiteMiyu, with the mi command.'
arch=('any')
url='https://github.com/miyu-agent/litemiyu'
license=('AGPL-3.0-or-later')
depends=("litemiyu>=${pkgver}")
# 这两个包也安装 /usr/bin/mi。
provides=("mi-agent=${pkgver}")
conflicts=('mi-agent' 'python-model-index')

package() {
  install -d "${pkgdir}/usr/bin"
  ln -s litemiyu "${pkgdir}/usr/bin/mi"
}
