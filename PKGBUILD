# Maintainer: spl1ce <spl1ceroot@gmail.com>
pkgbase=snx-rs-bin
pkgname=(snx-rs-headless-bin snx-rs-bin)
pkgver=6.9.1
pkgrel=1
pkgdesc="Rust client for Checkpoint VPN tunnels (precompiled binary with WebKit/SSO support)"
arch=('x86_64' 'aarch64')
url="https://github.com/ancwrd1/snx-rs"
license=('AGPL-3.0-only')
options=('!strip' '!debug')
source_x86_64=("snx-rs-v${pkgver}-webkit-linux-x86_64.tar.xz::${url}/releases/download/v${pkgver}/snx-rs-v${pkgver}-webkit-linux-x86_64.tar.xz")
source_aarch64=("snx-rs-v${pkgver}-webkit-linux-arm64.tar.xz::${url}/releases/download/v${pkgver}/snx-rs-v${pkgver}-webkit-linux-arm64.tar.xz")
sha256sums_x86_64=('e5fac839eba752df43a8bd0a8cfe60bd0beaccd11f5cec9a3d00a1573dba0c88')
sha256sums_aarch64=('111ebbc73a85715f90d69c053377c561151b42aba5654ef9a8ce3e800df4be14')

package_snx-rs-headless-bin() {
  depends=('glibc' 'libgcc')
  provides=('snx-rs-headless')
  conflicts=('snx-rs-headless')

  local _arch="${CARCH/aarch64/arm64}"
  cd "${srcdir}/snx-rs-v${pkgver}-webkit-linux-${_arch}"

  install -Dm0755 -t "${pkgdir}/usr/bin/" snx-rs snxctl
  install -Dm0644 -t "${pkgdir}/usr/lib/systemd/system/" snx-rs.service
}

package_snx-rs-bin() {
  depends=('snx-rs-headless-bin' 'fontconfig' 'glib2' 'glibc' 'gtk4' 'hicolor-icon-theme' 'libgcc' 'webkitgtk-6.0')
  provides=('snx-rs')
  conflicts=('snx-rs')

  local _arch="${CARCH/aarch64/arm64}"
  cd "${srcdir}/snx-rs-v${pkgver}-webkit-linux-${_arch}"

  install -Dm0755 -t "${pkgdir}/usr/bin/" snx-rs-gui
  install -Dm0644 -t "${pkgdir}/usr/share/applications/" snx-rs-gui.desktop
  install -Dm0644 -t "${pkgdir}/usr/share/icons/hicolor/symbolic/apps/" snx-rs-*-symbolic.svg
}
