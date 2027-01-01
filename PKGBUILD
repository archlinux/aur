# Maintainer: James David Clarke <james@jamesdavidclarke.com>

pkgname=pyside2-bin
pkgver=5.15.2.1
_qtver=5.15.2
# Newest Python the upstream wheels support; they crash on 3.11 and later.
_pyver=3.10
pkgrel=1
pkgdesc="Qt for Python 5: official binary wheels with bundled Qt ${_qtver} (for Python ${_pyver})"
arch=('x86_64')
url="https://wiki.qt.io/Qt_for_Python"
license=(
  'LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only'
  'GPL-3.0-only'
  'GPL-3.0-only WITH Qt-GPL-exception-1.0'
  'BSD-3-Clause'      # Chromium, PySide2 examples
  'ICU'               # bundled ICU 56
  'LGPL-2.0-or-later' # JavaScriptCore in QtScript
  'LGPL-2.1-or-later' # FFmpeg in QtWebEngine
)
depends=(
  "python${_pyver/./}"
  'alsa-lib'
  'dbus'
  'expat'
  'fontconfig'
  'freetype2'
  'glib2'
  'glibc'
  'krb5'
  'libgcc'
  'libglvnd'
  'libpulse'
  'libstdc++'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxcursor'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'libxrandr'
  'libxrender'
  'libxtst'
  'nspr'
  'nss'
  'systemd-libs'
  'wayland'
  'xcb-util'
  'xcb-util-image'
  'xcb-util-keysyms'
  'xcb-util-renderutil'
  'xcb-util-wm'
  'zlib'
)
optdepends=(
  'openssl-1.1: TLS support in QtNetwork'
  'gst-plugins-base: QtMultimedia playback and capture'
  'gst-plugins-good: QtMultimedia audio devices, cameras and WAV/MP4 files'
  'gst-plugins-bad-libs: QtMultimedia camera support'
  'gst-libav: additional QtMultimedia codecs'
  'gtk3: GTK platform theme'
  'libcups: printing support'
  'libdrm: eglfs and linuxfb platform plugins'
  'postgresql-libs: PostgreSQL driver for QtSql'
  'speech-dispatcher: QtTextToSpeech backend'
  'unixodbc: ODBC driver for QtSql'
  'xdg-utils: open URLs and files with QDesktopServices'
)
provides=(
  "pyside2=${pkgver}"
  "pyside2-tools=${pkgver}"
  "python-shiboken2=${pkgver}"
)
conflicts=('pyside2' 'pyside2-tools' 'python-shiboken2')
# The prebuilt libraries have patched RUNPATHs; leave them untouched.
options=('!strip' '!debug')
install="${pkgname}.install"
# Versions bundled in the wheel, for their license texts
_chromiumver=83.0.4103.122
_icuver=56-1
_pytag='cp35.cp36.cp37.cp38.cp39.cp310'
_pyside_whl="PySide2-${pkgver}-${_qtver}-${_pytag}-abi3-manylinux1_x86_64.whl"
_shiboken_whl="shiboken2-${pkgver}-${_qtver}-${_pytag}-abi3-manylinux1_x86_64.whl"
source=(
  "https://files.pythonhosted.org/packages/${_pytag}/P/PySide2/${_pyside_whl}"
  "https://files.pythonhosted.org/packages/${_pytag}/s/shiboken2/${_shiboken_whl}"
  "LICENSE.chromium-${_chromiumver}::https://raw.githubusercontent.com/chromium/chromium/${_chromiumver}/LICENSE"
  "LICENSE.icu-${_icuver}.html::https://raw.githubusercontent.com/unicode-org/icu/release-${_icuver}/icu4c/license.html"
)
noextract=("${_pyside_whl}" "${_shiboken_whl}")
sha256sums=('23886c6391ebd916e835fa1b5ae66938048504fd3a2934ae3189a96cd5ac0b46'
            '63debfcc531b6a2b4985aa9b71433d2ad3bac542acffc729cc0ecaa3854390c0'
            '845022e0c1db1abb41a6ba4cd3c4b674ec290f3359d9d3c78ae558d4c0ed9308'
            'a4fd81c0bb0aee44d90376562f53c62d17ce252b93190251d172ec837ee5c6c8')

package() {
  local _site="${pkgdir}/usr/lib/python${_pyver}/site-packages"
  local _whl _dist _entry _name _func

  install -dm755 "${_site}" "${pkgdir}/usr/bin"
  for _whl in "${noextract[@]}"; do
    bsdtar -xf "${srcdir}/${_whl}" -C "${_site}" --no-same-owner
  done

  # Some files in the wheels are group-writable
  chmod -R u=rwX,go=rX "${_site}"

  # Detached debug info without any matching debug package
  rm "${_site}/PySide2/Qt/libexec/QtWebEngineProcess.debug"

  # Mark as managed by pacman, so that pip refuses to modify it
  for _dist in PySide2 shiboken2; do
    rm "${_site}/${_dist}-${pkgver}.dist-info/RECORD"
    echo pacman > "${_site}/${_dist}-${pkgver}.dist-info/INSTALLER"
  done

  # Console scripts, as listed in the wheel's entry_points.txt
  for _entry in designer:designer lupdate:main rcc:rcc uic:uic; do
    _name="pyside2-${_entry%%:*}"
    _func="${_entry##*:}"
    cat > "${pkgdir}/usr/bin/${_name}" <<EOF
#!/usr/bin/python${_pyver}
import sys
from PySide2.scripts.pyside_tool import ${_func}
sys.exit(${_func}())
EOF
    chmod 755 "${pkgdir}/usr/bin/${_name}"
  done

  # Hash-based, as makepkg resets the timestamps of the sources
  "/usr/bin/python${_pyver}" -m compileall -q -o 0 -o 1 \
    --invalidation-mode checked-hash -s "${pkgdir}" -p / "${_site}"

  install -dm755 "${pkgdir}/usr/share/licenses/${pkgname}"
  ln -s "/usr/lib/python${_pyver}/site-packages/PySide2-${pkgver}.dist-info"/LICENSE.{FDL,GPL2,GPLv3,GPLv3-EXCEPT,LGPLv3} \
    "${pkgdir}/usr/share/licenses/${pkgname}/"
  install -m644 "${srcdir}/LICENSE.chromium-${_chromiumver}" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.chromium"
  install -m644 "${srcdir}/LICENSE.icu-${_icuver}.html" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.icu.html"
}

# vim:set ts=2 sw=2 et:
