# Maintainer: Paul Klein <paulddq@gmail.com>
# Contributor: 張瑩
# Contributor: NekoLOvO
# Contributor: luosoy

pkgname=deepin-wine-wecom
_appid=com.qq.weixin.work.deepin  # name used inside the deb
pkgver=4.1.32.6005deepin11~spark1
pkgrel=1
pkgdesc="Deepin Wine 版企业微信 | Deepin-wine Wecom"
arch=('x86_64')
url="https://github.com/0ekk/deepin-wine-wecom"
license=('custom')
depends=(
    'spark-dwine-helper'
    'deepin-wine8-stable'
    # Wayland screen sharing
    'gst-plugin-pipewire'
    'gst-plugins-base-libs'
    'libnotify'
    'libx11'
    'libxext'
    'python-gobject'
    'xdg-desktop-portal'
)
# No conflicts=("$_appid") on purpose: pacman would offer to remove the old package, and that package's
# post_remove deletes every user's Wine prefix. The file conflict stops the install instead. See the README at $url.
source=(
    # GitHub replaces "~" with "." in release file names
    "${_appid}-${pkgver}_all.deb::${url}/releases/download/0.1.0/${_appid}-${pkgver//\~/.}_all.deb"
    "https://github.com/anthonyfok/fonts-wqy-microhei/raw/refs/heads/master/wqy-microhei.ttc"
    "wecom-share-shim.c"
    "wecom-share-helper"
    "wecom-share-launch"
    "wecom-share.service"
    "wecom-share.tmpfiles"
)
sha256sums=('d9e4514320f5ca2afc36eb8b5018edff94d4517d14a3acf6a27ba5bd4bb52f57'
            'e4bca8df123ce01b104780f576ea1a58b9a5ff1662a91124b6d3180cb6c88212'
            '96f768b3bce0aaa192b2645d33402d423107fb0ed4595bd343e196d1a4f1b0ce'
            '1fbb736b05237c4b42d8879523890568c4a907a6601da251c1537128081ace8a'
            'e644aac91c5f2a8a7a5d05f00c58468c48d365a6118e6ed1ca18a0d191d0b245'
            '5de26b748c7124756d04a037d78846d92a1bd0a5bb79b66ea623f162727fb927'
            '509061642e128cef71bae28e8421378077d4ca6f5026a17c2984416c8b7db481')

build() {
    gcc ${CPPFLAGS} ${CFLAGS} -fPIC -shared -o libwecomshare.so wecom-share-shim.c ${LDFLAGS} -lX11 -lXext
}

package() {
    bsdtar -xf "${srcdir}/data.tar.xz" -C "${pkgdir}/"
    rm -f "${pkgdir}/..deb"
    rm -rf "${pkgdir}/.lock"

    install -Dm644 "wqy-microhei.ttc" "${pkgdir}/usr/share/fonts/truetype/wqy/wqy-microhei.ttc"
    cp -rf ${pkgdir}/opt/apps/${_appid}/entries/* "${pkgdir}/usr/share/"

    install -Dm755 libwecomshare.so wecom-share-helper wecom-share-launch -t "${pkgdir}/usr/lib/wecom-share/"
    install -Dm644 wecom-share.service -t "${pkgdir}/usr/lib/systemd/user/"
    install -Dm644 wecom-share.tmpfiles "${pkgdir}/usr/lib/tmpfiles.d/wecom-share.conf"
    sed -i "s|^Exec=.*|Exec=/usr/lib/wecom-share/wecom-share-launch %f|" \
        "${pkgdir}/usr/share/applications/${_appid}.desktop"
}
