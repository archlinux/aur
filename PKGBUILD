# Maintainer: mtnezm <https://aur.archlinux.org/account/mtnezm>

pkgname=kite-desktop-bin
_pkgname=kite
pkgver=0.20.0
pkgrel=1
pkgdesc="Desktop app of Kite, a modern Kubernetes dashboard (beta, prebuilt binary)"
arch=('x86_64')
url="https://github.com/kite-org/kite"
license=('Apache-2.0')
depends=(
  'glibc'
  'hicolor-icon-theme'
  'gtk3'
  'webkit2gtk-4.1'
  'libayatana-appindicator'
)
optdepends=(
  'kubectl: local kubectl terminal'
  'libsecret: store credentials in the system keyring'
)
makedepends=('openssl')
provides=('kite-desktop')
conflicts=('kite-desktop')
options=('!strip' '!debug')
source=(
  "${_pkgname}-${pkgver}-linux-amd64.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-linux-amd64.tar.gz"
  "update-linux-amd64-${pkgver}.json::${url}/releases/download/v${pkgver}/update-linux-amd64.json"
  "LICENSE-${pkgver}::https://raw.githubusercontent.com/kite-org/kite/v${pkgver}/LICENSE"
)
noextract=("${_pkgname}-${pkgver}-linux-amd64.tar.gz")
# The update manifest only carries upstream's signature, which prepare() checks,
# so it is not pinned: upstream may re-upload it.
sha256sums=('90926d23e9cbad98b2616e2290c9c5cf885bdc775cd71b249ba017ecbc057308'
            'SKIP'
            'c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')

# Ed25519 key that upstream's release workflow signs desktop updates with
# (updates.publicKey in mygo.config.ts on kite-org/kite's desktop branch;
# the same key is built into the app).
_updatekey='smvQ8XpfHJ63wEcLQNdXnl9Qyi9QVKH9Ky/xj4L5U3w='

_verify_upstream_signature() {
  local manifest="${srcdir}/update-linux-amd64-${pkgver}.json"
  local archive="${srcdir}/${_pkgname}-${pkgver}-linux-amd64.tar.gz"
  local work="${srcdir}/verify"
  local version url sig

  field() { sed -n "s/^  \"$1\": \"\([^\"]*\)\",\{0,1\}$/\1/p" "$manifest"; }
  version=$(field version)
  url=$(field url)
  sig=$(field signature)
  if [[ $version != "$pkgver" || ${url##*/} != "${archive##*/}" || -z $sig ]]; then
    error "update manifest does not describe ${archive##*/} (version '${version}', url '${url}')"
    return 1
  fi

  rm -rf "$work"; mkdir -p "$work"
  # Ed25519 SubjectPublicKeyInfo: fixed DER prefix + the 32-byte raw key.
  { printf '\x30\x2a\x30\x05\x06\x03\x2b\x65\x70\x03\x21\x00'; base64 -d <<<"$_updatekey"; } > "$work/key.der"
  openssl pkey -pubin -inform DER -in "$work/key.der" -out "$work/key.pem"
  # mygo's "signature": Ed25519 over the archive's raw SHA-256 digest.
  openssl dgst -sha256 -binary "$archive" > "$work/digest"
  base64 -d <<<"$sig" > "$work/sig"
  if ! openssl pkeyutl -verify -pubin -inkey "$work/key.pem" -rawin \
      -in "$work/digest" -sigfile "$work/sig" >/dev/null; then
    error "upstream signature of ${archive##*/} does not verify"
    return 1
  fi
  msg2 "Upstream signature of ${archive##*/} verified"
}

prepare() {
  _verify_upstream_signature
  mkdir -p "${srcdir}/${_pkgname}-${pkgver}"
  bsdtar -xf "${srcdir}/${_pkgname}-${pkgver}-linux-amd64.tar.gz" -C "${srcdir}/${_pkgname}-${pkgver}"
}

package() {
  cd "${srcdir}/${_pkgname}-${pkgver}"

  # Same layout as upstream's .deb. Kite's built-in updater stays off because
  # it cannot write next to /opt/kite; updates come through the package.
  install -Dm755 kite             "${pkgdir}/opt/${_pkgname}/kite"
  install -Dm755 libghostty-vt.so "${pkgdir}/opt/${_pkgname}/libghostty-vt.so"
  install -Dm644 .mygo-files      "${pkgdir}/opt/${_pkgname}/.mygo-files"

  install -dm755 "${pkgdir}/usr/bin"
  ln -s "/opt/${_pkgname}/kite" "${pkgdir}/usr/bin/kite"

  install -Dm644 kite.desktop "${pkgdir}/usr/share/applications/kite.desktop"
  install -Dm644 kite.png     "${pkgdir}/usr/share/icons/hicolor/512x512/apps/kite.png"
  install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
