# Maintainer: Christian Pfeiffer <cpfeiffer at rev-crew dot info>
# shellcheck disable=SC2034,SC2154
# shellcheck shell=bash

pkgname=dotnet-jsonpointer-net-5
_nugetid=JsonPointer.Net
pkgver=5.3.1
pkgrel=2
pkgdesc="JSON Pointer built on System.Text.Json, 5.x (NuGet package)"
arch=(any)
url='https://github.com/json-everything/json-everything'
license=(MIT)
provides=("dotnet-jsonpointer-net=$pkgver")
# Dependencies of the NuGet package
depends=(
  dotnet-humanizer-core-2
  dotnet-json-more-net-2
)
_dotnetsdkver="10.0"
makedepends=(
  "dotnet-build-deps-$_dotnetsdkver"
  git
)
# 5.x is the last version line published under the MIT licence alone, later releases on nuget.org come
# with the Open Source Maintenance Fee EULA (OSMFEULA.txt in the repository). It's what JsonSchema.Net 7.x
# (dotnet-jsonschema-net-7) needs, the version PowerShell uses. 5.3.1 wasn't tagged, this is the commit
# it was published from. Json.More.Net is built from this commit as well, like upstream does.
_commit="af4b9eaf34b783cdb51e2607ae7fddedb0664b41"
source=("json-everything::git+$url.git#commit=$_commit")
sha512sums=('2efbd8bc89545fd23c6b5710880c99ab7e46fb7e3ac348bac34ffcb6a7bcea5454c6f4fdb85bdc3ea14240e880202d843935d7712693fbc9783ed6d4c8bbef40')
b2sums=('3435dc951551c84ba276c65288e96618a0321beccfb5c4a42f09e28131976a6b876e535885c9817c865eb1e090d729ddef79c192e83cdd092a994320ed64dff3')

# Restores Humanizer.Core from the system feed, everything else from nuget.org
_nuget_config() {
  cat >nuget.config <<EOF
<?xml version="1.0" encoding="utf-8"?>
<configuration>
  <packageSources>
    <clear />
    <add key="dotnet-packages" value="/usr/share/nuget/packages" />
    <add key="nuget.org" value="https://api.nuget.org/v3/index.json" />
  </packageSources>
  <packageSourceMapping>
    <clear />
    <packageSource key="dotnet-packages">
      <package pattern="Humanizer.Core" />
    </packageSource>
    <packageSource key="nuget.org">
      <package pattern="*" />
    </packageSource>
  </packageSourceMapping>
</configuration>
EOF
}

# The .NET SDK to build with: the one the installed selector names (dotnet-build-deps-10.0, or its
# -bin variant), whose version is its SDK's (10.0.14.sdk114 for 10.0.114), rather than the newest one
# installed, which dotnet would take, e.g. a .NET 11 next to .NET 10. Without a selector (makepkg -d,
# or a package the selectors depend on), the newest SDK of .NET $_dotnetsdkver.
_dotnet_sdk() {
  local _ver
  _ver=$({ pacman -Q "dotnet-build-deps-$_dotnetsdkver" "dotnet-build-deps-$_dotnetsdkver-bin" 2>/dev/null || true; } |
    awk '{ print $2; exit }')
  if [[ -n "$_ver" ]]; then
    _ver=${_ver%-*}
    echo "${_ver%.*.sdk*}.${_ver##*.sdk}"
  else
    dotnet --list-sdks | sed -n -E "s/^(${_dotnetsdkver//./\\.}\.[0-9]+) .*/\1/p" | sort -V | tail -n 1
  fi
}

_dotnet_env() {
  export NUGET_PACKAGES="$srcdir/nuget"
  export DOTNET_CLI_HOME="$srcdir/dotnet-home"
  export DOTNET_CLI_TELEMETRY_OPTOUT=1
  export DOTNET_NOLOGO=1
}

prepare() {
  # The SDK to build with (_dotnet_sdk), for dotnet anywhere in $srcdir
  printf '{ "sdk": { "version": "%s", "rollForward": "latestPatch" } }\n' "$(_dotnet_sdk)" >"$srcdir/global.json"
  cd json-everything || exit
  # Source link isn't needed for this build
  find src -name '*.csproj' -exec sed -i '/Microsoft.SourceLink.GitHub/d' {} +
  _nuget_config
}

build() {
  _dotnet_env
  cd json-everything || exit
  # Build first like upstream's publish workflow, the project sets GeneratePackageOnBuild, which
  # conflicts with dotnet pack building it
  dotnet build src/JsonPointer/JsonPointer.csproj --configuration Release -p:ContinuousIntegrationBuild=true
  dotnet pack src/JsonPointer/JsonPointer.csproj --configuration Release --no-build -p:IncludeSymbols=false --output "$srcdir/nupkg"
}

check() {
  _dotnet_env
  cd json-everything || exit
  # A temp folder of their own, so files with fixed names that another user's build left in /tmp
  # can't get in the way. It stays in /tmp rather than $srcdir, as .NET's named pipes are sockets in
  # it, whose paths can't be longer than 108 bytes.
  local _test_tmp
  _test_tmp=$(mktemp -d)
  local -x TMPDIR="$_test_tmp"
  # There's no test build for net10.0, run the one for net9.0 on the current runtime
  DOTNET_ROLL_FORWARD=Major dotnet test src/JsonPointer.Tests/JsonPointer.Tests.csproj --configuration Release \
    --framework net9.0
  rm -rf "${_test_tmp:?}"
}

# Fails if a binary in $pkgdir, also inside the .nupkg files there, is identical to one of the packages
# restored from a remote feed like nuget.org into $1, so no prebuilt binary slips in instead of one built
# from source
_check_prebuilt() {
  local _extracted="$srcdir/check-prebuilt" _metadata _file _hash _found=0
  local _binaries=(-type f '(' -name '*.dll' -o -name '*.exe' -o -name '*.so' -o -name '*.so.*' -o -name '*.dylib' ')')
  local -A _prebuilt=()
  while IFS= read -r -d '' _metadata; do
    grep -qE '"source": *"https?://' "$_metadata" || continue
    while IFS= read -r -d '' _file; do
      _prebuilt[$(sha256sum <"$_file")]="${_file#"$1"/}"
    done < <(find "${_metadata%/*}" "${_binaries[@]}" -print0)
  done < <(find "$1" -name .nupkg.metadata -print0)

  rm -rf "$_extracted"
  mkdir -p "$_extracted"
  while IFS= read -r -d '' _file; do
    mkdir -p "$_extracted/${_file#"$pkgdir"/}"
    bsdtar -xf "$_file" -C "$_extracted/${_file#"$pkgdir"/}"
  done < <(find "$pkgdir" -type f -name '*.nupkg' -print0)
  while IFS= read -r -d '' _file; do
    _hash=$(sha256sum <"$_file")
    if [[ -v "_prebuilt[$_hash]" ]]; then
      echo "Prebuilt binary: ${_file#"$_extracted"/} is ${_prebuilt[$_hash]}" >&2
      _found=1
    fi
  done < <(find "$pkgdir" "$_extracted" "${_binaries[@]}" -print0)
  rm -rf "$_extracted"
  return "$_found"
}

package() {
  install -Dm644 "$srcdir/nupkg/$_nugetid.$pkgver.nupkg" -t "$pkgdir/usr/share/nuget/packages/"
  install -Dm644 json-everything/LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"

  _check_prebuilt "$srcdir/nuget"
}
