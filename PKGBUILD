# Maintainer: logan_reed <liulingzhang.work@icloud.com>

pkgname=rustmusic
pkgver=0.9.1
pkgrel=1
pkgdesc="A high-performance music player built with Rust and Tauri"
arch=('x86_64' 'aarch64')
url="https://github.com/LingyunStudio/RustMusic"
license=('Apache-2.0')
# 按二进制的 NEEDED 逐条列出；libsoup3 由 webkit2gtk-4.1 传递引入但也被直接链接，
# 依「depends 应列出所有直接依赖」仍显式声明
depends=('alsa-lib' 'cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'gtk3'
         'libayatana-appindicator' 'libsoup3' 'webkit2gtk-4.1')
options=('!strip' '!debug')
# updater 不管理两架构共用的 LICENSE；如上游许可变化，须手工核对并更新。
source=("${pkgname}-LICENSE::https://raw.githubusercontent.com/LingyunStudio/RustMusic/cff1abc919efecb116b05a9fdfc1b3b258013f6b/LICENSE")
# 写完整字面 URL：updater 遇到含 shell 变量的 URL 会跳过更新
# （pkgbuild_editor._update_source_field），用 ${pkgver} 模板会让
# update_source_url 静默失效。上游文件名含版本号，SRCDEST 不会命中旧缓存
source_x86_64=("https://github.com/LingyunStudio/RustMusic/releases/download/v0.9.1/RustMusic_0.9.1_amd64.deb")
source_aarch64=("https://github.com/LingyunStudio/RustMusic/releases/download/v0.9.1/RustMusic_0.9.1_arm64.deb")
b2sums=('5c150ef6311a8c820b2a1e29315c03569adf9fc25072f65d2e3110262455eb49ea0cff7d13862abe596c82644a99586559ff89a47deee438518d8081e6c351cc')
b2sums_x86_64=('ae771d7c8fc09e0e1be341c287d17b2a58bfe313d29534c941ad47eca5b5c4e465f7f8431d23534bf6965abdb9478f13f3174ac132f9f407751c2b6cfe7c52e0')
b2sums_aarch64=('3754ef16098d1d0af63b34fdad5ba3e2fd222ca42bbefe0e5f58a176d8b91b8800564ab58ad54b59926ff97b88db26b66491f90bbd2d595eaef668db4f916e2e')

package() {
    # 数据层是 data.tar.gz（非 xz），按解包后实际出现的文件名取
    bsdtar --no-same-owner -xf data.tar.gz -C "${pkgdir}/"

    # 上游 desktop 的 Categories 为空（菜单无法归类），补成音频播放器分类；
    # 文件名改为 pkgname 以与 AUR 包名一致
    sed -i 's|^Categories=.*|Categories=AudioVideo;Audio;Player;|' \
        "${pkgdir}/usr/share/applications/RustMusic.desktop"
    mv "${pkgdir}/usr/share/applications/RustMusic.desktop" \
        "${pkgdir}/usr/share/applications/${pkgname}.desktop"

    install -Dm644 "${pkgname}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
