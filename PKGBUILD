# Maintainer: Luke Bubar <luke@coldmail.xyz>

pkgname=halo3-bin
pkgver=0.11.2
pkgrel=1
pkgdesc='Native 64-bit Linux PC port of Halo 3'
arch=('x86_64')
url='https://github.com/summers-aaron/halo-3'
license=('custom')
depends=(
  'dbus'
  'freetype2'
  'glibc'
  'libx11'
  'vulkan-icd-loader'
)
optdepends=(
  'vulkan-driver: Vulkan implementation for your GPU'
  'xdg-desktop-portal: desktop-native ISO file chooser'
)
options=('!strip')
source=(
  "${pkgname}-${pkgver}-Linux-x86_64.tar.gz::https://github.com/summers-aaron/halo-3/releases/download/v${pkgver}/Halo3-v${pkgver}-Linux-x86_64.tar.gz"
  "LICENSE::https://raw.githubusercontent.com/summers-aaron/halo-3/v${pkgver}/LICENSE"
)
sha256sums=('c16ddc21eab7dc4a22c617004a1d8e085c4f431da7aeaf855bb64e120a209109'
            '371236a2046fffc45d872b81caae59b0188552ab405dae70453910756c06f809')

package() {
  # The upstream Linux tarball is an AppDir-style tree. Keep it intact in
  # /opt because AppRun locates its binaries and data relative to itself.
  install -d "$pkgdir/opt/halo3"
  tar -xzf "$srcdir/${pkgname}-${pkgver}-Linux-x86_64.tar.gz" \
    -C "$pkgdir/opt/halo3" --no-same-owner

  # Use AppRun as the stable entry point. Calling it by its real path is
  # important: it resolves the AppDir location relative to its own script.
  install -d "$pkgdir/usr/bin"
  cat > "$pkgdir/usr/bin/halo3" <<'LAUNCHER'
#!/usr/bin/env bash
exec /opt/halo3/AppRun "$@"
LAUNCHER
  chmod 0755 "$pkgdir/usr/bin/halo3"

  # Expose the bundled helper programs for users and desktop integrations.
  local tool
  for tool in halo3-launcher xiso xex2pe shaderpack extract-odst-dlc; do
    ln -s "/opt/halo3/usr/bin/$tool" "$pkgdir/usr/bin/$tool"
  done

  # Route desktop launches through AppRun as well.
  install -Dm644 "$pkgdir/opt/halo3/halo3.desktop" \
    "$pkgdir/usr/share/applications/halo3.desktop"
  sed -i 's/^Exec=halo3-launcher/Exec=halo3/' \
    "$pkgdir/usr/share/applications/halo3.desktop"

  install -Dm644 "$pkgdir/opt/halo3/halo3.svg" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/halo3.svg"
  install -Dm644 "$srcdir/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
