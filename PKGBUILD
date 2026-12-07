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
_release=2026.12.0-rc.12
pkgver=2026.12.0rc12
_version=2026.12.0-rc.12
pkgrel=1
pkgdesc='Miyu, an AI assistant that runs on your own computer: the terminal interface'
arch=('x86_64' 'aarch64')
url='https://github.com/miyu-agent/miyu'
license=('AGPL-3.0-or-later')
# 过渡（issue #81）：rc.6 到 rc.10 的 miyu-tui、miyu-agent 要求核心「等于」那一版，paru 一个个升时先装新核心会被已装的旧包拦住。
# 这里另外声明自己也满足那几个确切的旧版本，旧包在升级途中照样满足；rc.11 起依赖都是 >=，正式版发出以后删掉这几项。
provides=('miyu-tui=2026.11.0rc6' 'miyu-tui=2026.11.0rc7' 'miyu-tui=2026.11.0rc8' 'miyu-tui=2026.11.0rc9' 'miyu-tui=2026.11.0rc10')
depends=('miyu-core>=2026.12.0rc12' 'glibc' 'gcc-libs')
options=('!strip' '!debug')
source_x86_64=("miyu-tui-${_version}-linux-x86_64.tar.gz::${url}/releases/download/v${_release}/tui-${_version}-linux-x86_64.tar.gz")
source_aarch64=("miyu-tui-${_version}-linux-aarch64.tar.gz::${url}/releases/download/v${_release}/tui-${_version}-linux-aarch64.tar.gz")
sha256sums_x86_64=('da4c574dc63b3c8ca661193ab67d4a8731208d9b3e42544a47b154469d9fc726')
sha256sums_aarch64=('a7fb037cf6a70cb824519b48ea5eaf44a20af76725510294c3986dfa9a8a6b45')

package() {
  install -d "${pkgdir}/usr/share/miyu/packages"
  cp -a tui "${pkgdir}/usr/share/miyu/packages/"
  install -Dm644 tui/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
