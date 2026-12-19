# Maintainer: sphekes <sphekes@qq.com>

pkgname=token-monitor-appimage
pkgver=0.109.0
pkgrel=2
pkgdesc='Real-time token, cost, and AI limits widget for AI coding tools (AppImage)'
arch=('x86_64')
url='https://github.com/Javis603/token-monitor'
license=('MIT')
depends=(
  'alsa-lib' 'at-spi2-core' 'bash' 'cairo' 'dbus' 'expat' 'fuse2' 'glib2'
  'glibc' 'gtk3' 'hicolor-icon-theme' 'libcups' 'libgcc' 'libstdc++' 'libx11'
  'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon'
  'libxrandr' 'mesa' 'nspr' 'nss' 'pango' 'systemd-libs' 'util-linux'
)
makedepends=('asar' 'imagemagick' 'squashfs-tools')
checkdepends=('desktop-file-utils')
optdepends=('libsecret: desktop keyring support'
            'xdg-utils: opening external URLs and files')
provides=("token-monitor=${pkgver}")
conflicts=('token-monitor' 'token-monitor-bin' 'token-monitor-git')
options=('!strip' '!debug')

_appimage=Token-Monitor-${pkgver}.AppImage
_license=token-monitor-${pkgver}-LICENSE
_icon=usr/share/icons/hicolor/1024x1024/apps/token-monitor.png
_icon_sizes=(48 256)
source=(
  'token-monitor'
  'package-managed-updates.patch'
  "${url}/releases/download/v${pkgver}/${_appimage}"
  "${_license}::https://raw.githubusercontent.com/Javis603/token-monitor/v${pkgver}/LICENSE"
)
noextract=("${_appimage}")
sha256sums=('ed94e79b7cd11f37c009a7725088f9c6fdbad7b1386e52965707befbd619aabf'
            'ca66b161bd2a769b6dc6f29da3ac42e28362f555f586bb49b2e128f886e53176'
            '5bf955bf29afe396b60df8ce4e64b6b7fbb96344744bbebec73cbda206c1401f'
            '250136de456c31d659e54c1804c43a27dadad175336b67226e9509d6310f923c')

prepare() {
  local offset signature update_info
  chmod +x "${_appimage}"
  signature=$("./${_appimage}" --appimage-signature)
  update_info=$("./${_appimage}" --appimage-updateinformation)
  if [[ -n ${signature} || -n ${update_info} ]]; then
    printf '%s\n' 'Review upstream AppImage signature and update metadata before repacking.' >&2
    return 1
  fi

  offset=$("./${_appimage}" --appimage-offset)
  head -c "${offset}" "${_appimage}" > appimage-runtime
  rm -rf -- squashfs-root app
  unsquashfs -no-progress -offset "${offset}" "${_appimage}" >/dev/null
  asar extract squashfs-root/resources/app.asar app
  patch --batch --forward --fuzz=0 -p1 -d app -i "${srcdir}/package-managed-updates.patch"

  sed -e 's/^Exec=.*/Exec=token-monitor %U/' \
      -e 's/^StartupWMClass=.*/StartupWMClass=token-monitor/' \
      -e '/^X-AppImage-Version=/d' \
      squashfs-root/token-monitor.desktop > token-monitor.desktop
}

build() {
  local size
  for size in "${_icon_sizes[@]}"; do
    magick "squashfs-root/${_icon}" -resize "${size}x${size}" -strip "token-monitor-${size}.png"
  done

  rm -rf -- patched.asar.unpacked
  asar pack app patched.asar --unpack-dir 'node_modules/{@koromix,@tokscale,tokscale}'

  # Keep the original native modules, with the same files marked unpacked in ASAR.
  diff -qr squashfs-root/resources/app.asar.unpacked patched.asar.unpacked
  install -m644 patched.asar squashfs-root/resources/app.asar

  mksquashfs squashfs-root appimage.squashfs -noappend -all-root -no-fragments -no-xattrs -no-progress
  cat appimage-runtime appimage.squashfs > token-monitor.AppImage
}

check() {
  desktop-file-validate token-monitor.desktop
  node <<'JS'
const assert = require('node:assert/strict');
const {
  appUpdateInstallSupport,
  deriveAppUpdateAvailability,
  shouldDownloadAutomaticAppUpdate,
} = require('./app/src/shared/appUpdater.js');

const installSupport = appUpdateInstallSupport({
  isPackaged: true,
  platform: 'linux',
  env: { APPIMAGE: '/opt/token-monitor-appimage/token-monitor.AppImage' },
});
const latest = { version: '2.0.0' };
const availability = deriveAppUpdateAvailability({ currentVersion: '1.0.0', latest });

assert.equal(installSupport.supported, false);
assert.equal(availability.showUpdateNotice, true);
assert.equal(shouldDownloadAutomaticAppUpdate({
  automaticAppUpdates: true,
  updateState: { ...availability, latest, installSupported: installSupport.supported },
}), false);
JS
}

package() {
  install -Dm755 token-monitor.AppImage "${pkgdir}/opt/${pkgname}/token-monitor.AppImage"
  install -Dm755 token-monitor "${pkgdir}/usr/bin/token-monitor"
  install -Dm644 token-monitor.desktop "${pkgdir}/usr/share/applications/token-monitor.desktop"

  local size
  for size in "${_icon_sizes[@]}"; do
    install -Dm644 "token-monitor-${size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/token-monitor.png"
  done
  install -Dm644 "squashfs-root/${_icon}" \
    "${pkgdir}/usr/share/icons/hicolor/512x512@2/apps/token-monitor.png"

  install -Dm644 "${_license}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -m644 squashfs-root/LICENSE.electron.txt squashfs-root/LICENSES.chromium.html \
    "${pkgdir}/usr/share/licenses/${pkgname}/"
}
