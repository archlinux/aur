# Maintainer: logan_reed <liulingzhang.work@icloud.com>

pkgname=rustmusic
pkgver=0.9.3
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
source_x86_64=("https://github.com/LingyunStudio/RustMusic/releases/download/v0.9.3/RustMusic_0.9.3_amd64.deb")
source_aarch64=("https://github.com/LingyunStudio/RustMusic/releases/download/v0.9.3/RustMusic_0.9.3_arm64.deb")
b2sums=('5c150ef6311a8c820b2a1e29315c03569adf9fc25072f65d2e3110262455eb49ea0cff7d13862abe596c82644a99586559ff89a47deee438518d8081e6c351cc')
b2sums_x86_64=('44598d11add311fd1f97d4bc7e7b9e46fcc89175026c1d197ceed32839324b180d33beb0f85c42558f93679a237a2ee8b34167a55ab8629b62c0d43c1d104fdd')
b2sums_aarch64=('5fb8178cc586c71e13df1e4b7e0bfc82522d1b7cb9e6c9bf28f3a73449242ded3c4fc46ae0b226d715b2d5bed0decff964de96f403c77d65adece47fe85cf8e5')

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
