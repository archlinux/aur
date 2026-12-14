# Maintainer: hanami117 <140802113+hanami117 at users dot noreply dot github dot com>
#
# The AUR package `hasami-bin`: the two binaries of the release's AppImage, installed like the
# source package `hasami` (packaging/aur/PKGBUILD), with nothing built. The AppImage is built in an
# ubuntu:22.04 container (packaging/appimage/container.sh), so it needs glibc 2.35 or newer.
# Filled in at release time by the release workflow (job `pkg`), or by hand:
#   - pkgver, _build   as in packaging/aur/PKGBUILD (pkgrel back to 1)
#   - sha256sums       Hasami-<release>-x86_64.AppImage.sha256 on the release
# Then: makepkg --printsrcinfo > .SRCINFO, test, and push PKGBUILD + .SRCINFO to
# ssh://aur@aur.archlinux.org/hasami-bin.git.
#
# Only hasami and hsm are taken from the AppImage. Its own FFmpeg, libmpv, gifski and libraries
# are left out: this package uses Arch's (the binaries look for them beside themselves first,
# find nothing in /usr/bin, and use the system's). Under /usr the app counts as a package install:
# its update notice says "update it with your package manager".

pkgname=hasami-bin
_name=hasami
pkgver=0.1.0
_build=1
if ((_build > 1)); then _rel=$pkgver-$_build; else _rel=$pkgver; fi
pkgrel=1
pkgdesc='Make clips, WebMs and GIFs from any video, and convert whole videos (GPU app; prebuilt)'
arch=('x86_64')
url='https://github.com/hanami117/hasami'
license=('GPL-3.0-or-later')
# The same run-time needs as `hasami` (see its PKGBUILD for why each is listed by hand).
depends=(
  'curl'
  'ffmpeg'
  'libgcc'
  'glibc'
  'hicolor-icon-theme'
  'libx11'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'libxrandr'
  'mpv'
  'vulkan-icd-loader'
  'wayland'
)
optdepends=(
  'vulkan-driver: GPU drawing (vulkan-radeon, vulkan-intel or nvidia-utils)'
  'yt-dlp: download links'
  'gifski: best-quality GIFs'
  'xdg-utils: open links and folders'
)
provides=("$_name=$pkgver")
conflicts=("$_name")
options=('!strip' '!debug')
_appimage=Hasami-$_rel-x86_64.AppImage
source=("$_appimage::https://github.com/hanami117/hasami/releases/download/v$_rel/$_appimage")
noextract=("$_appimage")
# Keep this line alone: the release workflow rewrites exactly `sha256sums=('...')`.
sha256sums=('6b1fe8a9b7f2589a0464bf8f6ef520d42c71ee549050631a70cc07c7f64c1310')

prepare() {
  # The AppImage's runtime unpacks its own squashfs into squashfs-root/ (no FUSE needed); nothing
  # of the app runs. APPIMAGELAUNCHER_DISABLE keeps AppImageLauncher's binfmt hook out of it.
  rm -rf squashfs-root
  chmod +x "$_appimage"
  APPIMAGELAUNCHER_DISABLE=1 "./$_appimage" --appimage-extract >/dev/null
}

package() {
  cd squashfs-root
  local id=io.github.hanami117.hasami
  install -Dm755 "usr/lib/$_name/hasami" "$pkgdir/usr/bin/hasami"
  install -Dm755 "usr/lib/$_name/hsm" "$pkgdir/usr/bin/hsm"
  install -Dm644 "usr/share/applications/$id.desktop" "$pkgdir/usr/share/applications/$id.desktop"
  install -Dm644 "usr/share/metainfo/$id.metainfo.xml" "$pkgdir/usr/share/metainfo/$id.metainfo.xml"
  install -Dm644 "usr/share/mime/packages/$id.xml" "$pkgdir/usr/share/mime/packages/$id.xml"
  local icon size
  for icon in usr/share/icons/hicolor/*/apps/$id.png usr/share/icons/hicolor/scalable/apps/$id.svg; do
    size=$(basename "$(dirname "$(dirname "$icon")")")
    install -Dm644 "$icon" "$pkgdir/usr/share/icons/hicolor/$size/apps/$(basename "$icon")"
  done
  # The app's About opens /usr/share/licenses/hasami/THIRD_PARTY_NOTICES.md (beside /usr/bin).
  install -Dm644 "usr/share/licenses/$_name/LICENSE" "$pkgdir/usr/share/licenses/$_name/LICENSE"
  install -Dm644 "usr/share/licenses/$_name/THIRD_PARTY_NOTICES.md" "$pkgdir/usr/share/licenses/$_name/THIRD_PARTY_NOTICES.md"
  ln -s "$_name" "$pkgdir/usr/share/licenses/$pkgname"
}
