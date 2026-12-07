# Maintainer: Genesis <tofupedia.fr@gmail.com>

pkgname=ankama-launcher
epoch=1
pkgver=0.16.2
pkgrel=1
pkgdesc='Official launcher for Ankama games (Dofus, Dofus Retro, Wakfu)'
url='https://www.ankama.com/en/launcher'

arch=('x86_64' 'aarch64')
license=('LicenseRef-Ankama-ToU')
install='ankama-launcher.install'
depends=('alsa-lib' 'at-spi2-core' 'gtk3' 'libnotify' 'libsecret' 'org.freedesktop.secrets' 'libxss' 'libxtst' 'nss' 'util-linux-libs' 'xdg-utils')
optdepends=('libappindicator-gtk3: tray icon'
            'xdotool: game window focus shortcuts on X11')
options=('!strip' '!debug')
source=('LICENSE')
_source_url='https://launcher2-prod.cdn.ankama.com/installers/production/linux/Ankama_Launcher_production'
source_x86_64=("${pkgname}-${pkgver}-x86_64.deb::${_source_url}_amd64.deb")
source_aarch64=("${pkgname}-${pkgver}-aarch64.deb::${_source_url}_arm64.deb")
sha512sums=('3add7c123544655095e1589da49e115f2c75e96c25258d79f46d1698032ae56f7c3b23addc312b5a5d678f19a3365a6964c46354f309c87c2c0580e5b633d1d3')
sha512sums_x86_64=('c80d0acd93655890a6d880297feb13ba0c5310c8966d50453711545bdcc2ff7e7b259a15d2ae2da099841aa5378fe19a29715946069030f03ad93054b4b3e0c3')
sha512sums_aarch64=('15de7e2dc917104c91851d77d29576f39c3ff6df974e45493347488c7910cb64001078aaf77994a7d7b7da6b8f23201662fe764e83ce29daad4bada2d1aec1fb')

package() {
    bsdtar -xf data.tar.* -C "${pkgdir}" --no-same-permissions --exclude './usr/share/doc'
    mv "${pkgdir}/opt/Ankama Launcher 2" "${pkgdir}/opt/${pkgname}"
    install -dm755 "${pkgdir}/usr/bin"
    ln -s "/opt/${pkgname}/ankama-launcher-2" "${pkgdir}/usr/bin/${pkgname}"
    install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
    ln -s "/opt/${pkgname}/LICENSE.electron.txt" "/opt/${pkgname}/LICENSES.chromium.html" "${pkgdir}/usr/share/licenses/${pkgname}/"
    sed -i "s|^Exec=.*|Exec=${pkgname} %U|" "${pkgdir}/usr/share/applications/ankama-launcher-2.desktop"

    # Disable the built-in updater: it would download each new .deb at startup, then fail to install it on Arch.
    # An unreachable URL makes the update check fail instantly, and the launcher then starts normally.
    sed -i "s|^url: .*|url: http://127.0.0.1:9|" "${pkgdir}/opt/${pkgname}/resources/app-update.yml"
}
