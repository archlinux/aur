# Maintainer: Sato Ki <satoki at em dot advant dot click>
pkgname=qfinderpro-bin
pkgver=7.14.2.1106
pkgrel=1
pkgdesc="Quickly find and easily access all of the QNAP NAS on the same LAN."
url="https://www.qnap.com/en/utilities/essentials"
arch=('x86_64')
license=('LicenseRef-QNAP')
makedepends=('patchelf')
# Not listed on purpose: mtdev, libinput, tslib and systemd-libs. Only the
# bundled linuxfb and eglfs Qt plugins need them, and those target framebuffer
# and embedded systems. The app is X11 only (the bundled Qt ships the xcb
# platform plugin but no Wayland one), so on Wayland it runs through XWayland.
# Qt5 and OpenSSL 3 are bundled as well, so they are not listed either.
depends=(
  'dbus'
  'fontconfig'
  'freetype2'
  'gcc-libs'
  'glib2'
  'glibc'
  'libglvnd'
  'libjpeg-turbo'
  'libpng'
  'libx11'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'pcre2'
  'xcb-util-image'
  'xcb-util-keysyms'
  'xcb-util-renderutil'
  'xcb-util-wm'
  'zlib'
)
source=(
  "${pkgname}-${pkgver}.deb::https://download.qnap.com/Storage/Utility/QNAPQfinderProUbuntux64-${pkgver}.deb"
  "QNAPQfinderPro.desktop.patch"
  "QfinderPro.sh.patch"
  "QfinderUpload.sh.patch"
)
sha256sums=(
  '85b46a68fab24d63c1cf94d603aa2c0ae9404356b0b6d4dd88d685d55b10a486'
  '3994451507c01136c178feabd411ea7dbb44616370a174af34931a6114dc19ee'
  'f60bbfb316b0332505219e0d0f464c7afcd98013e2d5056b5c46b2a322bc774a'
  'b2ff9607cc148a237a5942b033b540e08e94b1bce3957f633e08a43d8bf3c26a'
)

package() {
  # makepkg already unpacked the deb, which leaves data.tar.zst in ${srcdir}.
  # The upstream deb ships binaries in /usr/local/bin/QNAP and the bundled Qt5
  # in /usr/local/lib/QNAP; merge both into /opt/QNAP/QfinderPro.
  tar --no-same-owner --transform='s#usr/local/bin/QNAP#opt/QNAP#' \
                      --transform='s#usr/local/lib/QNAP#opt/QNAP#' \
      -xf "${srcdir}/data.tar.zst" -C "${pkgdir}/"

  # The bare directory entries under usr/local survive the transform.
  rm -rf "${pkgdir}/usr/local"

  patch "${pkgdir}/usr/share/applications/QNAPQfinderPro.desktop" < "${srcdir}/QNAPQfinderPro.desktop.patch"
  patch "${pkgdir}/opt/QNAP/QfinderPro/QfinderPro.sh" < "${srcdir}/QfinderPro.sh.patch"
  patch "${pkgdir}/opt/QNAP/QfinderPro/QfinderUpload.sh" < "${srcdir}/QfinderUpload.sh.patch"

  # The RUNPATHs still point at the upstream build tree (/usr/local, /opt/Qt,
  # ../../lib). Point them at the install directory instead. This replaces the
  # LD_LIBRARY_PATH export of the launchers (removed by their patches), which
  # leaked the bundled Qt and OpenSSL into the browser and other helpers.
  local _dir="${pkgdir}/opt/QNAP/QfinderPro"
  find "${_dir}" -maxdepth 1 -type f \( -name '*.so*' -o -name QfinderPro -o -name QfinderUpload \) \
      -exec patchelf --set-rpath '$ORIGIN' {} +
  find "${_dir}" -mindepth 2 -type f -name '*.so' \
      -exec patchelf --set-rpath '$ORIGIN/..' {} +

  # Dev files: static libraries and unversioned .so symlinks, no headers ship.
  find "${_dir}" -maxdepth 1 \( -name '*.a' -o -type l -name '*.so' \) -delete

  install -Dm644 "${_dir}/License/QfinderThirdPartySoftwareNotices.htm" \
      "${pkgdir}/usr/share/licenses/${pkgname}/QfinderThirdPartySoftwareNotices.htm"
}
