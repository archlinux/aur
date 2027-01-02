# Maintainer: Yulliil <yulliil@qq.com>
# Contributor: Echoes Amairo <wrdu678@outlook.com>

pkgname=qs-rs-bin
pkgver=0.1.25
pkgrel=1
pkgdesc="Quickshell rewritten in Rust (prebuilt x86_64 bundle with self-contained Qt)"
arch=('x86_64')
url="https://github.com/snowarch/qs-rs"
license=('LGPL-3.0-only' 'GPL-3.0-only')
depends=(
  'brotli'
  'bzip2'
  'dbus'
  'fontconfig'
  'freetype2'
  'glib2'
  'glibc'
  'krb5'
  'libdrm'
  'libgcc'
  'libglvnd'
  'libpipewire'
  'libpulse'
  'libstdc++'
  'libva'
  'libx11'
  'libxext'
  'libxkbcommon'
  'libxrandr'
  'mesa' # dlopened EGL/DRI driver required by Wayland GL backend (listed in upstream SOURCES)
  'pam'
  'wayland'
  'zlib'
  'zstd'
)
optdepends=(
  'bluez: Bluetooth service integration'
  'networkmanager: Networking service integration'
  'pipewire: Audio service integration'
  'polkit: Authentication agent support'
  'upower: Battery and power profile integration'
)
provides=('qs-rs')
conflicts=('qs-rs')
options=('!strip' '!debug')
source_x86_64=(
  "${pkgname}-${pkgver}-${CARCH}.tar.gz::https://github.com/snowarch/qs-rs/releases/download/v${pkgver}/qs-rs-${pkgver}-${CARCH}.tar.gz"
)
sha256sums_x86_64=(
  '0aa61dc6468ce3d546b95a53fcb83aae85cea5a69d49d30f43a1f7405b173257'
)

package() {
  local bundle="${srcdir}/qs-rs-${pkgver}-${CARCH}"

  [[ -x "${bundle}/bin/qs" ]] || { echo "error: missing executable bin/qs in bundle" >&2; return 1; }
  [[ -f "${bundle}/bin/qt.conf" ]] || { echo "error: missing bin/qt.conf in bundle" >&2; return 1; }
  [[ -d "${bundle}/lib" ]] || { echo "error: missing lib/ directory in bundle" >&2; return 1; }
  [[ -d "${bundle}/plugins" ]] || { echo "error: missing plugins/ directory in bundle" >&2; return 1; }
  [[ -d "${bundle}/qml" ]] || { echo "error: missing qml/ directory in bundle" >&2; return 1; }

  install -d "${pkgdir}/opt/qs-rs"
  cp -a --no-preserve=ownership "${bundle}/." "${pkgdir}/opt/qs-rs/"
  chmod 0755 "${pkgdir}/opt/qs-rs/bin/qs"

  install -d "${pkgdir}/usr/bin"
  install -m755 /dev/stdin "${pkgdir}/usr/bin/qs-rs" <<'EOF'
#!/bin/sh
exec /opt/qs-rs/bin/qs "$@"
EOF

  install -d "${pkgdir}/usr/share/licenses/${pkgname}"
  if [[ -f "${bundle}/SOURCES" ]]; then
    cp -a --no-preserve=ownership "${bundle}/SOURCES" "${pkgdir}/usr/share/licenses/${pkgname}/"
  fi
  if [[ -d "${bundle}/share/licenses" ]]; then
    cp -a --no-preserve=ownership "${bundle}/share/licenses/." "${pkgdir}/usr/share/licenses/${pkgname}/"
  fi
}
