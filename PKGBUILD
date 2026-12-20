# Maintainer: cosct
# AUR source package: build only the native GPUI GUI and the original CLI.
# Release automation fills pkgver/checksum and regenerates .SRCINFO.
pkgname=pdf-compressor
pkgver=1.0.0
pkgrel=1
pkgdesc='Local-first native GPUI PDF compressor with a shared Rust engine and headless CLI'
arch=('x86_64')
url='https://github.com/cosct/pdf-compressor'
license=('MIT' 'Apache-2.0' 'ISC' 'Zlib' 'BSD' 'custom:IJG')
# The workspace supplies ThinLTO; distro C LTO breaks vendored zlib-ng links.
options=(!lto)
depends=(
  'glibc'
  'gcc-libs'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'wayland'
  'fontconfig'
  'freetype2'
  'vulkan-icd-loader'
  'libglvnd'
  'hicolor-icon-theme'
)
optdepends=(
  'libnotify: desktop notifications for the right-click quick-compress mode'
  'xdg-desktop-portal: native file dialogs and desktop integration'
  'vulkan-driver: GPU rendering with the Vulkan backend'
  'ttf-dejavu: fallback fonts'
)
makedepends=(
  'cargo'
  'pkgconf'
  'python'
  # pdf-core enables libz-ng-sys by default; its build script needs CMake.
  'cmake'
)
provides=('pdf-compressor')
conflicts=('pdf-compressor-bin')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
# Template placeholder only; release automation must replace this checksum.
sha256sums=('55bc6f68c0814a0428ba4699aaa72aeade86a200ebe1adde00ab92aa8bdfe479')

build() {
  cd "${pkgname}-${pkgver}"
  python3 -I -c 'import json, sys; version = json.load(open("package.json"))["version"]; assert version == sys.argv[1], "release version mismatch"' "$pkgver"
  # Same engine feature set as the native release bundles. OpenJPEG/lcms2
  # are vendored and statically linked; retain the existing CLI/config format.
  cargo build --release --locked -p pdf-compressor-gui --bin pdf-compressor --features jpx,cmyk-cms
  cargo build --release --locked -p pdf-core --bin pdf-compressor-cli --features jpx,cmyk-cms
}

package() {
  cd "${pkgname}-${pkgver}"
  local _target
  _target=$(cargo metadata --format-version 1 --no-deps --locked --offline | python3 -I -c '
import json, sys
metadata = json.load(sys.stdin)
gui = [p for p in metadata["packages"] if p["name"] == "pdf-compressor-gui"]
assert len(gui) == 1 and gui[0]["version"] == sys.argv[1], "GPUI release version mismatch"
print(metadata["target_directory"])
' "$pkgver")

  install -Dm755 "${_target}/release/pdf-compressor" "${pkgdir}/usr/bin/pdf-compressor"
  install -Dm755 "${_target}/release/pdf-compressor-cli" "${pkgdir}/usr/bin/pdf-compressor-cli"
  install -Dm644 packaging/icons/128x128@2x.png "${pkgdir}/usr/share/icons/hicolor/256x256/apps/pdf-compressor.png"
  install -Dm644 packaging/icons/128x128.png "${pkgdir}/usr/share/icons/hicolor/128x128/apps/pdf-compressor.png"
  install -Dm644 packaging/icons/32x32.png "${pkgdir}/usr/share/icons/hicolor/32x32/apps/pdf-compressor.png"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 README.zh-CN.md "${pkgdir}/usr/share/doc/${pkgname}/README.zh-CN.md"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 packaging/licenses/LICENSE-APACHE.txt "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE.txt"
  install -Dm644 packaging/licenses/LICENSE-LUCIDE.txt "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-LUCIDE.txt"
  install -Dm644 THIRD-PARTY-NOTICES.md "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES.md"
  install -Dm644 packaging/pdf-compressor.desktop "${pkgdir}/usr/share/applications/pdf-compressor.desktop"
  install -Dm644 packaging/servicemenus/pdf-compressor.desktop "${pkgdir}/usr/share/kio/servicemenus/pdf-compressor.desktop"

  # Ship the complete per-user installer too; package() never installs into
  # a real user's Nautilus/Nemo Scripts directory.
  install -dm755 "${pkgdir}/usr/share/${pkgname}/nautilus"
  local _script
  for _script in packaging/nautilus/compress-*.sh packaging/nautilus/install.sh; do
    install -m755 "${_script}" "${pkgdir}/usr/share/${pkgname}/nautilus/"
  done
}
