# Maintainer: MYT1 <MYT1 @ QQ .com>
# Maintainer: i4 <admin@i4.cn>
# Maintainer: taotieren <admin@taotieren.com>
pkgname=i4tools-bin
_pkgname=cn.i4Tools
pkgver=9.06.009
pkgrel=1
epoch=1
pkgdesc='爱思助手是一款集“高效管理 iOS 设备数据”，“智能刷机”和“免费下载海量应用游戏、铃声壁纸”等为一体的 iOS 设备管理工具。'
arch=('x86_64')
url="https://www.i4.cn/pro_pc.html"
license=('custom')
#软件本身集成了依赖。删除大量多余依赖表
depends=(
    'bash'
    'hicolor-icon-theme'
    'usbmuxd'
)
source=(
    "${_pkgname}_${pkgver}_amd64.deb::https://d-updater.i4.cn/i4tools9/download/linux/x64/${_pkgname}_${pkgver}_amd64.deb"
    "https://www.i4.cn/copyright.html"
)
sha256sums=('31e7c47efbb673ddf94a179d8638d167df9ebde4c4188f2f548e3e11f4782226'
            '378f61945c38c905cc8445a33c79871588ea0075de08e6a6f4a0c035d23af6af')

install=i4Tools.install

prepare() {
    tar -Jxf data.tar.xz -C "${srcdir}"
}

package() {
    install -m755 -d "${pkgdir}/opt/${pkgname%-bin}"
    install -m755 -d "${pkgdir}/usr/share/pixmaps"
    install -m755 -d "${pkgdir}/usr/share/icons/hicolor/scalable/apps"
    install -m755 -d "${pkgdir}/usr/bin" 
#    install -Dm755 "${srcdir}/opt/apps/cn.i4Tools/"run.sh "${pkgdir}/usr/bin/"${pkgname%-bin}
    install -Dm644 "${srcdir}/opt/apps/cn.i4Tools/"cn.i4Tools.desktop $pkgdir/usr/share/applications/${pkgname%-bin}.desktop
    install -Dm644 ${srcdir}/copyright.html "$pkgdir/usr/share/licenses/${pkgname%-bin}/copyright.html"
    cp -r "${srcdir}/opt/apps/cn.i4Tools/"* "${pkgdir}/opt/${pkgname%-bin}/"
    sed -i 's|/opt/apps/cn.i4Tools/run.sh|i4tools %u|g' \
        "$pkgdir/usr/share/applications/"${pkgname%-bin}.desktop
    sed -i 's|/opt/apps/cn.i4Tools/resources/logo.svg|i4tools|g' \
        "$pkgdir/usr/share/applications/"${pkgname%-bin}.desktop
    sed -i 's|utils|Utility;|g' \
        "$pkgdir/usr/share/applications/"${pkgname%-bin}.desktop
#    sed '7s/.*/    cd \/opt\/i4tools/g' -i "${pkgdir}/opt/i4tools/"run.sh
    sed -i 's|export QT_AUTO_SCREEN_SCALE_FACTOR=0|export QT_AUTO_SCREEN_SCALE_FACTOR=1|g' \
        "${pkgdir}/opt/i4tools/"run.sh
#    sed -i '8i\	export LD_LIBRARY_PATH=\/opt\/i4tools\/lib:$LD_LIBRARY_PATH' "${pkgdir}/opt/i4tools/"run.sh
#    cp -r "${srcdir}/opt/apps/cn.i4Tools/"* "${pkgdir}/opt/${pkgname%-bin}/"
    cd "${srcdir}/opt/apps/cn.i4Tools/resources"
#    cp logo.png "$pkgdir"/usr/share/pixmaps/${pkgname%-bin}.png
    cp logo.svg "$pkgdir"/usr/share/icons/hicolor/scalable/apps/${pkgname%-bin}.svg
    ln -s /opt/i4tools/run.sh "${pkgdir}/usr/bin/"${pkgname%-bin}
    rm -r ${pkgdir}/opt/i4tools/cn.i4Tools.desktop
    rm -r ${pkgdir}/opt/i4tools/share
}
