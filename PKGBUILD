# Maintainer: SHORiN-KiWATA <fcl709@outlook.com>
_pkgname=simi
pkgname=simi-git
pkgver=0.2.0.r282.g59fe93d
pkgrel=1
pkgdesc='Finds and manages software, and installs package files and AppImages with a double click'
arch=('x86_64')
url='https://github.com/Shorin-Linux/simi'
# simi is MIT, pac and pacr, the programs for the terminal, are GPL, and how Chinese characters sound is from Unicode.
license=('MIT' 'GPL-3.0-or-later' 'Unicode-3.0')
depends=('glibc' 'libgcc' 'wayland' 'fontconfig' 'freetype2' 'harfbuzz' 'libxkbcommon' 'librsvg' 'cairo' 'gdk-pixbuf2'
         'glib2' 'hicolor-icon-theme' 'coreutils' 'libarchive' 'pacman' 'polkit' 'curl' 'git' 'bubblewrap' 'fakeroot'
         'binutils' 'systemd' 'desktop-file-utils' 'archlinux-appstream-data' 'bash' 'fzf' 'jq' 'less' 'sudo')
makedepends=('cargo' 'git' 'lld')
optdepends=('vulkan-driver: draw with the GPU'
            'flatpak: programs from Flathub'
            'claude-code: AI that reviews packages from the AUR'
            'openai-codex: AI that reviews packages from the AUR'
            'litemiyu-bin: AI that reviews packages from the AUR'
            'opencode: AI for pac and pacr'
            'miyu-core: AI for pac and pacr'
            'python: pac takes over the settings of LiteMiyu and Miyu')
provides=("$_pkgname=$pkgver" 'shorin-pac')
conflicts=("$_pkgname" 'shorin-pac')
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')
options=('!debug' '!lto')

pkgver() {
  cd "$_pkgname"
  printf '%s.r%s.g%s' "$(sed -n 's/^version = "\(.*\)"/\1/p' Cargo.toml)" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target SIMI_VERSION="$pkgver"
  export RUSTFLAGS="-Clink-arg=-fuse-ld=lld -Clink-arg=-Wl,-z,relro,-z,now,-z,pack-relative-relocs,--icf=all"
  cargo build --frozen --release -p simi -p simaur --target "$CARCH-unknown-linux-gnu"
}

package() {
  cd "$_pkgname"
  install -Dm755 "target/$CARCH-unknown-linux-gnu/release/simi" -t "$pkgdir/usr/bin"
  # The part that runs as root, only ever started by pkexec.
  install -Dm755 "target/$CARCH-unknown-linux-gnu/release/simi-root" -t "$pkgdir/usr/lib/simi"
  # What pac builds packages from the AUR with, in the revision that Cargo.lock names.
  install -Dm755 "target/$CARCH-unknown-linux-gnu/release/simaur" -t "$pkgdir/usr/lib/simi"
  pac/packaging/install.sh "$pkgdir"
  install -Dm644 data/org.simi.install.policy -t "$pkgdir/usr/share/polkit-1/actions"
  install -Dm644 data/simi.desktop data/simi-link.desktop data/simi-manager.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 data/simi.xml -t "$pkgdir/usr/share/mime/packages"
  install -Dm644 data/simi.thumbnailer -t "$pkgdir/usr/share/thumbnailers"
  install -Dm644 data/apps.png -t "$pkgdir/usr/share/simi"
  install -Dm644 data/apps/*.png -t "$pkgdir/usr/share/simi/apps"
  local size
  for size in 16 24 32 48 64 128 256 512; do
    install -Dm644 "data/icons/$size.png" "$pkgdir/usr/share/icons/hicolor/${size}x$size/apps/simi.png"
  done
  local doc="$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 LICENSE -t "$doc"
  install -m644 pac/LICENSE "$doc/LICENSE.pac"
  install -m644 src/pinyin.LICENSE "$doc/LICENSE.unicode"
  install -m644 data/apps/LICENSE "$doc/LICENSE.icons"
}
