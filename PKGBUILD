# Maintainer: AzPepoze

pkgname=linux-wallpaperengine-gui-git
_pkgname=linux-wallpaperengine-gui
pkgver=0.7.0.r0.g0000000
pkgrel=1
pkgdesc="Manage animated wallpapers with linux-wallpaperengine, latest git (pls pick the azpepoze one 🥺)"
arch=('x86_64')
url="https://github.com/AzPepoze/linux-wallpaperengine-gui"
license=('GPL-3.0-only')
depends=(
  'qt6-base'
  'qt6-declarative'
  'qt6-svg'
  'qt6-wayland'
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
makedepends=(
  'clang'
  'lld'
  'git'
  'go'
  'xmake'
  'qt6-base'
  'qt6-declarative'
  'gtk3'
  'libayatana-appindicator'
  'pkgconf'
)
provides=('linux-wallpaperengine-gui')
conflicts=('linux-wallpaperengine-gui' 'linux-wallpaperengine-gui-bin')
options=('!strip' '!debug')
source=("${_pkgname}::git+${url}.git")
sha256sums=('SKIP')

# ============================
# Version
# ============================
pkgver() {
    cd "${srcdir}/${_pkgname}"
    local described
    if described="$(git describe --long --tags --match 'v[0-9]*' --abbrev=7 2>/dev/null)"; then
        sed -E -e 's/^v//' -e 's/-([0-9]+)-g/.r\1.g/' <<< "${described}"
    else
        printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
    fi
}

# ============================
# Build
# ============================
build() {
    bash "${srcdir}/${_pkgname}/packaging/arch/steps.sh" build "${srcdir}/${_pkgname}"
}

# ============================
# Package
# ============================
package() {
    bash "${srcdir}/${_pkgname}/packaging/arch/steps.sh" package "${srcdir}/${_pkgname}" "${pkgdir}"
}
