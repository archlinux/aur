# Maintainer: Your Name <you@example.com>
# Contributor: ArcaneNibble <https://github.com/ArcaneNibble>

pkgname=awawausb-server-bin
pkgver=0.2
pkgrel=1
pkgdesc='WebUSB native-messaging host for Firefox'
arch=('x86_64' 'aarch64')
url='https://github.com/ArcaneNibble/awawausb'
license=(0BSD)
# Linux release binaries are statically linked (musl); udev hotplug support
# needs systemd-udev, which is part of the base install.
depends=()
options=('!strip' '!debug')
install=awawausb-server-bin.install
# Release assets: musl-static binaries for x86_64/aarch64 (plus Windows/macOS
# variants) and a user-level install.sh, which this package bypasses in favour
# of pacman-managed paths. Note upstream tags releases with a 'v' prefix.
source=("${pkgname}-${pkgver}.zip::https://github.com/ArcaneNibble/awawausb/releases/download/v${pkgver}/awawausb-native-stub-dist.zip"
        "LICENSE::https://raw.githubusercontent.com/ArcaneNibble/awawausb/v${pkgver}/LICENSE")
sha256sums=('c21d09537eba3fc4a2437ce8ae08b183d7d5d3dc3ed22882fbbb3f99fdfdd75c'
            'f40316e9024f9bfb3f03bf39673e81cb77861aa998b45b109407ede67735515d')

package() {
  local _blearch
  case "$CARCH" in
    x86_64)  _blearch=x86_64 ;;
    aarch64) _blearch=aarch64 ;;
    *) return 1 ;;
  esac

  # Host binary (native messaging, spawned by Firefox on demand)
  install -Dm755 "${srcdir}/awawausb-native-stub/awawausb-native-stub-linux-${_blearch}" \
    "${pkgdir}/usr/lib/${pkgname}/awawausb-native-stub"

  # Firefox native messaging manifest (system-wide location on Arch)
  install -d "${pkgdir}/usr/lib/mozilla/native-messaging-hosts"
  cat > "${pkgdir}/usr/lib/mozilla/native-messaging-hosts/awawausb_native_stub.json" <<EOF
{
  "name": "awawausb_native_stub",
  "description": "Allows WebUSB extension to access USB devices",
  "path": "/usr/lib/${pkgname}/awawausb-native-stub",
  "type": "stdio",
  "allowed_extensions": ["awawausb@arcanenibble.com"]
}
EOF

  install -Dm644 "${srcdir}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
