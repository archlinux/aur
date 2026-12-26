# Maintainer: Hai Zhang <dreaming.in.code.zh@gmail.com>

# Taken from android-studio

_pkgname=android-studio
pkgname="${_pkgname}-dummy"
pkgver=2026.2.3.7
pkgrel=1
_pkgdesc='The official Android IDE'
pkgdesc="${_pkgdesc}, dummy package"
arch=('i686' 'x86_64')
url='https://developer.android.com/'
license=('APACHE')
depends=('alsa-lib' 'fontconfig' 'freetype2' 'libxrender' 'libxtst' 'which')
optdepends=('gtk2: GTK+ look and feel'
            'libbsd: emulator support'
            'libgl: emulator support'
            'libxkbcommon: Wayland support for the bundled runtime'
            'libxkbfile: emulator support'
            'ncurses5-compat-libs: native debugger support'
            'vulkan-icd-loader: Vulkan acceleration for Gemini local models')
makedepends=('unzip')
provides=("${_pkgname}")
conflicts=("${_pkgname}" "${_pkgname}-beta" "${_pkgname}-canary" "${_pkgname}-dev")
install="${pkgname}.install"
source=("${_pkgname}.desktop::https://aur.archlinux.org/cgit/aur.git/plain/${_pkgname}.desktop?h=${_pkgname}")
sha256sums=('2761ed0a1617cff9276cd320aa6b6c40bf3758e932b3e1ea7ef96c294dae9fc1')

if [ "$CARCH" = "i686" ]; then
    depends+=('java-environment')
fi

prepare() {
  # Extract the application icon
  msg "Please extract Android Studio to /opt/${_pkgname}/ before building this package"
  unzip -qo "/opt/${_pkgname}/lib/resources.jar" 'artwork/androidstudio-small.svg'
}

package() {
  install -d "${pkgdir}/usr/bin/"
  ln -s '/opt/android-studio/bin/studio' "${pkgdir}/usr/bin/android-studio"
  install -Dm644 'artwork/androidstudio-small.svg' "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${_pkgname}.svg"
  install -Dm644 "${_pkgname}.desktop" "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
}
