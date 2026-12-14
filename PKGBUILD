# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>
# Unofficial package of GapGPT desktop (with the bundled GapCode agent)
# GapGPT all rights reserved ©

pkgname=gapgpt-desktop-bin
pkgver=1.3.36
pkgrel=1
pkgdesc="GapGPT desktop AI workspace with a local GapCode agent server (unofficial package)"
arch=('x86_64' 'aarch64')
url="https://gapgpt.app"
# The app is proprietary (metainfo: LicenseRef-proprietary); Electron is MIT.
license=('LicenseRef-gapgpt' 'MIT')
# Direct ELF dependencies of the Electron binary and the bundled node, plus
# bubblewrap (GapCode sandboxes the commands it runs) and libsecret
# (Electron safeStorage).
depends=(
  'alsa-lib' 'at-spi2-core' 'bubblewrap' 'cairo' 'dbus' 'expat' 'glib2' 'glibc'
  'gtk3' 'libcups' 'libgcc' 'libsecret' 'libstdc++' 'libx11' 'libxcb'
  'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon'
  'libxrandr' 'mesa' 'nspr' 'nss' 'pango' 'systemd-libs'
)
optdepends=(
  'python-gobject: computer use (desktop accessibility via AT-SPI)'
  'xdotool: computer use on X11'
  'libappindicator-gtk3: tray icon'
  'xdg-utils: open links in the default browser'
)
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
# Prebuilt Electron app: nothing to strip, no debug info.
options=('!strip' '!debug')
# https://gapgpt.app/releases/gapgpt-desktop.deb always points at the latest
# build, so use the versioned files listed in the updater feeds instead:
#   curl -s https://gapgpt.ir/releases/app/desktop/latest-linux.yml
#   curl -s https://gapgpt.ir/releases/app/desktop/latest-linux-arm64.yml
# Those feeds publish sha512 (base64); convert with: base64 -d | xxd -p -c64
_base=https://gapgpt.ir/releases/app/desktop
source_x86_64=("${pkgname}-${pkgver}-x86_64.deb::${_base}/linux/${pkgver}/GapGPT_${pkgver}_amd64-full.deb")
source_aarch64=("${pkgname}-${pkgver}-aarch64.deb::${_base}/linux-arm64/${pkgver}/GapGPT_${pkgver}_arm64-full.deb")
sha512sums_x86_64=('b5ef9664c4050b118b0e33fa9e627dee6762f8b6ba7ed2083c8d35e9643f581b916c2490d9a14fb43f12911d6d2bde4face6a994fe99f7597b0967d83147269c')
sha512sums_aarch64=('c08356e8f625b47589a105752871f9bff8fe43219ce1c4366ea9799d28522e1a0c8f89af9f8002223a04da377381bdfef639dedef7ab999da434c59991412f8d')
noextract=("${pkgname}-${pkgver}-x86_64.deb" "${pkgname}-${pkgver}-aarch64.deb")

package() {
  bsdtar -xOf "${pkgname}-${pkgver}-${CARCH}.deb" data.tar.gz | bsdtar -xpf - -C "$pkgdir"

  local _app=/opt/GapGPT _res=/opt/GapGPT/resources

  # The .deb ships group-writable dirs and a world-writable chrome-sandbox.
  find "$pkgdir" -type d -exec chmod 755 {} +
  chmod -R go-w "$pkgdir"
  # The vendor's postinst makes chrome-sandbox setuid root. Arch kernels allow
  # unprivileged user namespaces, which Chromium's sandbox uses instead.
  chmod 755 "$pkgdir$_app/chrome-sandbox"

  # "deb" makes electron-updater try to install updates with dpkg/apt. Without
  # it, the native updater stays off; update through pacman instead.
  rm -f "$pkgdir$_res/package-type"

  # Debian-only changelog.
  rm -rf "$pkgdir/usr/share/doc"

  install -dm755 "$pkgdir/usr/bin"
  ln -s "$_app/gapgpt" "$pkgdir/usr/bin/gapgpt"

  install -dm755 "$pkgdir/usr/share/licenses/$pkgname"
  ln -s "$_app/LICENSE.electron.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.electron.txt"
  ln -s "$_app/LICENSES.chromium.html" "$pkgdir/usr/share/licenses/$pkgname/LICENSES.chromium.html"
}
