# Maintainer: crowforkotlin <crowforkotlin@gmail.com>
pkgname=claude-ctl-bin
pkgver=0.1.1
pkgrel=1
pkgdesc='Desktop GUI for editing native Claude Code configuration files (prebuilt)'
arch=('x86_64')
url='https://github.com/crowforkotlin/claude-ctl'
license=('custom')
depends=('gtk3' 'webkit2gtk-4.1' 'libsoup3' 'dbus' 'glibc' 'gcc-libs')
provides=('claude-ctl')
conflicts=('claude-ctl')
source=("$url/releases/download/v$pkgver/claude-ctl_${pkgver}_amd64.deb")
sha256sums=('3680c3212ca290640311054f465fe81798a37cccb91619ae2f7255df33b50b5d')
noextract=("claude-ctl_${pkgver}_amd64.deb")
options=('!strip' '!debug')

package() {
    # 原样展开 CI 产出的 .deb（与 release 资产逐字节一致，不再二次编译），
    # 它已含 /usr/bin/claude-ctl、desktop 文件与 hicolor 图标。
    # 两步都用 bsdtar：libarchive 能自动识别 data.tar.gz/zst 的压缩，GNU tar 从管道读时不会。
    bsdtar -xOf "claude-ctl_${pkgver}_amd64.deb" data.tar.gz | bsdtar -xf - --no-same-owner -C "$pkgdir"
}
