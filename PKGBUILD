pkgname=imageflow-bin
pkgver=1.2.2
pkgrel=1
pkgdesc="Photoshop-class image editor with layers, masks, PSD support and on-device AI (binary release)"
arch=('x86_64')
url="https://imageflow.dev"
license=('LicenseRef-ImageFlow')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'cairo'
  'dbus'
  'expat'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libcups'
  'libgcc'
  'libsecret'
  'libstdc++'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxkbcommon'
  'libxrandr'
  'mesa'
  'nspr'
  'nss'
  'pango'
  'systemd-libs'
)
optdepends=('xdg-utils: open links with the default desktop applications')
provides=("imageflow=${pkgver}")
conflicts=('imageflow')
options=('!debug' '!strip')
source=("https://updates.imageflow.dev/releases/${pkgver}/ImageFlow-${pkgver}-linux-amd64.deb")
sha256sums=('610bf3ce19a612c84b237a1b7b4945d29ceb6fec74f0d404806fe14c5b68e5d2')

# The main process is V8 bytecode built for the bundled Electron release,
# so the system electron packages cannot run it. Keep the upstream runtime
# and drop only the Debian integration files. Without package-type, the
# built-in updater no longer tries to install the upstream .deb.
prepare() {
  rm -rf app
  mkdir app
  bsdtar -xf data.tar.xz -C app \
    --exclude './opt/ImageFlow/resources/apparmor-profile' \
    --exclude './opt/ImageFlow/resources/package-type' \
    --exclude './usr/share/doc' \
    --exclude './usr/share/mime'
}

check() {
  local binary
  local log="${srcdir}/imageflow-ldd.log"

  while IFS= read -r -d '' binary; do
    # Native modules resolve their N-API symbols from Electron at runtime.
    if ! ldd "${binary}" > "${log}" 2>&1 || grep -q 'not found' "${log}"; then
      cat "${log}"
      return 1
    fi
  done < <(find app/opt/ImageFlow -type f \( -name imageflow -o -name '*.node' \) -print0)
}

package() {
  install -d "${pkgdir}/opt" "${pkgdir}/usr/bin"
  cp -a app/opt/ImageFlow "${pkgdir}/opt/imageflow"
  cp -a app/usr/share "${pkgdir}/usr/"
  chmod 4755 "${pkgdir}/opt/imageflow/chrome-sandbox"
  ln -s /opt/imageflow/imageflow "${pkgdir}/usr/bin/imageflow"
  sed -i 's#^Exec=/opt/ImageFlow/imageflow#Exec=imageflow#' \
    "${pkgdir}/usr/share/applications/imageflow.desktop"

  install -d "${pkgdir}/usr/share/licenses/${pkgname}"
  ln -s /opt/imageflow/LICENSE.electron.txt /opt/imageflow/LICENSES.chromium.html \
    "${pkgdir}/usr/share/licenses/${pkgname}/"
}
