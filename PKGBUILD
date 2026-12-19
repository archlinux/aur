# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=ghidra-extension-hexagon-bin
pkgver=0.10.0_12.2
pkgrel=1
pkgdesc="Qualcomm Hexagon QDSP6 processor for Ghidra"
arch=('any')
url="https://github.com/CUB3D/ghidra-hexagon-sleigh"
license=('GPL-3.0-only')
depends=('ghidra')

# Upstream builds one extension per Ghidra version and names it
# ghidra_<Ghidra version>_PUBLIC_<build date>_Hexagon_U.zip, so pkgver carries both
# the upstream release and the Ghidra version it was built for:
# <release>_<Ghidra version>. The build date is in no version string and changes
# with every release; when it is stale the download fails instead of silently
# packaging an extension for the wrong Ghidra.
_asset_date=20261104

source=("hexagon-${pkgver}.zip::${url}/releases/download/v${pkgver%%_*}/ghidra_${pkgver#*_}_PUBLIC_${_asset_date}_Hexagon_U.zip")
sha256sums=('a93e45917317daee04fafc08a0fb332cc3e3f572efa2112086f0cce72a1c9f9f')

# Reports <release>_<Ghidra version> for the newest release shipping an extension for
# the Ghidra in the repos. Ghidra flags an extension whose declared version is not its
# own, so a release with no asset for that Ghidra is not packageable and the current
# version is reported until one appears.
latestver() {
  local ghidra_version
  ghidra_version=$(pacman -Si ghidra 2>/dev/null | awk '/^Version/{print $3; exit}' | sed 's/-.*//')
  [ -n "${ghidra_version}" ] || return 1
  curl -fsSL "https://api.github.com/repos/CUB3D/ghidra-hexagon-sleigh/releases?per_page=100" |
    python3 -c '
import json, re, sys

ghidra_version, current = sys.argv[1], sys.argv[2]
asset = re.compile(r"ghidra_%s_PUBLIC_[0-9]+_Hexagon_U\.zip" % re.escape(ghidra_version))
for release in json.load(sys.stdin):
    if release.get("draft") or release.get("prerelease"):
        continue
    tag = release.get("tag_name", "")
    if not re.fullmatch(r"v[0-9]+(\.[0-9]+)+", tag):
        continue
    if any(asset.fullmatch(a["name"]) for a in release.get("assets", [])):
        print("%s_%s" % (tag[1:], ghidra_version))
        break
else:
    print(current)
' "${ghidra_version}" "${pkgver}"
}

build() {
  local target="${pkgver#*_}" installed declared
  installed=$(sed -n 's/^application.version=//p' /opt/ghidra/Ghidra/application.properties)
  if [ "${installed}" != "${target}" ]; then
    error "Ghidra ${target} is required but ${installed} is installed; pick a release built for it"
    return 1
  fi
  declared=$(sed -n 's/^version=//p' Hexagon_U/extension.properties)
  if [ "${declared}" != "${target}" ]; then
    error "the extension declares Ghidra ${declared}, not ${target}; fix pkgver"
    return 1
  fi
  if ! compgen -G 'Hexagon_U/data/languages/*.sla' > /dev/null; then
    /opt/ghidra/support/sleigh -a Hexagon_U/data/languages
    chmod 644 Hexagon_U/data/languages/*.sla
  fi
}

package() {
  install -d "${pkgdir}/opt/ghidra/Ghidra/Extensions"
  cp -a Hexagon_U "${pkgdir}/opt/ghidra/Ghidra/Extensions/"
  # The Gradle wrapper is build scaffolding; Ghidra never runs Gradle.
  rm -rf "${pkgdir}/opt/ghidra/Ghidra/Extensions/Hexagon_U/gradle"
}
