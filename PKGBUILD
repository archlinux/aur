# Maintainer: logan_reed <liulingzhang.work@icloud.com>

pkgname=easytier-gui-nightly-bin
pkgver=2.7.1.r20261221.0fa443b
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
b2sums_x86_64=('b6d459009af3d681bd95669555f96e5878cbfbd98bca31820e7100e47408ade4394c9c9ecc062e82c217eade7fbba68b393ff68de943bb3d110c5128feacef45')
b2sums_aarch64=('24c69ca00c6e275339afa97c6a7b8bc0eda82637dc86920f9b47c3e3b42ac51be57d21a860ed9ca1d57b60e848d84c907d0585e334927b841a914acd6881d923')
package() {
    # makepkg 已把 deb 的 control/data 归档解到 srcdir
    bsdtar -xf "${srcdir}"/data.tar.* -C "${pkgdir}/"

    # 上游 desktop 的 Categories 为空、Name 与可执行名相同，补成合规的菜单项
    sed -i -e 's|^Categories=.*|Categories=Network;|' -e 's|^Name=.*|Name=EasyTier|' \
        "${pkgdir}/usr/share/applications/easytier-gui.desktop"

    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
