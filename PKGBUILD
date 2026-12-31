# Maintainer: Victor Rodriguez <vicrodh@users.noreply.github.com>
pkgname=chilpa-bin
pkgver=0.1.7
pkgrel=1
pkgdesc='Native music player with local libraries and extensible sources'
arch=('x86_64' 'aarch64')
url='https://chilpa.app'
license=('MIT' 'Apache-2.0' 'BSD-2-Clause' 'ISC' 'OFL-1.1')
depends=(
  'alsa-lib'
  'bubblewrap'
  'dbus'
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libpipewire'
  'libpulse'
  'libstdc++'
  'openssl'
  'qt6-base'
  'qt6-declarative'
  'qt6-svg'
  'qt6-wayland'
  'sqlite'
)
optdepends=('libva: video covers in the immersive view')
provides=('chilpa')
conflicts=('chilpa')
options=('!strip' '!debug')
source_x86_64=("https://github.com/vicrodh/chilpa/releases/download/v${pkgver}/chilpa-${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("https://github.com/vicrodh/chilpa/releases/download/v${pkgver}/chilpa-${pkgver}-linux-aarch64.tar.gz")
sha256sums_x86_64=('064d563b176f27f3380f7c261004191208ee68e33fe3300153add3365ee04fcc')
sha256sums_aarch64=('971a80c56521511e2ca0f734c4f127ed05ee3d22c8bebfd6f6bd4306e79ad3d6')

package() {
  cd "chilpa-${pkgver}"
  install -Dm755 chilpa-qt "${pkgdir}/usr/bin/chilpa-qt"
  if [[ -e chilpa-cover-film ]]; then
    install -Dm755 chilpa-cover-film "${pkgdir}/usr/bin/chilpa-cover-film"
  fi
  install -Dm644 app.chilpa.Chilpa.desktop "${pkgdir}/usr/share/applications/app.chilpa.Chilpa.desktop"
  install -Dm644 icons/hicolor/512x512/apps/app.chilpa.Chilpa.png \
    "${pkgdir}/usr/share/icons/hicolor/512x512/apps/app.chilpa.Chilpa.png"
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" LICENSE licenses/*
}
