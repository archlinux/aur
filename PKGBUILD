# Maintainer: SHORiN <shorin@users.noreply.github.com>
#
# Miyu 的终端版：不带文件，只依赖满足最低版本的核心和终端。要托盘和网页的装 miyu-agent-desktop。
# 元包版本号规则：跟随核心发布版本（2026.12.10），核心发版或最低依赖下限变化时随之递增。
# 这个文件是模板（AUR 和 Release 里的 pacman 包共用一份），由 `cargo xtask packaging` 或者 `cargo xtask linux-packages` 填好版本再用；
# 别手改填出来的那份。

pkgname=miyu-agent
pkgver=2026.12.10
pkgrel=1
pkgdesc="A TUI agent harness that's user-friendly, RAM-efficient, good-looking and extensible."
arch=('any')
url='https://github.com/miyu-agent/miyu'
license=('AGPL-3.0-or-later')
depends=('miyu-core>=2026.12.10' 'miyu-tui>=2026.12.7')
