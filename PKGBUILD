#!/usr/bin/env bash
# shellcheck disable=SC2034
# Maintainer: Chmouel Boudjnah <chmouel@chmouel.com>
pkgname=rex-rune-bin
pkgver=0.25.1
pkgrel=1
pkgdesc='Native Linux client for existing Rex terminal servers'
arch=('x86_64' 'aarch64')
url='https://github.com/shuv1337/rex-rune'
license=('MIT')
# rex-linux-bin is this package before the rename: pacman offers the replacement on the
# next -Syu, and the old names still resolve to it for anything that asks for them.
provides=('rex-rune' 'rex-linux' "rex-linux-bin=${pkgver}")
conflicts=('rex-rune' 'rex-linux' 'rex-linux-bin')
replaces=('rex-linux-bin')
depends=('glibc>=2.39' 'gcc-libs' 'fontconfig' 'libxkbcommon' 'libxkbcommon-x11'
         'wayland' 'libx11' 'libxcb' 'libglvnd' 'vulkan-icd-loader'
         'xdg-utils' 'ca-certificates' 'hicolor-icon-theme')
# Upstream ships the binary unstripped; keep its symbols for crash reports.
options=('!strip' '!debug')

source_x86_64=(
  "rex-rune-${pkgver}-x86_64-linux-gnu.tar.gz::https://github.com/shuv1337/rex-rune/releases/download/v${pkgver}/rex-rune-${pkgver}-x86_64-linux-gnu.tar.gz"
)
sha256sums_x86_64=('56d8e1c51bf6f95b1773644823cfd7dbe76cc41361b74cae6a688e789e5087ef')

source_aarch64=(
  "rex-rune-${pkgver}-aarch64-linux-gnu.tar.gz::https://github.com/shuv1337/rex-rune/releases/download/v${pkgver}/rex-rune-${pkgver}-aarch64-linux-gnu.tar.gz"
)
sha256sums_aarch64=('2e29ffc921c0905554cf1d36f5defa099d0e29ea9aeff836cefdefd9ed8434e5')

package() {
  cd "rex-rune-${pkgver}-${CARCH}-linux-gnu"

  install -Dm755 bin/rex-rune "${pkgdir}/usr/lib/rex-rune/rex-rune"
  # Disable the built-in update check; updates flow through the AUR. There is
  # deliberately no /usr/share/rex-rune/channel marker, so the app detects an
  # unmanaged standalone binary instead of offering to self-install.
  install -dm755 "${pkgdir}/usr/bin"
  cat > "${pkgdir}/usr/bin/rex-rune" <<'EOF'
#!/bin/sh
export REX_RUNE_NO_UPDATE_CHECK=1
exec /usr/lib/rex-rune/rex-rune "$@"
EOF
  chmod 755 "${pkgdir}/usr/bin/rex-rune"
  # The old command keeps working for scripts and key bindings.
  ln -s rex-rune "${pkgdir}/usr/bin/rex-linux"

  install -Dm644 resources/dev.shuv.rex-rune.desktop \
    "${pkgdir}/usr/share/applications/dev.shuv.rex-rune.desktop"
  for size in 32 128 256; do
    install -Dm644 "resources/icons/${size}x${size}/apps/dev.shuv.rex-rune.png" \
      "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/dev.shuv.rex-rune.png"
  done

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  cp -r licenses "${pkgdir}/usr/share/licenses/${pkgname}/dependencies"
  install -Dm644 BUILD-INFO "${pkgdir}/usr/share/doc/rex-rune/BUILD-INFO"
}
