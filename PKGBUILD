# Maintainer: Agapa <https://github.com/agapa-co>
# AUR package for prebuilt FolioAgent Linux x86_64 releases.
# Before pushing to AUR, run ./update_aur.sh <version> to populate the exact
# SHA-256 checksum from the GitHub Release and regenerate .SRCINFO.

pkgname=folio-agent-bin
pkgver=1.0.2
pkgrel=1
pkgdesc="Privacy-first, offline document intelligence and local AI agent"
arch=('x86_64')
url="https://github.com/agapa-co/FolioAgent"
license=('GPL-3.0-or-later')
depends=(
  'gtk3'
  'libsecret'
  'xz'
  'glib2'
  'glibc'
  'gcc-libs'
)
optdepends=(
  'vulkan-icd-loader: Vulkan GPU acceleration for local GGUF LLM inference'
  'tesseract: system Tesseract OCR engine'
)
provides=('folio-agent')
conflicts=('folio-agent' 'folio-agent-git')
# Flutter AOT (libapp.so) and prebuilt native libraries break if stripped by makepkg.
options=('!strip' '!debug')
source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/FolioAgent-v${pkgver}-linux-x64.tar.gz")
sha256sums=('caf788416f78092e805683dee810c512aa7c296926792965ad401e2a224fd5fb')

package() {
  local src_dir="${srcdir}/FolioAgent"

  # Install relocatable Flutter + embedded Rust bundle into /opt/folio-agent
  install -dm755 "${pkgdir}/opt/folio-agent"
  cp -a "${src_dir}/." "${pkgdir}/opt/folio-agent/"
  chmod 755 "${pkgdir}/opt/folio-agent/folio_agent"

  # Expose CLI and desktop launcher commands on PATH
  install -dm755 "${pkgdir}/usr/bin"
  ln -s /opt/folio-agent/folio_agent "${pkgdir}/usr/bin/folio_agent"
  ln -s /opt/folio-agent/folio_agent "${pkgdir}/usr/bin/folio-agent"

  # Desktop entry
  if [[ -f "${src_dir}/dev.agapa.folioagent.desktop" ]]; then
    install -Dm644 "${src_dir}/dev.agapa.folioagent.desktop" \
      "${pkgdir}/usr/share/applications/dev.agapa.folioagent.desktop"
    sed -i 's|^Exec=.*|Exec=/usr/bin/folio_agent %U|' \
      "${pkgdir}/usr/share/applications/dev.agapa.folioagent.desktop"
  fi

  # Application icon
  if [[ -f "${src_dir}/dev.agapa.folioagent.png" ]]; then
    install -Dm644 "${src_dir}/dev.agapa.folioagent.png" \
      "${pkgdir}/usr/share/icons/hicolor/256x256/apps/dev.agapa.folioagent.png"
  fi

  # AppStream metadata
  if [[ -f "${src_dir}/dev.agapa.folioagent.metainfo.xml" ]]; then
    install -Dm644 "${src_dir}/dev.agapa.folioagent.metainfo.xml" \
      "${pkgdir}/usr/share/metainfo/dev.agapa.folioagent.metainfo.xml"
  fi

  # License (if bundled in the release tarball)
  if [[ -f "${src_dir}/LICENSE" ]]; then
    install -Dm644 "${src_dir}/LICENSE" \
      "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  fi
}
