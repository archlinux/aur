# Maintainer: FrogSnot
pkgname=fieldcraft-bin
pkgver=0.10.1
pkgrel=1
pkgdesc='Open-source finite-element / CAE modeler: mesh, set up, solve and export decks (binary release)'
arch=(x86_64)
url='https://github.com/tangency-labs/fieldcraft'
# 'Ubuntu-font-1.0' is the canonical SPDX id; namcap's identifier list (Arch `licenses` pkg) predates it and reports a false-positive E.
license=('MIT OR Apache-2.0' 'OFL-1.1' 'Ubuntu-font-1.0')
# Binaries link only glibc and libgcc_s (ELF NEEDED: libgcc_s/libm/libc, covered by glibc + libgcc).
# Windowing (X11/Wayland, xkbcommon), GPU (Vulkan/EGL/GL) and D-Bus are dlopen'ed at runtime, so they
# cannot be detected from ELF headers: verified by strings on the 0.7.0 x86_64 binaries (same
# dependency family as solidcraft-bin; fieldcraft has no libXrandr dlopen, so it is not listed).
depends=(glibc libgcc hicolor-icon-theme
         dbus libglvnd vulkan-icd-loader wayland
         libx11 libxcb libxcursor libxi libxkbcommon libxkbcommon-x11)
optdepends=('vulkan-driver: Vulkan rendering (falls back to OpenGL/EGL without one)'
            'xdg-desktop-portal: open/save dialogs and file chooser portals on Wayland/desktop sandboxes'
            'zenity: open and save dialogs when no desktop portal is available'
            'xdg-utils: open links with xdg-open')
options=(!strip !debug)
provides=("fieldcraft=$pkgver")
conflicts=(fieldcraft)
# The release tarball carries no font licence texts, so the embedded fonts' texts come from their
# pinned sources: the epaint_default_fonts crate the binary's egui fonts come from, and the
# solidcraft v0.51.0 / fieldcraft v0.9.1 tags the IBM Plex, Liberation and Noto Sans Hebrew faces
# are embedded from. The solidcraft pin is the version fieldcraft builds against (Cargo.toml).
source=("https://github.com/tangency-labs/fieldcraft/releases/download/v$pkgver/fieldcraft-$pkgver-linux-x86_64.tar.gz"
        "egui-fonts-0.37.0.tar.gz::https://static.crates.io/crates/epaint_default_fonts/epaint_default_fonts-0.37.0.crate"
        "ibm-plex-sans-OFL.txt::https://raw.githubusercontent.com/tangency-labs/solidcraft/v0.51.0/crates/look/fonts/ibm-plex-sans/OFL.txt"
        "ibm-plex-mono-OFL.txt::https://raw.githubusercontent.com/tangency-labs/solidcraft/v0.51.0/crates/look/fonts/ibm-plex-mono/OFL.txt"
        "liberation-sans-OFL.txt::https://raw.githubusercontent.com/tangency-labs/solidcraft/v0.51.0/crates/sketch/assets/fonts/liberation-sans/OFL.txt"
        "noto-sans-hebrew-OFL.txt::https://raw.githubusercontent.com/tangency-labs/fieldcraft/v$pkgver/crates/ui-egui/fonts/NotoSansHebrew-OFL.txt")
sha256sums=('b8e44ba800ca1af5f766d07fbef20fa2300cefa295ee1425f7162b66b128a618'
            'cfc1cc505827f4c23eedc297975a0fd038268d41293f389dd8ff3b574aefab19'
            '7e6b2818edbd8f6a01ae80641cc8f16a51080d08fb4e532be3a0b6f74adb07da'
            '7e6b2818edbd8f6a01ae80641cc8f16a51080d08fb4e532be3a0b6f74adb07da'
            '4979693b52ea5ae499162505ff3d82916a8f9f17300daaf7af75497172aa1548'
            'e08036dbb38d9e7a033a721e0ca60befde2ed9d1a8075922dbd3429093dd793b')

package() {
  cd "fieldcraft-$pkgver-linux-$CARCH"

  # The tarball is already an FHS tree (bin/, share/). package() runs under fakeroot, so the
  # archive records root ownership regardless of the build user; modes come from the tarball
  # (755 bins, 644 data) and are preserved by cp -r.
  install -d "$pkgdir/usr"
  cp -r bin share "$pkgdir/usr/"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" \
    share/doc/fieldcraft/{LICENSE-MIT,LICENSE-APACHE,NOTICE,THIRD-PARTY-LICENSES.txt}

  # The embedded fonts' licence texts, which the release tarball does not ship; each comes from
  # the pinned source above (egui's Ubuntu Light, Hack and emoji-icon-font from the
  # epaint_default_fonts crate; IBM Plex Sans/Mono, Liberation Sans and Noto Sans Hebrew from
  # their upstream tags).
  install -Dm644 "$srcdir/epaint_default_fonts-0.37.0/fonts/UFL.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/egui-Ubuntu-UFL.txt"
  install -Dm644 "$srcdir/epaint_default_fonts-0.37.0/fonts/Hack-Regular.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/egui-Hack.txt"
  install -Dm644 "$srcdir/epaint_default_fonts-0.37.0/fonts/emoji-icon-font-mit-license.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/egui-emoji-icon-font-MIT.txt"
  install -Dm644 "$srcdir/ibm-plex-sans-OFL.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/ibm-plex-sans-OFL.txt"
  install -Dm644 "$srcdir/ibm-plex-mono-OFL.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/ibm-plex-mono-OFL.txt"
  install -Dm644 "$srcdir/liberation-sans-OFL.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/liberation-sans-OFL.txt"
  install -Dm644 "$srcdir/noto-sans-hebrew-OFL.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/noto-sans-hebrew-OFL.txt"
}