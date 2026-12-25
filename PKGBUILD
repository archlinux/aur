# Maintainer: AzPepoze

pkgname=linux-wallpaperengine-gui-bin
pkgver=0.7.2
pkgrel=1
pkgdesc="Manage animated wallpapers with linux-wallpaperengine (pls pick the azpepoze one 🥺)"
arch=('x86_64')
url="https://github.com/AzPepoze/linux-wallpaperengine-gui"
license=('GPL-3.0-only')
_appid=io.github.AzPepoze.linux-wallpaperengine-gui
depends=(
  'libayatana-appindicator'
  'gtk3'
  'xorg-xrandr'
)
optdepends=(
  'linux-wallpaperengine: draws the wallpapers (AUR)'
  'xorg-xprop: pause the wallpaper when a full-screen app is open'
  'libnotify: desktop notifications'
  'psmisc: clean up stuck wallpaper processes (killall)'
  'zenity: pop-up questions'
  'kdialog: pop-up questions (KDE)'
  'xdg-utils: open the config file in your editor'
)
provides=('linux-wallpaperengine-gui')
conflicts=('linux-wallpaperengine-gui' 'linux-wallpaperengine-gui-git')
options=('!strip' '!debug')
source=("linux-wallpaperengine-gui-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/linux-wallpaperengine-gui-x86_64.tar.gz")
sha256sums=('43ff27fd1a8886e16fb76309275dc595fb9246c5dd2a850952fda63f60e401d8')

# ============================
# Package
# ============================
package() {
    local appdir="${srcdir}/linux-wallpaperengine-gui"
    install -dm755 "${pkgdir}/opt"
    cp -a "${appdir}" "${pkgdir}/opt/linux-wallpaperengine-gui"
    # AppRun finds its folder from $0 without resolving links, so a symlink to it breaks; call it by full path.
    install -dm755 "${pkgdir}/usr/bin"
    printf '#!/bin/sh\nexec /opt/linux-wallpaperengine-gui/AppRun "$@"\n' > "${pkgdir}/usr/bin/linux-wallpaperengine-gui"
    chmod 755 "${pkgdir}/usr/bin/linux-wallpaperengine-gui"
    install -Dm644 "${appdir}/${_appid}.desktop" "${pkgdir}/usr/share/applications/${_appid}.desktop"
    install -Dm644 "${appdir}/${_appid}.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${_appid}.png"
}
