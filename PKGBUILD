# Maintainer: Selene0623 <24740306+Selene0623@users.noreply.github.com>

_pkgbase=IrateGoose
pkgname=irate_goose-bin
pkgver=1.3.0
pkgrel=1
pkgdesc="GUI to configure virtual surround sound capabilities of PipeWire (latest release binary)"
arch=('x86_64')
url="https://github.com/Barafu/IrateGoose"
license=('MIT')
depends=('pipewire' 'libdbus' 'xdg-desktop-portal' 'gtk3' 'libx11' 'libxcb')
makedepends=('curl' 'python')
provides=('irate_goose')
conflicts=('irate_goose')
options=('!strip')
# Track latest GitHub release (moving target). The binary's SHA256 is verified
# in prepare() against the digest published on the same GitHub release page/API.
source=("irate_goose::${url}/releases/latest/download/irate_goose"
        "${_pkgbase}.tar.gz::${url}/archive/refs/heads/main.tar.gz")
sha256sums=('SKIP'
            'SKIP')

pkgver() {
  curl -fsSL "https://api.github.com/repos/Barafu/${_pkgbase}/releases/latest" \
    | python -c 'import json,sys; print(json.load(sys.stdin)["tag_name"].lstrip("v"), end="")'
}

prepare() {
  # Verify downloaded binary against the SHA256 digest published by GitHub for
  # the latest release asset (same release page / API).
  local _digest
  _digest=$(
    curl -fsSL "https://api.github.com/repos/Barafu/${_pkgbase}/releases/latest" \
      | python -c '
import json, sys
rel = json.load(sys.stdin)
for a in rel.get("assets", []):
    if a.get("name") == "irate_goose":
        d = a.get("digest") or ""
        print(d.replace("sha256:", "").strip())
        break
'
  )

  if [[ -z "${_digest}" ]]; then
    echo "ERROR: could not fetch SHA256 digest for irate_goose from GitHub release API" >&2
    return 1
  fi

  echo "${_digest}  ${srcdir}/irate_goose" | sha256sum -c -
}

package() {
  install -Dm755 "${srcdir}/irate_goose" \
    "${pkgdir}/usr/bin/irate_goose"

  # Source tarball extracts to ${_pkgbase}-main (latest branch) for assets.
  local _src
  _src="$(find "${srcdir}" -maxdepth 1 -type d -name "${_pkgbase}-*" | head -n1)"

  install -dm755 "${pkgdir}/usr/share/applications"
  sed -e "s|{EXEC}|/usr/bin/irate_goose|g" \
      -e "s|{VERSION}|${pkgver}|g" \
      -e "s|^Icon=.*|Icon=irate_goose|g" \
    "${_src}/data/barafu-irategoose.desktop.template" \
    > "${pkgdir}/usr/share/applications/irate_goose.desktop"

  install -Dm644 "${_src}/data/dev.barafu_albino.irate-goose.appdata.xml" \
    "${pkgdir}/usr/share/metainfo/dev.barafu_albino.irate-goose.appdata.xml"

  install -Dm644 "${_src}/data/IrateGoose256.png" \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/irate_goose.png"

  install -Dm644 "${_src}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
