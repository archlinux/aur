# Maintainer: FrogSnot
pkgname=solidcraft-bin
pkgver=0.60.1
pkgrel=1
pkgdesc='Open-source parametric 3D CAD (binary release)'
arch=(x86_64 aarch64)
url='https://github.com/tangency-labs/solidcraft'
# MIT OR Apache-2.0 is the project's own code; OFL-1.1 and Ubuntu-font-1.0 cover the fonts the
# binaries embed (IBM Plex, Liberation, egui's Ubuntu Light and Hack). Brand terms (the name, logo,
# app icon and interface icon artwork) are LicenseRef-SolidCraft-Brand: NOTICE and the installed
# LICENSE-BRAND describe them. The rest of the crate graph stays documented in
# THIRD-PARTY-LICENSES.txt rather than mirrored into this array.
# Ubuntu-font-1.0 is the canonical SPDX id (list 3.29.0, not deprecated); namcap's bundled list predates it, so its "not a valid SPDX license identifier" E is a stale-database false positive.
license=('MIT OR Apache-2.0' 'OFL-1.1' 'Ubuntu-font-1.0')
# Binaries link only glibc and libgcc_s (ELF NEEDED: libgcc_s/libm/libc, covered by glibc + libgcc).
# Windowing (X11/Wayland, xkbcommon), GPU (Vulkan/EGL/GL) and D-Bus are dlopen'ed at runtime, so they
# cannot be detected from ELF headers: listed by hand here, mirroring upstream's packaging/linux/nfpm.yaml
# (libxrandr is deliberately absent: the binaries never load libXrandr and nfpm.yaml does not list it).
depends=(glibc libgcc hicolor-icon-theme
         dbus libglvnd vulkan-icd-loader wayland
         libx11 libxcb libxcursor libxi libxkbcommon libxkbcommon-x11)
# zenity is rfd's dialog fallback when no desktop portal answers; xdg-open is how the app opens
# links; passwords go to a Secret Service provider over D-Bus (keyring crate - no libsecret link).
optdepends=('vulkan-driver: Vulkan rendering (falls back to OpenGL/EGL without one)'
            'xdg-desktop-portal: open/save dialogs and file chooser portals on Wayland/desktop sandboxes'
            'zenity: open and save dialogs when no desktop portal is available'
            'xdg-utils: open links with xdg-open'
            'gnome-keyring: remember passwords between sessions (any org.freedesktop.secrets provider works)')
options=(!strip !debug)
provides=("solidcraft=$pkgver" solvecraft)
conflicts=(solidcraft solvecraft)
# Shared, arch-independent sources. LICENSE-BRAND is not in the release tarball, so it comes from
# the tag (raw.githubusercontent). The epaint_default_fonts crate is pinned like Cargo.lock pins it
# and supplies the font licence texts THIRD-PARTY-LICENSES.txt does not carry.
source=("LICENSE-BRAND-$pkgver::https://raw.githubusercontent.com/tangency-labs/solidcraft/v$pkgver/LICENSE-BRAND"
        "epaint_default_fonts-0.37.0.crate::https://static.crates.io/crates/epaint_default_fonts/epaint_default_fonts-0.37.0.crate")
sha256sums=('9a1421b1e7edd22f8cb2e699a3128db60b7dabd2f47c6f3672c85bd038204139'
            'cfc1cc505827f4c23eedc297975a0fd038268d41293f389dd8ff3b574aefab19')
source_x86_64=("https://github.com/tangency-labs/solidcraft/releases/download/v$pkgver/solidcraft-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("https://github.com/tangency-labs/solidcraft/releases/download/v$pkgver/solidcraft-$pkgver-linux-aarch64.tar.gz")
sha256sums_x86_64=('d874089afb9d55be10c761c77cfaf52b1d249ef566957e2ee00a4724adfb4ccc')
sha256sums_aarch64=('47ff1218e9665be40cb80596c41846014970f090bb13c5d38ff67f5514374567')

package() {
  cd "solidcraft-$pkgver-linux-$CARCH"

  # The tarball is already an FHS tree (bin/, lib/, share/). package() runs under fakeroot, so the
  # archive records root ownership regardless of the build user; modes come from the tarball
  # (755 bins, 644 data) and are preserved by cp -r. lib/solidcraft/SolidCraft.sym.gz is the crash
  # symbol index: the engine looks for it in ../lib/solidcraft next to the executable.
  install -d "$pkgdir/usr"
  cp -r bin lib share "$pkgdir/usr/"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" \
    share/doc/solidcraft/{LICENSE-MIT,LICENSE-APACHE,NOTICE,THIRD-PARTY-LICENSES.txt}

  # Brand terms (LicenseRef-SolidCraft-Brand) and the embedded fonts' licence texts.
  install -Dm644 "$srcdir/LICENSE-BRAND-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-BRAND"
  tar -xzf "$srcdir/epaint_default_fonts-0.37.0.crate" -C "$srcdir" \
    epaint_default_fonts-0.37.0/fonts/UFL.txt \
    epaint_default_fonts-0.37.0/fonts/Hack-Regular.txt \
    epaint_default_fonts-0.37.0/fonts/emoji-icon-font-mit-license.txt
  install -Dm644 "$srcdir/epaint_default_fonts-0.37.0/fonts/UFL.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/egui-Ubuntu-UFL.txt"
  install -Dm644 "$srcdir/epaint_default_fonts-0.37.0/fonts/Hack-Regular.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/egui-Hack.txt"
  install -Dm644 "$srcdir/epaint_default_fonts-0.37.0/fonts/emoji-icon-font-mit-license.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/egui-emoji-icon-font-MIT.txt"
}