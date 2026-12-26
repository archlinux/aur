# Maintainer: s3rius
# AUR package repackaging the published release tarball, which the release
# workflow on GitHub Actions builds next to the AppImage. Copy this
# directory to the AUR as-is, and fill in the checksum after each release.

pkgname=rediff-desktop-bin
pkgver=0.1.3
pkgrel=1
pkgdesc="Desktop front-end for rediff — review and refine AI-assisted code changes in git repositories"
arch=('x86_64')
url="https://github.com/s3rius/rediff"
license=('MIT')
# This package and the -git one install the same files (binary, desktop
# entry, icons) and cannot coexist.
conflicts=('rediff-desktop-git')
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
source=("https://github.com/s3rius/rediff/releases/download/$pkgver/rediff-desktop-$pkgver-x86_64.tar.gz")
# Filled in with the real digest by the release workflow's aur-sync job on
# the AUR copy after every release; this in-repo template stays SKIP.
sha256sums=('15ce1c5b620871367d2f74a670b6d7d6471b3315155fa65d5de379af27f1df8a')

package() {
  install -Dm755 usr/bin/rediff-desktop \
    "$pkgdir/usr/bin/rediff-desktop"
  install -Dm644 usr/share/licenses/rediff/LICENSE \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 usr/share/applications/rediff.desktop \
    "$pkgdir/usr/share/applications/rediff.desktop"
  install -d "$pkgdir/usr/share/icons"
  cp -a usr/share/icons/hicolor "$pkgdir/usr/share/icons/"
}
