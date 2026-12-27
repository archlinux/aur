# Maintainer: xiryuu <farrel2008ganteng@protonmail.com>
# Prerelease channel: tracks the newest upstream release, rc or final. Upstream
# publishes no .deb for prereleases, so both are packaged from the AppImage.
# Since v2.0.0 that AppImage ships two binaries (limusic-native and the
# limusic-login helper), a limusic-native.desktop entry and one 256x256 icon at
# the image root, and bundles no libraries at all.
pkgname=limusic-bin-prerelease
_pkgname=limusic
pkgver=2.0.0
pkgrel=1
# Upstream tag without the leading "v"; pkgver drops the hyphen because Arch
# forbids it (and 1.4.0rc.6 correctly sorts before 1.4.0).
_tag=2.0.0
pkgdesc="Feature rich, native desktop, YouTube Music client (prerelease channel). Tauri + Rust + SvelteKit, ad-free playback through libmpv, Last.fm scrobbling and Discord Rich Presence, no Electron."
arch=("x86_64")
url="https://github.com/SimoHypers/limusic"
license=("GPL-3.0-or-later")
depends=("libsoup3" "glib2" "glibc" "webkit2gtk-4.1" "dbus" "gtk3" "hicolor-icon-theme" "cairo" "libgcc" "libmpv.so=2-64" "gdk-pixbuf2" "libcrypto.so=3-64" "libssl.so=3-64" "gst-plugins-good")
options=("!strip" "!buildflags")
# Provides the same virtual as limusic-bin, so `paru -S limusic` offers both
# channels as providers. Conflicts are the mirror image: this package already
# conflicted with `limusic`, and a package that blocks a virtual name it does not
# provide is inconsistent — pacman could not satisfy the dependency it declares.
provides=("${_pkgname}" "${_pkgname}-prerelease")
conflicts=("${_pkgname}" "limusic-bin")

source=("limusic_${_tag}_amd64.AppImage::https://github.com/SimoHypers/limusic/releases/download/v${_tag}/limusic_${_tag}_amd64.AppImage")
sha256sums=('1001239704e0ba0fee2f776923303a72bccad3460f56c83c049a640b57dd083b')

prepare() {
  chmod +x "${srcdir}/limusic_${_tag}_amd64.AppImage"
  "${srcdir}/limusic_${_tag}_amd64.AppImage" --appimage-extract >/dev/null
}

package() {
  # Install the binaries under usr/lib with the same layout as the limusic-bin
  # .deb wrappers, so switching between the two channels replaces files
  # cleanly. The AppImage bundles no libraries: the binaries link only against
  # system libraries, all covered by depends.
  install -Dm755 squashfs-root/usr/bin/limusic-native \
    "$pkgdir/usr/lib/limusic-native/limusic-native"
  install -Dm755 squashfs-root/usr/bin/limusic-login \
    "$pkgdir/usr/lib/limusic-native/limusic-login"

  install -d "$pkgdir/usr/bin"
  ln -s ../lib/limusic-native/limusic-native "$pkgdir/usr/bin/limusic-native"
  # Kept as an alias for scripts and muscle memory from the 1.x package names.
  ln -s limusic-native "$pkgdir/usr/bin/limusic-app"

  install -Dm644 squashfs-root/limusic-native.desktop \
    "$pkgdir/usr/share/applications/limusic-native.desktop"

  # The AppImage ships only the 256x256 icon.
  install -Dm644 squashfs-root/limusic-native.png \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/limusic-native.png"
}
