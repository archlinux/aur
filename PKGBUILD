# Maintainer: Christian Pfeiffer <cpfeiffer at rev-crew dot info>
# shellcheck disable=SC2034,SC2154
# shellcheck shell=bash

pkgname=dotnet-markdig
pkgver=1.6.0
pkgrel=1
pkgdesc="Fast, powerful, CommonMark compliant, extensible Markdown processor for .NET (NuGet packages)"
arch=(any)
url='https://github.com/xoofx/markdig'
license=(BSD-2-Clause)
_dotnetsdkver="10.0"
makedepends=(
  "dotnet-build-deps-$_dotnetsdkver"
  git
)
source=("git+$url.git#tag=$pkgver")
sha512sums=('50718d39983d48ec7b5400033fb5dc6e4e4a0b27be0fa3f1258e8ece6165da65cdfae092208c9106e72ff079a270ad61b71fe4a4a1106e2f60b3b13ea020e35f')
b2sums=('6aabc1c511308f384448a928b5f2eec2e281fb2d5b9f668c38582a544a216d157bb4470a564eadb84edbcf5069079df01ebd18a06ce46c17f68914cdbbe0abf9')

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

  # The version is set like upstream's MinVer setup (src/Markdig/Markdig.targets) does it
  _build_arguments=(
    --configuration Release
    -p:Version="$pkgver"
    -p:AssemblyVersion="${pkgver%.*}.0.0"
    -p:FileVersion="$pkgver.0"
    -p:ContinuousIntegrationBuild=true
  )
}

prepare() {
  # The SDK to build with (_dotnet_sdk), for dotnet anywhere in $srcdir
  printf '{ "sdk": { "version": "%s", "rollForward": "latestPatch" } }\n' "$(_dotnet_sdk)" >"$srcdir/global.json"
  cd markdig || exit
  # Pins an SDK we don't have
  rm src/global.json
  # MinVer is a prebuilt tool that derives the version from git, it's passed in build() instead.
  # The .NET Framework build would need prebuilt reference assemblies.
  sed -i -e '/<PackageReference Include="MinVer">/,/<\/PackageReference>/d' \
    -e '/<Target Name="PatchVersion"/,/<\/Target>/d' \
    -e 's|<TargetFrameworks>net462;|<TargetFrameworks>|' \
    src/Markdig/Markdig.targets
}

build() {
  _dotnet_env
  cd markdig || exit
  # Markdig.Signed is the same library, strong named with the key in its folder
  local _project
  for _project in Markdig Markdig.Signed; do
    dotnet pack "src/$_project/$_project.csproj" "${_build_arguments[@]}" \
      -p:IncludeSymbols=false --output "$srcdir/nupkg"
  done
}

check() {
  _dotnet_env
  cd markdig || exit
  # A temp folder of their own, so files with fixed names that another user's build left in /tmp
  # can't get in the way. It stays in /tmp rather than $srcdir, as .NET's named pipes are sockets in
  # it, whose paths can't be longer than 108 bytes.
  local _test_tmp
  _test_tmp=$(mktemp -d)
  local -x TMPDIR="$_test_tmp"
  dotnet test src/Markdig.Tests/Markdig.Tests.csproj "${_build_arguments[@]}" --framework "net$_dotnetsdkver"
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
  install -Dm644 "$srcdir"/nupkg/{Markdig,Markdig.Signed}."$pkgver".nupkg \
    -t "$pkgdir/usr/share/nuget/packages/"
  install -Dm644 markdig/license.txt -t "$pkgdir/usr/share/licenses/$pkgname/"

  _check_prebuilt "$srcdir/nuget"
}
