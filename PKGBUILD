# Maintainer: s3rius
# AUR package tracking the diffslicer git repository: builds diffslicer-desktop
# from the latest checkout. Copy this directory to the AUR as-is.

pkgname=diffslicer-desktop-git
# The version IS the commit identity, stamped per push by
# .github/workflows/aur-git.yml — makepkg --printsrcinfo never evaluates
# pkgver(), so this static line is what both .SRCINFO and builds see.
pkgver=r149.g56d371c
pkgrel=1
pkgdesc="Desktop front-end for diffslicer — review and refine AI-assisted code changes in git repositories"
arch=('x86_64')
url="https://github.com/diffslicer/diffslicer"
license=('MIT')
# This package and the -bin one install the same files (binary, desktop
# entry, icons) and cannot coexist.
conflicts=('diffslicer-desktop-bin')
# Opt out of makepkg's global `lto` option: when enabled it appends
# -flto=auto to CFLAGS/CXXFLAGS/LDFLAGS (buildenv/lto.sh + LTOFLAGS), and
# cc-rs forwards CFLAGS to the C compiler. The vendored tree-sitter runtime,
# grammar parsers, aws-lc and wayland-backend would then be compiled as GCC
# LTO/GIMPL objects, which the final rustc/clang link cannot resolve:
# hundreds of undefined references (ts_*, tree_sitter_*, aws_lc_*).
# GCC<->LLVM cross-language LTO is impossible anyway, so nothing is lost.
# See https://github.com/briansmith/ring/issues/1444 and archlinux/rfcs#4.
options=(!lto)
# The link closure of the built binary, mapped to packages:
#   libgcc_s.so.1         gcc-libs  (Rust unwinding runtime)
#   libxcb.so.1           libxcb    (also provides libxcb-xkb.so.1 and
#                                    pulls in libxau + libxdmcp)
#   libxkbcommon.so.0     libxkbcommon
#   libxkbcommon-x11.so.0 libxkbcommon-x11 (separate package!)
#   libbz2.so.1.0         bzip2     (zip's bzip2-sys, for the zip LSP
#                                    release assets)
#   liblzma.so.5          xz        (xz2, for the tar.xz ones)
# plus `git`, which the app spawns.
depends=('bzip2' 'gcc-libs' 'git' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'xz')
# wgpu renders through Vulkan or OpenGL, both dlopened at runtime — they
# never show up in ldd, so the loaders are optional, not hard deps. One of
# the two is enough; desktop systems ship both.
optdepends=('vulkan-icd-loader: Vulkan loader for wgpu rendering'
  'mesa: OpenGL fallback driver for wgpu rendering')
# Build-time system libraries: fontconfig.pc for zed-font-kit's build
# script, the libxkbcommon{,-x11} .so symlinks the final link resolves its
# direct #[link]s against (Arch has no -dev split; the runtime packages
# carry the symlinks), and bzip2/xz for the libbz2/liblzma that bzip2-sys
# and xz2 link against.
makedepends=('bzip2' 'cargo' 'fontconfig' 'git' 'libxkbcommon' 'libxkbcommon-x11' 'xz')
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

build() {
  cd "$pkgname"
  # Fresh target tree: paru reuses $srcdir across builds, and a stale cargo
  # fingerprint state once left the tree-sitter runtime off the link line.
  rm -rf target
  # --locked: build the dependency set the lockfile and CI agree on.
  cargo build --release --locked -p diffslicer-desktop
}

package() {
  cd "$pkgname"
  install -Dm755 target/release/diffslicer-desktop \
    "$pkgdir/usr/bin/diffslicer-desktop"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 crates/diffslicer-desktop/packaging/linux/diffslicer.desktop \
    "$pkgdir/usr/share/applications/diffslicer.desktop"
  install -d "$pkgdir/usr/share/icons"
  cp -a crates/diffslicer-desktop/icons/app/hicolor "$pkgdir/usr/share/icons/"
}
