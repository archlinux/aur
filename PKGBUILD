# Maintainer: Selene0623 <24740306+Selene0623@users.noreply.github.com>

_pkgname=IrateGoose
pkgname=irate_goose-bin
pkgver=1.3.0
pkgrel=2
pkgdesc="GUI to configure virtual surround sound capabilities of PipeWire (prebuilt release binary)"
arch=('x86_64')
url="https://github.com/Barafu/IrateGoose"
license=('MIT')
depends=('pipewire' 'libdbus' 'xdg-desktop-portal' 'gtk3' 'libx11' 'libxcb')
makedepends=('curl' 'python')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!strip')

# Resolve latest release and published checksums from GitHub (same release/API page).
_release_json=$(curl -fsSL "https://api.github.com/repos/Barafu/${_pkgname}/releases/latest")
_latest_tag=$(printf '%s\n' "${_release_json}" | python -c 'import json,sys; print(json.load(sys.stdin)["tag_name"])')
pkgver=${_latest_tag#v}

source_x86_64=("${pkgname}-${pkgver}::${url}/releases/download/${_latest_tag}/irate_goose")
source=("${_pkgname}-${pkgver}.tar.gz::${url}/archive/${_latest_tag}.tar.gz")

_bin_sha256=$(printf '%s\n' "${_release_json}" | python -c '
import json, sys
rel = json.load(sys.stdin)
for a in rel.get("assets", []):
    if a.get("name") == "irate_goose":
        print((a.get("digest") or "").replace("sha256:", "").strip())
        break
')
# No published digest for source archives; compute from the versioned tag tarball.
_tar_sha256=$(curl -fsSL "${url}/archive/${_latest_tag}.tar.gz" | sha256sum | awk '{print $1}')

if [[ -z "${_bin_sha256}" || -z "${_tar_sha256}" ]]; then
  echo "ERROR: failed to resolve checksums from GitHub release" >&2
  return 1 2>/dev/null || exit 1
fi

sha256sums_x86_64=("${_bin_sha256}")
sha256sums=("${_tar_sha256}")

package() {
  install -Dm755 "${srcdir}/${pkgname}-${pkgver}" \
    "${pkgdir}/usr/bin/irate_goose"

  local _src="${srcdir}/${_pkgname}-${pkgver}"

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
