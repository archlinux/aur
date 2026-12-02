# Maintainer: SHORiN <shorin@users.noreply.github.com>
#
# Miyu 的终端：装 GitHub Release 上的 tui-<版本>-<系统>.tar.gz（分包名照包编号）。版本照它自己的清单，
# 和核心的不一样；下载地址照核心的发版标签。
# 这个文件是模板（AUR 和 Release 里的 pacman 包共用一份），由 `cargo xtask packaging` 或者 `cargo xtask linux-packages`
# 填好版本、哈希再用；别手改填出来的那份。核心要同一版（终端版、桌面版能混着装的前提）。
#
# 压缩包里直接是包文件夹，原样放进 /usr/share/miyu/packages/tui/：核心照 XDG_DATA_DIRS 认它是「系统加装」那一层，
# 程序在包文件夹的 bin/ 里。

pkgname=miyu-tui
_release=2026.11.0-rc.9
pkgver=2026.11.0rc9
_version=2026.11.0-rc.9
pkgrel=1
pkgdesc='Miyu, an AI assistant that runs on your own computer: the terminal interface'
arch=('x86_64' 'aarch64')
url='https://github.com/miyu-agent/miyu'
license=('AGPL-3.0-or-later')
depends=('miyu-core=2026.11.0rc9' 'glibc' 'gcc-libs')
options=('!strip' '!debug')
source_x86_64=("miyu-tui-${_version}-linux-x86_64.tar.gz::${url}/releases/download/v${_release}/tui-${_version}-linux-x86_64.tar.gz")
source_aarch64=("miyu-tui-${_version}-linux-aarch64.tar.gz::${url}/releases/download/v${_release}/tui-${_version}-linux-aarch64.tar.gz")
sha256sums_x86_64=('3f65e05fb3c0972e571ff045798cba66711a5dc349a1991a7a99a76436e52fa3')
sha256sums_aarch64=('ab9351fa158175cbf6cd6edcb0357335f2191a1fa81ee50a1842c394082ed43f')

package() {
  install -d "${pkgdir}/usr/share/miyu/packages"
  cp -a tui "${pkgdir}/usr/share/miyu/packages/"
  install -Dm644 tui/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
