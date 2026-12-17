# Maintainer: Christian Pfeiffer <cpfeiffer at rev-crew dot info>
# shellcheck disable=SC2034,SC2154
# shellcheck shell=bash

pkgname=dotnet-tomlyn
pkgver=0.20.0
pkgrel=1
pkgdesc="TOML parser, validator and authoring library for .NET (NuGet packages)"
arch=(any)
url='https://github.com/xoofx/Tomlyn'
license=(BSD-2-Clause)
_dotnetsdkver="10.0"
makedepends=(
  "dotnet-build-deps-$_dotnetsdkver"
  git
)
# toml-test: the TOML test suite the tests run, a submodule (ext/toml-test)
_tomltestcommit=4f6d38300ca184205490204812fc26fdfe7b5e45
source=("git+$url.git#tag=$pkgver"
  "git+https://github.com/toml-lang/toml-test.git#commit=$_tomltestcommit")
sha512sums=('c734c7b63a593a1a65d088c31a9ad50467a0bf1d4d4e18d776b2d75c67d988601f8df9eeac305717416fa3f3b87aaf8ee4864a98e5d5c6991e7db03af0e14eca'
  'ee8bdd1abb71833fd0278cd3202079032b2baa13ab2ff32301e88e11563b79cd8cd2d6c919abc43303143c35c5a285de12cbc8e19cf00c49a1971a4806c058fe')
b2sums=('5e19682981ae5d2aca866ccd7f159716330377c1a5711f25a8fa47bec18b821422a7ca5d42b82443960ec3a16e9a392491392e0d0d2c805b4797ee670c48f5b7'
  '1cbcfbb784dec807aed6e6e04229150a4b41b81e0ec30049fef1144eca8f58ad6698ba0645cd4547553613ff1795f78f26a28ff56e3e3f593689a262595e8cba')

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

  # The version is set like upstream's MinVer setup (src/Tomlyn/Tomlyn.props) does it: the minor
  # version counts as the major one while that is 0
  _build_arguments=(
    --configuration Release
    -p:Version="$pkgver"
    -p:AssemblyVersion="${pkgver%.*}.0"
    -p:FileVersion="$pkgver.0"
    -p:ContinuousIntegrationBuild=true
  )
}

prepare() {
  # The SDK to build with (_dotnet_sdk), for dotnet anywhere in $srcdir
  printf '{ "sdk": { "version": "%s", "rollForward": "latestPatch" } }\n' "$(_dotnet_sdk)" >"$srcdir/global.json"
  cd Tomlyn || exit
  # Pins an SDK we don't have
  rm src/global.json
  # MinVer is a prebuilt tool that derives the version from git, it's passed in build() instead.
  # Source link isn't needed for this build.
  sed -i -e '/<PackageReference Include="MinVer"/,/<\/PackageReference>/d' \
    -e '/Microsoft.SourceLink.GitHub/d' \
    -e '/<Target Name="PatchVersion"/,/<\/Target>/d' \
    src/Tomlyn/Tomlyn.props
  # The tests for the installed .NET only, upstream's for .NET 8, whose runtime isn't needed
  sed -i "s|<TargetFrameworks Condition=\"'\$(OS)' != 'Windows_NT'\">net8.0<|<TargetFrameworks Condition=\"'\$(OS)' != 'Windows_NT'\">net$_dotnetsdkver<|" \
    src/Tomlyn.Tests/Tomlyn.Tests.csproj
  git submodule init ext/toml-test
  git config submodule.ext/toml-test.url "$srcdir/toml-test"
  # --force: on a rebuild makepkg only resets the main checkout, the submodules would keep the
  # previous build's changes
  git -c protocol.file.allow=always submodule update --force ext/toml-test
}

build() {
  _dotnet_env
  cd Tomlyn || exit
  dotnet pack src/Tomlyn/Tomlyn.csproj "${_build_arguments[@]}" -p:IncludeSymbols=false --output "$srcdir/nupkg"
}

check() {
  _dotnet_env
  cd Tomlyn || exit
  # A temp folder of their own, so files with fixed names that another user's build left in /tmp
  # can't get in the way. It stays in /tmp rather than $srcdir, as .NET's named pipes are sockets in
  # it, whose paths can't be longer than 108 bytes.
  local _test_tmp
  _test_tmp=$(mktemp -d)
  local -x TMPDIR="$_test_tmp"
  dotnet test src/Tomlyn.Tests/Tomlyn.Tests.csproj "${_build_arguments[@]}" --framework "net$_dotnetsdkver"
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
  install -Dm644 "$srcdir/nupkg/Tomlyn.$pkgver.nupkg" -t "$pkgdir/usr/share/nuget/packages/"
  install -Dm644 Tomlyn/license.txt -t "$pkgdir/usr/share/licenses/$pkgname/"

  _check_prebuilt "$srcdir/nuget"
}
