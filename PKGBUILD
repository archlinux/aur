# Maintainer: sachesi <xsachesi@pm.me>

# pkgver and sha256sums are filled in by .github/workflows/aur.yml for each release.
pkgname=meridian-spiral
_name=spiral
pkgver=0.31.2
pkgrel=1
pkgdesc='File manager of the Meridian desktop'
arch=('x86_64' 'aarch64')
url='https://github.com/hexmoss-dev/spiral'
license=('GPL-3.0-or-later')
depends=('meridian-desktop' 'fontconfig' 'wayland' 'libxkbcommon' 'vulkan-icd-loader' 'hicolor-icon-theme' 'dbus' 'bubblewrap' 'libseccomp' 'libpipewire' 'libgcc' 'glibc')
makedepends=('cargo' 'clang' 'cmake' 'just')
checkdepends=('shared-mime-info')
optdepends=(
  'fuse3: mount SMB, SFTP, WebDAV, MTP, and NFS shares through spiral-vfsd'
  'xdg-desktop-portal: file chooser portal integration'
  'squashfs-tools: inspect AppImage archives'
  '7zip: extract 7z archives'
  'xdg-terminal-exec: open folders in the preferred terminal'
)
provides=('spiral')
conflicts=('spiral' 'spiral-file-manager' 'spiral-git')
backup=('etc/xdg/autostart/org.hexmoss.Spiral.Desktop.desktop')
# ring, opusic-sys, and libspa-sys compile C code in; makepkg's LTO breaks rustc linking, and debuginfo=2 with thin LTO exhausts RAM.
options=('!lto' '!debug')
source=("$_name-$pkgver.tar.gz::$url/archive/v$pkgver/$_name-$pkgver.tar.gz")
sha256sums=('cc85157be5067537053f06705b7cac221683e1908008cb0e69992dc9710afce9')

prepare() {
  cd "$_name-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_name-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  LIBEXECDIR=/usr/lib/meridian SPIRAL_LIBEXECDIR=/usr/lib/spiral cargo build --frozen --release --workspace
}

check() {
  cd "$_name-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  local runtime_dir="$srcdir/runtime"
  mkdir -p -m 700 "$runtime_dir"
  XDG_RUNTIME_DIR="$runtime_dir" LIBEXECDIR=/usr/lib/meridian SPIRAL_LIBEXECDIR=/usr/lib/spiral cargo test --frozen --workspace
}

package() {
  cd "$_name-$pkgver"
  DESTDIR="$pkgdir" JUST_TEMPDIR="$srcdir" just prefix=/usr libexec=/usr/lib/spiral install
}
