# Maintainer: txtsd <aur.archlinux@ihavea.quest>

pkgname=stump
pkgver=0.1.16
pkgrel=2
pkgdesc='A free and open source comics, manga and digital book server with OPDS support'
arch=(x86_64)
url='https://github.com/stumpapp/stump'
license=('MIT')
depends=(
  glibc     # ld-linux-x86-64.so.2, libc.so.6, libm.so.6
  libgcc    # libgcc_s.so.1
  libstdc++ # libstdc++.so.6
  openssl
)
makedepends=(
  cargo
  corepack
  npm
  unzip
)
checkdepends=()
optdepends=()
backup=()
options=(!lto)
source=(
  "${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
  "${pkgname}.service"
  "${pkgname}.sysusers"
  "${pkgname}.tmpfiles"
)
sha256sums=('09634964b5bc29b69444bcb4bc26096ce7516f6175f48f70c712e1c03de67672'
            '0acbaeaeec495b4ae9e55401edb4d1f395fb3b2edc68d8c41f0d9fffe925f0ea'
            'da29676564e82d6b642b433156e679055d776c790f61356b64a0a5d65be476ef'
            '366d457de40ce59aa50fe860a21b8db2db84a8fd48fc2a68f38b0eff2ec73dcc')

prepare() {
  cd "${pkgname}-${pkgver}"

  export COREPACK_ENABLE_DOWNLOAD_PROMPT=0

  corepack enable --install-directory .
  ./yarn install --immutable --inline-builds

  cargo fetch --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${pkgname}-${pkgver}"

  export CARGO_TARGET_DIR=target
  export GIT_REV=5e0d290

  pushd apps/web
  ../../yarn exec vite build
  popd

  cargo build --package stump_server --bin stump_server --frozen --release
}

package() {
  cd "${pkgname}-${pkgver}"

  install -Dm755 "target/release/stump_server" "${pkgdir}/usr/bin/stump_server"

  install -dm755 "${pkgdir}/usr/share/${pkgname}"
  cp -r "apps/web/dist" "${pkgdir}/usr/share/${pkgname}/"

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  cd "${srcdir}"
  install -Dm644 stump.service "${pkgdir}/usr/lib/systemd/system/stump.service"
  install -Dm644 stump.sysusers "${pkgdir}/usr/lib/sysusers.d/stump.conf"
  install -Dm644 stump.tmpfiles "${pkgdir}/usr/lib/tmpfiles.d/stump.conf"
}
