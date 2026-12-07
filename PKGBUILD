# Maintainer: CPT-Dawn <ping@cptdawn.dev>
pkgname=lucent
_reponame=Lucent
pkgver=2.2.0
pkgrel=1
pkgdesc="Wayland notification daemon and volume/brightness OSD that exits when idle: no memory, no wakeups until it's needed"
arch=('x86_64' 'aarch64')
url="https://github.com/CPT-Dawn/Lucent"
license=('MIT')
depends=('cairo' 'pango' 'glib2' 'dbus' 'libgcc' 'glibc')
optdepends=('wireplumber: lucent osd volume and mic'
            'brightnessctl: lucent osd brightness')
makedepends=('cargo')
provides=("lucent")
source=("https://github.com/CPT-Dawn/Lucent/archive/refs/tags/v2.2.0.tar.gz")
sha256sums=('12159bc72995f467b1c5f80fd2c114448129ad6741df3eb85d6a18510a65af9d')

build() {
  cd "${_reponame}-${pkgver}"
  export CARGO_TARGET_DIR="target"
  # Packed relocations: about 6% off the binary and no startup relocation
  # pass. Arch's glibc is new enough; generic source builds leave it out.
  export RUSTFLAGS="${RUSTFLAGS:-} -C link-arg=-Wl,-z,pack-relative-relocs"
  cargo build --release --locked
}

package() {
  cd "${_reponame}-${pkgver}"

  install -Dm755 "target/release/lucent" "${pkgdir}/usr/bin/lucent"

  install -Dm644 \
    "dev.cptdawn.Lucent.service" \
    "${pkgdir}/usr/share/dbus-1/services/dev.cptdawn.Lucent.service"

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 default_config.toml "${pkgdir}/usr/share/doc/${pkgname}/config.toml"
}
