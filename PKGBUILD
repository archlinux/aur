# Maintainer: Genesis <tofupedia.fr@gmail.com>

pkgname=ankama-launcher
epoch=1
pkgver=0.16.0
pkgrel=2
pkgdesc='A multi-game portal for all Ankama games.'
url='https://www.ankama.com/en/launcher'

arch=('x86_64' 'aarch64')
license=('custom:Ankama License')
install='ankama-launcher.install'
depends=('alsa-lib' 'at-spi2-core' 'gtk3' 'libnotify' 'libsecret' 'org.freedesktop.secrets' 'libxss' 'libxtst' 'nss' 'util-linux-libs' 'xdg-utils')
optdepends=('libappindicator-gtk3: tray icon'
            'xdotool: game window focus shortcuts on X11'
            'java-runtime: to play Wakfu')
options=('!strip' '!debug')
_source_url='https://launcher2-prod.cdn.ankama.com/installers/production/linux/Ankama_Launcher_production'
source_x86_64=("${pkgname}-${pkgver}-x86_64.deb::${_source_url}_amd64.deb")
source_aarch64=("${pkgname}-${pkgver}-aarch64.deb::${_source_url}_arm64.deb")
sha512sums_x86_64=('f17bab118d5a9278e1ceb2ee410e645c60aadba56ea6eb723e50773d152cf70e9fe80e96c4da914568169cf80941f653fc3dd6aec4786d2e509d02141c1dc31c')
sha512sums_aarch64=('cf695d1d4f29e42f482c86939c70fbdedb66505f0a646039fc267410c7d5e25624e1acb0da5624e50f1fe9a23481e09e9b3b3d0348ab3888290b6f68b38b73df')

package() {
    bsdtar -xf data.tar.* -C "${pkgdir}" --no-same-permissions --exclude './usr/share/doc'
    mv "${pkgdir}/opt/Ankama Launcher 2" "${pkgdir}/opt/${pkgname}"
    install -dm755 "${pkgdir}/usr/bin"
    ln -s "/opt/${pkgname}/ankama-launcher-2" "${pkgdir}/usr/bin/${pkgname}"
    sed -i "s|^Exec=.*|Exec=${pkgname} %U|" "${pkgdir}/usr/share/applications/ankama-launcher-2.desktop"

    # Disable the built-in updater: it would download each new .deb at startup, then fail to install it on Arch.
    # An unreachable URL makes the update check fail instantly, and the launcher then starts normally.
    sed -i "s|^url: .*|url: http://127.0.0.1:9|" "${pkgdir}/opt/${pkgname}/resources/app-update.yml"
}
