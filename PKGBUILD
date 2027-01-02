# Maintainer: logan_reed <liulingzhang.work@icloud.com>

pkgname=mm3a-studio-pre-bin
pkgver=1.0.0_rc.3
pkgrel=1
pkgdesc='MOONDROP MM3A (MD-SP-007) desktop studio, daemon, and CLI (pre-release)'
arch=('x86_64' 'aarch64')
url='https://github.com/awsl1414/mm3a-studio'
license=('MIT')
depends=(
    'bluez-libs'
    'gtk3'
    'hidapi'
    'libayatana-appindicator'
    'systemd-libs'
    'webkit2gtk-4.1'
)
provides=("mm3a-studio=${pkgver}")
conflicts=('mm3a-studio' 'mm3a-studio-bin' 'mm3a-studio-git')
options=('!strip' '!debug')
install=${pkgname}.install

noextract=(
    "${pkgname}-v${pkgver}-${pkgrel}-x86_64.pkg.tar.zst"
    "${pkgname}-v${pkgver}-${pkgrel}-aarch64.pkg.tar.zst"
)
# source URL 保持字面量以便 aur-auto-update 在 update_source_url=true 时直接改写；
# :: 左侧别名含 ${pkgname}/${pkgver}/${pkgrel}，破除 SRCDEST 缓存并与 mm3a-studio-bin 隔离。
source_x86_64=("${pkgname}-v${pkgver}-${pkgrel}-x86_64.pkg.tar.zst::https://github.com/awsl1414/mm3a-studio/releases/download/v1.0.0-rc.3/MM3A-Studio-v1.0.0-rc.3-x86_64.pkg.tar.zst")
source_aarch64=("${pkgname}-v${pkgver}-${pkgrel}-aarch64.pkg.tar.zst::https://github.com/awsl1414/mm3a-studio/releases/download/v1.0.0-rc.3/MM3A-Studio-v1.0.0-rc.3-aarch64.pkg.tar.zst")
# awsl1414/mm3a-studio 尚未发布首个预览版 Release，暂置 SKIP 占位；
# 首次发版后 aur-auto-update 会下载产物并自动替换为真实 b2 校验和。
b2sums_x86_64=('36b22c35b0c70ce02274a83d66fcb970a8122d5545f2cf2ba6bfcfb64d356dba066a1957113cab044c80aaea58c0d4d04d0b5cdc9ba79a350671e36c924ba9b8')
b2sums_aarch64=('a507d1f4f382dee15205d3de09980fe9b9be0ac366d468ac8c9f75a1fb38534c676dc3fb2bc593abbd94b5e2c550674c512352f80d33b62ea14ca31be80ceb84')
package() {
    # 仅解出 usr/，避免把上游包内的 .PKGINFO/.MTREE/.BUILDINFO/.INSTALL 混入 ${pkgdir}
    bsdtar --no-same-owner -xf "${srcdir}/${pkgname}-v${pkgver}-${pkgrel}-${CARCH}.pkg.tar.zst" -C "${pkgdir}" usr
}
