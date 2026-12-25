# Maintainer: Paul Klein <paulddq@gmail.com>

pkgname=wine-wecom
pkgver=5.0.13.8035
pkgrel=4
_wine=wine-12.0rc2-3  # release with the Wine that GitHub Actions built from patches/
pkgdesc="Unofficial package of WeCom (企业微信) on a Wine patched for it, with screen sharing under Wayland"
arch=('x86_64')
url="https://github.com/0ekk/wecom-linux"
license=('LicenseRef-WeCom' 'LGPL-2.1-or-later')
depends=(
    # Wine
    'alsa-lib'
    'dbus'
    'fontconfig'
    'freetype2'
    'gnutls'
    'gst-plugins-base-libs'
    'krb5'
    'libcups'
    'libglvnd'
    'libpulse'
    'libusb'
    'libxcomposite'
    'libxcursor'
    'libxi'
    'libxinerama'
    'libxkbcommon'
    'libxrandr'
    'libxxf86vm'
    'sdl2-compat'
    'vulkan-icd-loader'
    'wayland'
    # Start script and preloaded library
    'adobe-source-han-sans-cn-fonts'
    'adobe-source-han-serif-cn-fonts'
    'libx11'
    'libxcb'
    'libxext'
    'xorg-xrdb'
    # Wayland screen sharing
    'gst-plugin-pipewire'
    'python-gobject'
    'xdg-desktop-portal'
)
makedepends=('7zip' 'python')
optdepends=(
    'gst-libav: play videos'
    'ttf-carlito: stands in for Calibri in documents'
    'ttf-liberation: stands in for Arial, Times New Roman and Courier New in documents'
    'v4l-utils: more camera formats'
)
# Both install the screen sharing service. This one replaces the other, but never by itself: WeCom 5 changes the chat history.
conflicts=('deepin-wine-wecom')
options=('!strip' '!debug')
install=wine-wecom.install
source=(
    "https://dldir1.qq.com/wework/work_weixin/WeCom_${pkgver}.exe"
    # Microsoft's rich text control. Microsoft no longer offers this file itself.
    "https://web.archive.org/web/20060719183242/https://download.microsoft.com/download/WindowsInstaller/Install/2.0/W9XMe/EN-US/InstMsiA.exe"
    "${_wine}.tar.zst::${url}/releases/download/${_wine}/wine-runtime.tar.zst"
    "wecom-share-shim.c"
    "wecom-streams.c"
    "wecom-caption.c"
    "wecom-share-helper"
    "wecom-share.service"
    "wecom-share.tmpfiles"
    "extract-client.sh"
    "patch-client.py"
    "wine-wecom"
    "settings.reg"
    "xresources"
    "wine-wecom.desktop"
)
sha256sums=('af4b1b25037045d4e329e934950a69fbf7bd139e7d08c9deea19a22e544e4195'
            '536e4c8385d7d250fd5702a6868d1ed004692136eefad22252d0dac15f02563a'
            'd7fe634b4dbaa416dfdd3448b9c914367eb0c2cbcdcc877f8506a1ef5108c86c'
            'bd281a4919f7b866c58fe47cfc115ca66ee463e5bc5262e546bb335e52794ade'
            '3f2368674e0f37d4ddc78bbfda714390babb0902b65e9959c5b3f00a350d225a'
            'c62883095a0811b4c86df4bf4f5cc151a42db2be2ba2d47c07cbbee224586754'
            '1fbb736b05237c4b42d8879523890568c4a907a6601da251c1537128081ace8a'
            '5de26b748c7124756d04a037d78846d92a1bd0a5bb79b66ea623f162727fb927'
            '509061642e128cef71bae28e8421378077d4ca6f5026a17c2984416c8b7db481'
            '61569e0e9e032c7526729d6d1bd228299f6c81a721a955882a063c1c0a0e8685'
            'a6dbc91a5b831ece926a42f5aeec69e0a47f9f0b54edfbadde85913e6b56f106'
            'cd514ae5c91a56b221ffb7de69be5dd337079e7195d44aacf5f361bb18385392'
            'a36e6862bab2d22ff59e9e16b15eff113441c7a37da711fbc3fbb6ecdc6820b4'
            '83997ab628e3f1460a13de024ef9e8e3492202eebed392c6baa6e3ce46c1c716'
            'ae2dab2effdd4da72fd87343051ce4d138ecc56be88f160bc5d9a635f5597eb9')

prepare() {
    rm -rf client icon
    bash extract-client.sh "WeCom_${pkgver}.exe" client
    7z e -y -bso0 -bsp0 -oclient/dlls/x86 InstMsiA.exe riched20.dll msls31.dll
    7z e -y -bso0 -bsp0 -oicon client/app/WXWork.exe '.rsrc/2052/ICON/1'
}

build() {
    gcc ${CPPFLAGS} ${CFLAGS} -fPIC -shared -o libwecomshare.so wecom-share-shim.c wecom-streams.c wecom-caption.c \
        ${LDFLAGS} -lX11 -lXext -lxcb -lxcb-damage
}

package() {
    local opt="${pkgdir}/opt/wine-wecom"
    install -d "${opt}" "${pkgdir}/usr/bin"
    cp -al client/app client/mailbak client/dlls wine "${opt}/"
    # Only needed to compile programs with Wine
    rm -r "${opt}/wine/include" "${opt}/wine/share/"{applications,man} "${opt}"/wine/lib/wine/*/*.a
    install -m755 wine-wecom libwecomshare.so -t "${opt}"
    install -m644 settings.reg xresources -t "${opt}"
    ln -s /opt/wine-wecom/wine-wecom "${pkgdir}/usr/bin/"

    install -Dm755 wecom-share-helper -t "${pkgdir}/usr/lib/wecom-share/"
    install -Dm644 wecom-share.service -t "${pkgdir}/usr/lib/systemd/user/"
    install -Dm644 wecom-share.tmpfiles "${pkgdir}/usr/lib/tmpfiles.d/wecom-share.conf"
    install -Dm644 wine-wecom.desktop -t "${pkgdir}/usr/share/applications/"
    install -Dm644 icon/1 "${pkgdir}/usr/share/icons/hicolor/256x256/apps/wine-wecom.png"
    install -Dm644 wine/licenses/* -t "${pkgdir}/usr/share/licenses/wine-wecom/"
}
