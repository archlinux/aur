# Maintainer: Marcel W. Wysocki <maci.stgn@gmail.com>
pkgname=tmog-bin
pkgver=1.1.1
pkgrel=3
pkgdesc="Task Manager TMOG, a native system monitor and task manager (precompiled binary)"
arch=('x86_64' 'aarch64')
url="https://tmog.org"
license=('LicenseRef-proprietary')
depends=(
  'libgcc'
  'libstdc++'
  'qt6-base'
  'qt6-svg'
)
optdepends=(
  'systemd-libs: sd-bus for logind sessions and systemd services pages (or elogind/basu)'
)
provides=('tmog-task-manager')
conflicts=('tmog-task-manager')
source_x86_64=("https://tmog.org/rtm/downloads/TaskManagerOG-${pkgver}-linux-x86_64.tar.gz")
sha256sums_x86_64=('38480031482ca1ca9d98953bcccad64de547b8adc4bc4bb679cb71767db9c1b0')
source_aarch64=("https://tmog.org/rtm/downloads/TaskManagerOG-${pkgver}-linux-aarch64.tar.gz")
sha256sums_aarch64=('9a789694f3ec3b6c1aeda60f3f0e516913666bf8148595a2d86ee5d047665b08')
options=('!strip')

package() {
  cd "TaskManagerOG-${pkgver}-linux-${CARCH}"

  install -Dm755 bin/tmog-task-manager "${pkgdir}/usr/bin/tmog-task-manager"

  install -Dm644 share/applications/com.tmog.taskmanager.desktop \
    "${pkgdir}/usr/share/applications/com.tmog.taskmanager.desktop"
  install -Dm644 share/metainfo/com.tmog.taskmanager.metainfo.xml \
    "${pkgdir}/usr/share/metainfo/com.tmog.taskmanager.metainfo.xml"

  for _size in 32x32 48x48 64x64 128x128 256x256 512x512; do
    install -Dm644 "share/icons/hicolor/${_size}/apps/tmog-task-manager.png" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}/apps/tmog-task-manager.png"
  done

  install -Dm644 share/pixmaps/tmog-task-manager.png \
    "${pkgdir}/usr/share/pixmaps/tmog-task-manager.png"

  install -Dm644 share/man/man1/tmog-task-manager.1.gz \
    "${pkgdir}/usr/share/man/man1/tmog-task-manager.1.gz"

  install -Dm644 share/doc/tmog/LICENSE.txt \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 share/doc/tmog/THIRD_PARTY_NOTICES.md \
    "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_NOTICES.md"
  install -Dm644 share/doc/tmog/Fluent-System-Icons-LICENSE.txt \
    "${pkgdir}/usr/share/licenses/${pkgname}/Fluent-System-Icons-LICENSE.txt"
  install -Dm644 share/doc/tmog/Michroma-OFL.txt \
    "${pkgdir}/usr/share/licenses/${pkgname}/Michroma-OFL.txt"
  install -Dm644 share/doc/tmog/Selawik-OFL.txt \
    "${pkgdir}/usr/share/licenses/${pkgname}/Selawik-OFL.txt"
  install -Dm644 share/doc/tmog/libwebm-LICENSE.txt \
    "${pkgdir}/usr/share/licenses/${pkgname}/libwebm-LICENSE.txt"
  install -Dm644 share/doc/tmog/libwebm-PATENTS.txt \
    "${pkgdir}/usr/share/licenses/${pkgname}/libwebm-PATENTS.txt"

  install -Dm644 share/doc/taskmanagerog/copyright \
    "${pkgdir}/usr/share/licenses/${pkgname}/copyright"
}
