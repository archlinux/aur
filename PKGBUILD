# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
#
# The AUR package: uqportal built from a tagged release's source. The release workflow writes the
# published copy (version and checksum filled in, plus .SRCINFO) into its `aur` artifact.

pkgname=uqportal
pkgver=0.35.0
pkgrel=1
pkgdesc="uQ's file manager, file picker and Open with dialog (an xdg-desktop-portal backend) in the uQ theme"
arch=('x86_64' 'aarch64')
url='https://github.com/asafelobotomy/uqportal'
license=('GPL-3.0-or-later')
depends=('xdg-desktop-portal' 'qt6-base>=6.9' 'qt6-declarative>=6.9' 'qt6-svg' 'qt6-multimedia' 'glibc' 'gcc-libs' 'hicolor-icon-theme' 'xdg-utils' 'libarchive' 'glib2' 'libcups' 'gvfs' 'gvfs-mtp' 'polkit')
makedepends=('cmake' 'ninja' 'qt6-tools')
optdepends=('qt6-wayland: run natively on Wayland'
            'papirus-icon-theme: the icons uQ uses'
            'ffmpegthumbnailer: thumbnails of videos'
            'bubblewrap: run thumbnailers in a sandbox'
            'ffmpeg: length and details of films and songs in Properties'
            'poppler: PDF pages in Quick look, PDF details in Properties'
            'tailscale: send files to your other devices (Send to)'
            'bindaru: Find an app for a kind of file'
            'gvfs-dnssd: computers found on the network in the Network window'
            'papers: thumbnails of PDFs (evince works too)'
            'udisks2: mount, unlock, eject, format and rename drives from the side list'
            'ntfsprogs: format, rename and check Windows (NTFS) drives'
            'exfatprogs: format, rename and check exFAT drives'
            'dosfstools: format, rename and check FAT32 drives'
            'btrfs-progs: format drives as Btrfs'
            'gvfs-smb: Windows and NAS shares'
            'oysterav: flagged files and the last scan shown in each folder'
            'uqexec: Windows programs and Wine prefixes on the right-click menu (0.1.7 or later)'
            'gutcheck: a Git submenu on folders (gutcheck-bin 0.32.0 or later)'
            'uq: Files page in uQ Settings')
install=uqportal.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('4978b3685bcf89b6855f076e5ce635e66fa55d2a34e2ff4e35eaf13d6d978638')

conflicts+=('uq<0.3.41')  # uq-compat: from uQ's compat/family.toml

build() {
  cmake -S "$pkgname-$pkgver" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX=/usr -DUQPORTAL_TESTS=ON
  cmake --build build
}

check() {
  # Every release's tests passed in CI before it was tagged. Running them again while the
  # package installs only makes setup longer, and a test that needs a terminal or a
  # session can fail in a clean build. UQ_CHECK=1 runs them.
  [ -n "${UQ_CHECK:-}" ] || { msg2 'skipping tests (CI runs them; set UQ_CHECK=1 to run)'; return 0; }
  ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$pkgname-$pkgver/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/"
}
