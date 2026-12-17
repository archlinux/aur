# Maintainer: Christian Pfeiffer <cpfeiffer at rev-crew dot info>
# shellcheck disable=SC2034,SC2154
# shellcheck shell=bash

pkgname=dotnet-yamldotnet
pkgver=18.1.1
pkgrel=1
pkgdesc="YAML library for .NET (NuGet packages)"
arch=(any)
url='https://github.com/aaubry/YamlDotNet'
license=(MIT)
_dotnetsdkver="10.0"
makedepends=(
  "dotnet-build-deps-$_dotnetsdkver"
  git
)
# yaml-test-suite: the YAML test suite the spec tests run, a submodule (YamlDotNet.Test/yaml-test-suite)
_yamltestsuitecommit=6e6c296ae9c9d2d5c4134b4b64d01b29ac19ff6f
source=("git+$url.git#tag=v$pkgver"
  "git+https://github.com/yaml/yaml-test-suite.git#commit=$_yamltestsuitecommit")
sha512sums=('c55e35b1c5adae59d68e4667b3ada59361993fff16d6d83b7c8b76809d6324a42682b59a051ecbef1de58a51cd744235275b20fb15f28944a4d346abb4dabaae'
  '98910241a52f9a5700a6c3b4e000bfb7d3096aad7e668b98a6f0407899f633cbbea4853680e55e1249489d833b32bd671dc7ec6dd5796e11514be99f07777c5a')
b2sums=('7bd3ba6f9b3b02585207f0eaf0936469581dd7cd8126a7c19490568bec214ce1bc780db77689081bde7b1d9869902c5fc27116823fc82b3a6cd689f2b7087803'
  '63d603bb657770e91f236c4891d12f297360a1f374eae97f0cd2d6a870cdedaa84200efafd36951f69e073c6eba6d58c7bcfab89584c7e50644d6b352594a368')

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

  _build_arguments=(
    --configuration Release
    -p:ContinuousIntegrationBuild=true
  )
}

prepare() {
  # The SDK to build with (_dotnet_sdk), for dotnet anywhere in $srcdir
  printf '{ "sdk": { "version": "%s", "rollForward": "latestPatch" } }\n' "$(_dotnet_sdk)" >"$srcdir/global.json"
  cd YamlDotNet || exit
  # The version, as upstream's release build (tools/build, SetMetadata) writes it from GitVersion
  sed -e "s/<%assemblyVersion%>/${pkgver%%.*}.0.0.0/" \
    -e "s/<%assemblyFileVersion%>/$pkgver.0/" \
    -e "s/<%assemblyInformationalVersion%>/$pkgver/" \
    YamlDotNet/Properties/AssemblyInfo.template >YamlDotNet/Properties/AssemblyInfo.cs
  # The .NET Framework build would need prebuilt reference assemblies
  sed -i 's|;net47</TargetFrameworks>|</TargetFrameworks>|' YamlDotNet/YamlDotNet.csproj
  git submodule init YamlDotNet.Test/yaml-test-suite
  git config submodule.YamlDotNet.Test/yaml-test-suite.url "$srcdir/yaml-test-suite"
  # --force: on a rebuild makepkg only resets the main checkout, the submodules would keep the
  # previous build's changes
  git -c protocol.file.allow=always submodule update --force YamlDotNet.Test/yaml-test-suite
}

build() {
  _dotnet_env
  cd YamlDotNet || exit
  dotnet pack YamlDotNet/YamlDotNet.csproj "${_build_arguments[@]}" -p:PackageVersion="$pkgver" \
    -p:IncludeSymbols=false --output "$srcdir/nupkg"
}

check() {
  _dotnet_env
  cd YamlDotNet || exit
  # A temp folder of their own, so files with fixed names that another user's build left in /tmp
  # can't get in the way. It stays in /tmp rather than $srcdir, as .NET's named pipes are sockets in
  # it, whose paths can't be longer than 108 bytes.
  local _test_tmp
  _test_tmp=$(mktemp -d)
  local -x TMPDIR="$_test_tmp"
  dotnet test YamlDotNet.Test/YamlDotNet.Test.csproj "${_build_arguments[@]}" --framework "net$_dotnetsdkver"
  rm -rf "${_test_tmp:?}"
}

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
  install -Dm644 "$srcdir/nupkg/YamlDotNet.$pkgver.nupkg" -t "$pkgdir/usr/share/nuget/packages/"
  install -Dm644 YamlDotNet/LICENSE.txt YamlDotNet/LICENSE-libyaml -t "$pkgdir/usr/share/licenses/$pkgname/"

  _check_prebuilt "$srcdir/nuget"
}
