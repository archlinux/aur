# Maintainer: Nasir A. <112448715+NasirA1991@users.noreply.github.com>
#
# Prebuilt release bundle from malek-attia/Val-Linux. PKGBUILD, pkgver and
# sha256sums are updated and published to the AUR by
# .github/workflows/aur-update.yml.

pkgname=val-linux-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="ValEngine on Linux via Wine, DXVK and on-demand RMAN FUSE (prebuilt)"
arch=('x86_64')
url="https://github.com/malek-attia/Val-Linux"
license=('GPL-3.0-or-later')
depends=(
  'python'          # CLI and data pipeline
  'wine'            # runs the upstream Windows ValEngine.exe; wine-staging provides wine too
  'dxvk-bin'        # /usr/share/dxvk/x64 d3d11.dll + dxgi.dll staged into the Wine prefix
  'fuse3'           # fusermount3 for the on-demand RMAN FUSE filesystem
  'vulkan-tools'    # vulkaninfo, required by the verify/graphics probes
  'git'             # fetches the extractor sources and asset configs
  'gcc'             # c++ is a hard requirement of the setup pipeline
  'ca-certificates' # TLS downloads (engine, mappings, .NET SDK)
  'zstd'            # libzstd for RMAN chunk decompression
  'icu' 'krb5' 'libunwind' 'openssl-3' 'zlib' # .NET 10 runtime dependencies
)
optdepends=(
  'dotnet-sdk-10.0: use the system .NET 10 SDK instead of downloading one'
  'mingw-w64-gcc: rebuild the Windows bridge and helper executables from source'
)
provides=('val-linux')
conflicts=('val-linux')
# The bundle is prebuilt: keep its binaries byte-for-byte (no strip/debug split).
options=('!strip' '!debug')
source=("val-linux-$pkgver-linux-x86_64.tar.gz::$url/releases/download/v$pkgver/val-linux-$pkgver-linux-x86_64.tar.gz")
sha256sums=('42df7cc46994dd09938428ae86b9b615f2390eff3fbace05e4de8e0588f0b2e6')

package() {
  cd "${srcdir}/val-linux-${pkgver}"

  # App tree; the CLI resolves tools/, bin/ and assets/ relative to itself.
  install -d "${pkgdir}/usr/share/val-linux"
  cp -a --no-preserve=ownership \
    VERSION LICENSE README.md .env.example tools bin assets \
    "${pkgdir}/usr/share/val-linux/"

  # Same launcher layout as the upstream .deb.
  install -d "${pkgdir}/usr/bin"
  printf '#!/bin/sh\nexec python3 /usr/share/val-linux/tools/val_linux_cli.py "$@"\n' \
    > "${pkgdir}/usr/bin/val-linux"
  chmod 0755 "${pkgdir}/usr/bin/val-linux"

  install -Dm644 val-linux.desktop \
    "${pkgdir}/usr/share/applications/val-linux.desktop"
  install -Dm644 assets/logo.png \
    "${pkgdir}/usr/share/icons/hicolor/512x512/apps/val-linux.png"
  install -Dm644 assets/logo.svg \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/val-linux.svg"

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/val-linux/LICENSE"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/val-linux/README.md"
}
