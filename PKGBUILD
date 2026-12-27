# Maintainer: Ahryman40k
#
# Rendered by installers/aur/render.sh: 0.1.0 and 0bb16246da7bcb809188691d78bf2686adaaea0dfb2e03e95ff5217a6d83b2f2 come from
# tauri.conf.json and the .deb the release built. Edit the template in the
# repository, never the copy pushed to the AUR.
pkgname=moodlight-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='RGB lighting for Razer peripherals on Linux, over OpenRazer'
arch=('x86_64')
url='https://github.com/the-boring-code-factory/moodlight'
license=('MIT')
depends=('webkit2gtk-4.1' 'gtk3' 'libayatana-appindicator')
optdepends=(
  'openrazer-daemon: drive Razer devices (add yourself to the plugdev group)'
  'gnome-shell-extension-appindicator: the tray icon on GNOME'
)
provides=('moodlight')
conflicts=('moodlight' 'moodlight-git')
options=('!strip' '!debug')
source_x86_64=("moodlight-${pkgver}.deb::https://github.com/the-boring-code-factory/moodlight/releases/download/v${pkgver}/moodlight_${pkgver}_amd64.deb")
sha256sums_x86_64=('0bb16246da7bcb809188691d78bf2686adaaea0dfb2e03e95ff5217a6d83b2f2')

package() {
  bsdtar -xf data.tar.gz -C "${pkgdir}"
  # The bundler files the 256 px icon under 256x256@2, a size hicolor does
  # not declare; move it where icon themes look.
  local icons="${pkgdir}/usr/share/icons/hicolor"
  if [[ -d "${icons}/256x256@2" ]]; then
    mkdir -p "${icons}/256x256"
    mv "${icons}/256x256@2/apps" "${icons}/256x256/"
    rmdir "${icons}/256x256@2"
  fi
}
