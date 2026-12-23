# Maintainer: s3rius
# AUR package tracking the rediff git repository: builds rediff-desktop
# from the latest checkout. Copy this directory to the AUR as-is.

pkgname=rediff-desktop-git
# The version IS the commit identity, stamped per push by
# .github/workflows/aur-git.yml — makepkg --printsrcinfo never evaluates
# pkgver(), so this static line is what both .SRCINFO and builds see.
pkgver=r106.gfe2d2c0
pkgrel=1
pkgdesc="Desktop front-end for rediff — review and refine AI-assisted code changes in git repositories"
arch=('x86_64')
url="https://github.com/s3rius/rediff"
license=('MIT')
# This package and the -bin one install the same files (binary, desktop
# entry, icons) and cannot coexist.
conflicts=('rediff-desktop-bin')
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
# plus `git`, which the app spawns.
depends=('gcc-libs' 'git' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11')
# wgpu renders through Vulkan or OpenGL, both dlopened at runtime — they
# never show up in ldd, so the loaders are optional, not hard deps. One of
# the two is enough; desktop systems ship both.
optdepends=('vulkan-icd-loader: Vulkan loader for wgpu rendering'
  'mesa: OpenGL fallback driver for wgpu rendering')
# Build-time system libraries: fontconfig.pc for zed-font-kit's build
# script, and the libxkbcommon{,-x11} .so symlinks the final link
# resolves its direct #[link]s against (Arch has no -dev split; the
# runtime packages carry the symlinks).
makedepends=('cargo' 'fontconfig' 'git' 'libxkbcommon' 'libxkbcommon-x11')
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

build() {
  cd "$pkgname"
  # Fresh target tree: paru reuses $srcdir across builds, and a stale cargo
  # fingerprint state once left the tree-sitter runtime off the link line.
  rm -rf target
  # --locked: build the dependency set the lockfile and CI agree on.
  cargo build --release --locked -p rediff-desktop
}

package() {
  cd "$pkgname"
  install -Dm755 target/release/rediff-desktop \
    "$pkgdir/usr/bin/rediff-desktop"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 crates/rediff-desktop/packaging/linux/rediff.desktop \
    "$pkgdir/usr/share/applications/rediff.desktop"
  install -d "$pkgdir/usr/share/icons"
  cp -a crates/rediff-desktop/icons/hicolor "$pkgdir/usr/share/icons/"
}