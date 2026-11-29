# Maintainer: Aidan Heeney <ieatfood314 at users.noreply.github.com>
pkgname=doppler-git
pkgver=1.0.39.r0.g3d6c3a7
pkgrel=1
pkgdesc='Two synchronized shuffle playlists for desktop and phone'
arch=('any')
url='https://github.com/ieatfood314/doppler'
license=('MIT' 'OFL-1.1')
depends=('python' 'mpv' 'hicolor-icon-theme')
makedepends=('git')
optdepends=(
  'python-mutagen: audio metadata support for the hub'
  'ffmpeg: cover thumbnails and fallback audio metadata support'
  'qt6-declarative: desktop window'
  'python-dbus: media keys and tray icon'
  'python-gobject: media keys and tray icon'
  'libayatana-appindicator: tray icon'
)
provides=("doppler=${pkgver}")
conflicts=('doppler')
source=('doppler::git+https://github.com/ieatfood314/doppler.git')
sha256sums=('SKIP')

pkgver() {
  cd doppler
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

check() {
  cd doppler
  python -m unittest discover -s tests -q
}

package() {
  cd doppler

  install -Dm755 bin/doppler "${pkgdir}/usr/lib/doppler/bin/doppler"
  install -Dm644 doppler/*.py -t "${pkgdir}/usr/lib/doppler/doppler/"
  install -Dm644 desktop/Main.qml -t "${pkgdir}/usr/lib/doppler/desktop/"
  install -Dm644 desktop/fonts/* -t "${pkgdir}/usr/lib/doppler/desktop/fonts/"

  install -d "${pkgdir}/usr/bin"
  ln -s ../lib/doppler/bin/doppler "${pkgdir}/usr/bin/doppler"

  sed 's|@APP@|/usr/lib/doppler|g' systemd/doppler.service > doppler.service
  install -Dm644 doppler.service "${pkgdir}/usr/lib/systemd/user/doppler.service"
  sed 's|@BIN@|/usr/bin/doppler|g' desktop/doppler.desktop > doppler.desktop
  install -Dm644 doppler.desktop "${pkgdir}/usr/share/applications/doppler.desktop"
  install -Dm644 desktop/doppler.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/doppler.svg"

  install -Dm644 README.md "${pkgdir}/usr/share/doc/doppler/README.md"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 desktop/fonts/OFL.txt "${pkgdir}/usr/share/licenses/${pkgname}/OFL.txt"
}
