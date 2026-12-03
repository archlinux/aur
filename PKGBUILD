# Maintainer: Esensats <esensats@gmail.com>

# Upstream (arto-app/Arto) publishes four Linux artifacts per release: a .deb,
# an AppImage, and a single-file binary for x86_64 and aarch64. The .deb is the
# one repackaged here, because it is the only artifact that carries what a
# desktop needs beside the program itself — arto.desktop and the hicolor icons.
# The AppImage and the single-file binary carry neither, and the AppImage
# additionally expects to be run from its own path.
#
# The .deb is built on Ubuntu 24.04 (glibc 2.39), which every currently
# supported Arch release satisfies.
pkgname=arto-md-bin
_pkgname=arto
pkgver=0.47.3
pkgrel=1
pkgdesc='Desktop app for reading Markdown, locally and offline — prebuilt Debian package'
arch=('x86_64' 'aarch64')
url='https://arto-app.github.io'
license=('MIT')
# Every shared library the binary lists as DT_NEEDED, minus the C runtime;
# these are the same sets the .deb declares in its Depends field.
depends=('glib2' 'gtk3' 'libsoup3' 'libxcb' 'openssl' 'webkit2gtk-4.1')
# Upstream links libxdo.so.3, which Arch's xdotool no longer ships (the current
# package has SONAME libxdo.so.4). x86_64 uses the real 3.x library from AUR;
# see package() for what aarch64 does instead.
depends_x86_64=('libxdo3')
depends_aarch64=('xdotool')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")

_repo="https://github.com/arto-app/Arto"
source=("LICENSE::${_repo}/raw/v${pkgver}/LICENSE")
source_x86_64=("${_repo}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_amd64.deb")
source_aarch64=("${_repo}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_arm64.deb")
sha256sums=('02cd353dd8dfdae41b76d0da16dc0a5695623e698b658a8f1242fb237a5804e6')
sha256sums_x86_64=('42fea0a93dda7dc5ff158a8bf7b6ec0f7f20ff85718237f02a0e75b35a959986')
sha256sums_aarch64=('50e5de0eeb536e3f03e06e33c0d49a6b397fdf15b8ddc55a41300546a7bc2a57')
# A .deb is an ar archive, unpacked by hand in package() rather than by makepkg.
noextract=("${_pkgname}_${pkgver}_amd64.deb" "${_pkgname}_${pkgver}_arm64.deb")

package() {
  local debarch deb
  case "$CARCH" in
    x86_64) debarch=amd64 ;;
    aarch64) debarch=arm64 ;;
  esac
  deb="${_pkgname}_${pkgver}_${debarch}.deb"

  # The .deb holds data.tar.* beside control.tar.* and debian-binary; only the
  # data member is wanted, and it is unpacked straight into $pkgdir so the
  # modes and paths upstream chose are kept as they are.
  rm -rf "$srcdir/unpacked"
  mkdir "$srcdir/unpacked"
  bsdtar -xf "$srcdir/$deb" -C "$srcdir/unpacked"
  # --no-same-owner: the .deb records the uid of whoever built it, which is
  # nobody on this system.  Everything makepkg packages is root's.
  bsdtar -xf "$srcdir/unpacked"/data.tar.* -C "$pkgdir" --no-same-owner

  # dx leaves an empty /usr/lib/Arto behind, with nothing to put in it.
  rmdir "$pkgdir/usr/lib/Arto" "$pkgdir/usr/lib" 2>/dev/null || true

  if [[ $CARCH == aarch64 ]]; then
    # Arch Linux ARM has no 3.x libxdo. Arto imports exactly three functions
    # from it — xdo_new, xdo_free and xdo_send_keysequence_window — whose
    # signatures are unchanged between xdotool 3 and 4, so one SONAME alias to
    # the library the distro does ship is enough to load and to work.
    ln -s libxdo.so.4 "$pkgdir/usr/lib/libxdo.so.3"
  fi

  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
