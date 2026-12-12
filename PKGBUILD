# Maintainer: CPT-Dawn <ping@cptdawn.dev>
pkgname=lucent-git
_reponame=Lucent
pkgver=2.2.0.r17.g4b79d63
pkgrel=1
pkgdesc="Wayland notification daemon and volume/brightness OSD that exits when idle: no memory, no wakeups until it's needed (git version)"
arch=('x86_64' 'aarch64')
url="https://github.com/CPT-Dawn/Lucent"
license=('MIT')
depends=('cairo' 'pango' 'glib2' 'dbus' 'libgcc' 'glibc')
optdepends=('wireplumber: lucent osd volume and mic'
            'brightnessctl: lucent osd brightness')
makedepends=('cargo' 'git')
provides=("lucent")
conflicts=('lucent' 'lucent-bin')
source=("lucent::git+https://github.com/CPT-Dawn/Lucent.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/lucent"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "$srcdir/lucent"
  export CARGO_TARGET_DIR="target"
  # Packed relocations: about 6% off the binary and no startup relocation
  # pass. Arch's glibc is new enough; generic source builds leave it out.
  export RUSTFLAGS="${RUSTFLAGS:-} -C link-arg=-Wl,-z,pack-relative-relocs"
  cargo build --release --locked
}

package() {
  cd "$srcdir/lucent"

  install -Dm755 "target/release/lucent" "$pkgdir/usr/bin/lucent"

  install -Dm644 \
    "dev.cptdawn.Lucent.service" \
    "$pkgdir/usr/share/dbus-1/services/dev.cptdawn.Lucent.service"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 default_config.toml "$pkgdir/usr/share/doc/$pkgname/config.toml"
}
