# Maintainer: Mimogu <https://github.com/Mimogu>
pkgname=nautix-bin
_pkgname=nautix
pkgver=0.1.10
pkgrel=1
pkgdesc="Fast, lightweight, keyboard-first native Linux GUI file manager written in Rust (prebuilt binary)"
arch=('x86_64')
url="https://github.com/Mimogu/nautix"
license=('MIT')
depends=(
  'gcc-libs'
  'glibc'
  'libglvnd'
  'libxkbcommon'
)
optdepends=(
  'wayland: native Wayland display backend (not needed on X11-only systems)'
  'libx11: native X11 display backend (not needed on Wayland-only systems)'
  'glib2: gio MIME detection, default apps, and desktop app launching'
  'udisks2: removable drive detection, mount, unmount, and safe eject'
  'xdg-desktop-portal: XDG Desktop Portal OpenFile and Trash integration'
  'ffmpegthumbnailer: fast video thumbnails'
  'ffmpeg: video thumbnail fallback, duration badges, and media metadata'
  'poppler: PDF thumbnails and multi-page PDF Quick Look'
  'librsvg: SVG thumbnail rendering'
  'ripgrep: accelerated inside-file content search'
  'wl-clipboard: Wayland clipboard integration'
  'xclip: X11 clipboard integration'
  'gvfs: FTP/FTPS/SFTP/SMB/WebDAV/MTP network & phone mounts'
  'xdg-utils: fallback file opener and MIME manager'
  'zip: create .zip archives'
  'unzip: extract and peek .zip archives'
  'zstd: .tar.zst archive compression and extraction'
  '7zip: .7z archive compression, extraction, and peek'
  'git: repository branch pill and file status badges'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source=("${_pkgname}-${pkgver}-linux-x86_64.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-linux-x86_64.tar.gz")
sha256sums=('9ae2acadff69ce8ee3c3b5d8c80b52652e402fedbcd4b3dfe6db04dba246978a')

package() {
  cd "${srcdir}/${_pkgname}-${pkgver}-linux-x86_64"
  install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 "${_pkgname}.desktop" "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
  install -Dm644 "${_pkgname}.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${_pkgname}.svg"
  install -Dm644 "io.github.mimogu.Nautix.metainfo.xml" "${pkgdir}/usr/share/metainfo/io.github.mimogu.Nautix.metainfo.xml"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
