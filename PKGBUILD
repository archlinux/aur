# Maintainer: pika02 <pikakolendo02 at gmail dot com>

_pkgname='imfile-desktop'
_Pkgname='imfile'
pkgname='imfile-appimage'
pkgver=2.3.5
pkgrel=1
pkgdesc='A full-featured download manager, forked from Motrix (AppImage version)'
arch=('x86_64' 'aarch64' 'armv7h')
url='https://github.com/imfile-io/imfile-desktop'
license=('MIT')
options=(!strip !debug)
depends=('fuse2' 'hicolor-icon-theme')
provides=('motrix' 'imfile')
conflicts=('imfile' 'imfile-bin')

_baseurl="${url}/releases/download/v${pkgver}"
source_x86_64=("${_Pkgname}-${pkgver}-x86_64.AppImage::${_baseurl}/imFile-${pkgver}.AppImage")
source_aarch64=("${_Pkgname}-${pkgver}-aarch64.AppImage::${_baseurl}/imFile-${pkgver}-arm64.AppImage")
source_armv7h=("${_Pkgname}-${pkgver}-armv7h.AppImage::${_baseurl}/imFile-${pkgver}-armv7l.AppImage")

sha256sums_x86_64=('0a3664f2d392c4ad5313e6c2ee1899e6e2602642e71bf64d572230b35055567b')
sha256sums_aarch64=('44730627bc78531fe4fa54b81343948863901183cfbad58c043cdabe521f52e9')
sha256sums_armv7h=('cdcdfc19b714495e60cb086afb31fc5479aaa8e61b8514e8eca420c71466b7e5')

_appimage="${_Pkgname}-${pkgver}-${CARCH}.AppImage"
noextract=("${_appimage}")

prepare() {
    chmod +x "${_appimage}"
    ./"${_appimage}" --appimage-extract
}

package() {
# 安装原始 AppImage
install -Dm755 "${srcdir}/${_appimage}" "${pkgdir}/opt/${pkgname}/${pkgname}.AppImage"

# 修复桌面文件
sed -i \
    -e "s|Exec=AppRun|Exec=/usr/bin/${pkgname}|" \
    -e "s|Icon=.*|Icon=imfile|" \
    "${srcdir}/squashfs-root/imfile.desktop"

# 桌面集成
install -Dm644 "${srcdir}/squashfs-root/imfile.desktop" \
    "${pkgdir}/usr/share/applications/${pkgname}.desktop"

# 图标处理
install -d "${pkgdir}/usr/share/icons"
cp -R "${srcdir}/squashfs-root/usr/share/icons/hicolor" "${pkgdir}/usr/share/icons/"
find "${pkgdir}/usr/share/icons/hicolor" -type d -exec chmod 755 {} \;
find "${pkgdir}/usr/share/icons/hicolor" -type f -exec chmod 644 {} \;

# 创建启动器脚本
install -Dm755 /dev/stdin "${pkgdir}/usr/bin/${pkgname}" <<EOF
#!/bin/sh
exec /opt/${pkgname}/${pkgname}.AppImage "\$@"
EOF

# 许可证文件
install -Dm644 "${srcdir}/squashfs-root/LICENSE.electron.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    
# MIME类型处理
install -Dm644 "${srcdir}/squashfs-root/usr/share/mime/packages/imfile.xml" \
    "${pkgdir}/usr/share/mime/packages/imfile.xml"
}

post_install() {
update-mime-database /usr/share/mime
}

post_upgrade() {
post_install
}
