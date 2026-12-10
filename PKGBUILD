# Maintainer: logan_reed <liulingzhang.work@icloud.com>

pkgname=easytier-gui-nightly-bin
pkgver=2.7.1.r20261205.d6a1b6d
pkgrel=1
pkgdesc="Mesh VPN with WireGuard support (nightly, prebuilt GUI)"
arch=('x86_64' 'aarch64')
url="https://github.com/EasyTier/EasyTier"
license=('LGPL-3.0-only')
# readelf -d 的 NEEDED（x86_64 与 aarch64 一致）：gtk3 / gdk-pixbuf2 / cairo / glib2 / dbus /
# webkit2gtk-4.1 / libsoup3 / gcc-libs（libgcc_s.so.1）/ glibc。Arch 规范要求列出所有直接库依赖，
# 不依赖传递依赖，所以 gcc-libs 虽被 namcap 判为 implicitly satisfied 也保留；
# hicolor-icon-theme：安装了 hicolor 图标，namcap 要求；
# deb 的 Depends 另有 pkexec（polkit，提权创建 TUN）；托盘库 libayatana-appindicator
# 由程序 dlopen 加载，不出现在 NEEDED 里，缺失会导致托盘初始化失败
depends=('cairo' 'dbus' 'gcc-libs' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme'
         'libayatana-appindicator' 'libsoup3' 'polkit' 'webkit2gtk-4.1')
provides=("easytier-gui=${pkgver}")
conflicts=('easytier-gui' 'easytier-gui-bin' 'easytier-gui-pre-bin')
options=('!strip' '!debug')

# 上游滚动的 `nightly` 发布，版本为「基准版本.r提交日期.短哈希」。
# 资产文件名固定为上一个发布版，必须用 :: 别名加版本与 pkgrel 破除 SRCDEST 缓存；
# URL 保持字面量（不含 shell 变量），updater 才能改写 source 字段。
source=('LICENSE')
source_x86_64=("${pkgname}-x86_64-${pkgver}-${pkgrel}.deb::https://github.com/EasyTier/EasyTier/releases/download/nightly/easytier-gui_2.7.1_amd64.deb")
source_aarch64=("${pkgname}-aarch64-${pkgver}-${pkgrel}.deb::https://github.com/EasyTier/EasyTier/releases/download/nightly/easytier-gui_2.7.1_arm64.deb")
b2sums=('4f97bb19f3d6aa5af71bec5a070b4317c0742069d23f591092e435ff8805788f7279524a1bb8a10e67a1013e0391e4a719bb8d89ccdae728b4eb134d7697a3c8')
b2sums_x86_64=('32e836c1a98849507f3ceb850ec3ba8cea7a1755e23fb45eb9a1d4b218cf43491f9384cafbc3488d11e53a52dd4d8048372e332ab2e477f53bd9535ce503046f')
b2sums_aarch64=('2ea6b624e9360094b8c88871dd5f753a3412ec94113d241ed1837505ee87701e8d6edcbe8dc8c7dad27d801a90004eecad16f889107ddf29657244b2ab42a93f')

package() {
    # makepkg 已把 deb 的 control/data 归档解到 srcdir
    bsdtar -xf "${srcdir}"/data.tar.* -C "${pkgdir}/"

    # 上游 desktop 的 Categories 为空、Name 与可执行名相同，补成合规的菜单项
    sed -i -e 's|^Categories=.*|Categories=Network;|' -e 's|^Name=.*|Name=EasyTier|' \
        "${pkgdir}/usr/share/applications/easytier-gui.desktop"

    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
