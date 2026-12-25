pkgname=lightflow-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Photo correction and colour grading (binary release)"
arch=('x86_64')
url="https://lightflow.dev"
license=('LicenseRef-LightFlow')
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
  'libglvnd'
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
  'util-linux-libs'
  'vulkan-icd-loader'
)
makedepends=('patchelf')
optdepends=(
  'libayatana-appindicator: system tray integration'
  'libxss: screen saver integration on X11'
  'libxtst: input simulation on X11'
  'xdg-utils: open links with the default desktop applications'
)
provides=("lightflow=${pkgver}")
conflicts=('lightflow')
options=('!debug' '!strip')
source=("https://updates.lightflow.dev/releases/${pkgver}/LightFlow-${pkgver}-linux-amd64.deb")
sha256sums=('1acca39b8c35804ec1950cbdca1dd10913cbb3f9737b32a4dddf9fc5f9f9c2fb')

prepare() {
  local app=app/opt/LightFlow
  local native="${app}/resources/app.asar.unpacked/dist/native/linux-x64"

  # Omit the Debian updater's package marker and update feed.
  rm -rf app
  mkdir app
  bsdtar -xf data.tar.xz -C app \
    --exclude './opt/LightFlow/resources/apparmor-profile' \
    --exclude './opt/LightFlow/resources/package-type' \
    --exclude './opt/LightFlow/resources/app-update.yml' \
    --exclude './opt/LightFlow/libvulkan.so.1' \
    --exclude './usr/share/doc' \
    --exclude './usr/share/mime'

  # LightFlow ships V8 bytecode for its Electron build and a native module
  # linked to its own Dawn build. Load their private libraries directly.
  patchelf --remove-rpath --replace-needed libffmpeg.so '$ORIGIN/libffmpeg.so' "${app}/lightflow"
  patchelf --remove-rpath --replace-needed libwebgpu_dawn.so '$ORIGIN/libwebgpu_dawn.so' \
    "${native}/lightflow_host.node"
  patchelf --remove-rpath "${app}/libffmpeg.so" "${native}/surface_bridge.node"
}

check() {
  local binary
  local log="${srcdir}/lightflow-ldd.log"

  while IFS= read -r -d '' binary; do
    # Native modules resolve their N-API symbols from Electron at runtime.
    if ! ldd "${binary}" > "${log}" 2>&1 || grep -q 'not found' "${log}"; then
      cat "${log}"
      return 1
    fi
  done < <(find app/opt/LightFlow -type f \( -name lightflow -o -name '*.node' \) -print0)
}

package() {
  install -d "${pkgdir}/opt" "${pkgdir}/usr/bin"
  cp -a app/opt/LightFlow "${pkgdir}/opt/lightflow"
  cp -a app/usr/share "${pkgdir}/usr/"
  chmod 4755 "${pkgdir}/opt/lightflow/chrome-sandbox"
  ln -s /opt/lightflow/lightflow "${pkgdir}/usr/bin/lightflow"
  sed -i 's#^Exec=/opt/LightFlow/lightflow#Exec=lightflow#' \
    "${pkgdir}/usr/share/applications/lightflow.desktop"

  install -d "${pkgdir}/usr/share/licenses/${pkgname}"
  ln -s /opt/lightflow/LICENSE.electron.txt /opt/lightflow/LICENSES.chromium.html \
    "${pkgdir}/usr/share/licenses/${pkgname}/"
}
