# Maintainer: lzsnyy <710080675@qq.com>

pkgname=freecode-desktop-bin
_release=0.1.0-rc.2046
pkgver=0.1.0.rc2046
pkgrel=1
pkgdesc="Freecode desktop coding workspace (prebuilt Arch package from upstream)"
arch=('x86_64')
url="https://freecode.sh/"
license=('LicenseRef-Freecode')
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'glib2' 'glibc' 'gtk3'
         'libcups' 'libdrm' 'libx11' 'libxcb' 'libxcomposite' 'libxdamage'
         'libxext' 'libxfixes' 'libxkbcommon' 'libxrandr' 'mesa' 'nspr' 'nss'
         'pango' 'xdg-utils')
provides=('freecode-desktop')
conflicts=('freecode-desktop')
options=('!strip' '!debug')
source_x86_64=("freecode-desktop-${_release}-linux-x64.pkg.tar.zst::https://releases.freecode.sh/native/desktop-linux/releases/v${_release}/freecode-desktop-${_release}-linux-x64.pkg.tar.zst")
sha256sums_x86_64=('436b9a86be6ee8203c59aafd36391718c3363ed8158d05d2cb92aacddf23a5bc')

# 上游只发布 Arch 包（x86_64），没有 aarch64 构建，因此这里按包重打包：
# 直接解出 /opt/freecode、/usr/bin/freecode 与 desktop 项，不重新打包 Electron。
package() {
    bsdtar -xf "${srcdir}/freecode-desktop-${_release}-linux-x64.pkg.tar.zst" \
        -C "${pkgdir}" \
        --exclude '.PKGINFO' --exclude '.BUILDINFO' --exclude '.MTREE'

    # Chromium 的 setuid 沙箱：上游包已带 4755，显式再设一次防止解包丢位。
    chmod 4755 "${pkgdir}/opt/freecode/chrome-sandbox"
}
