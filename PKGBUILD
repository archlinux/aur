# Maintainer: Christian Pfeiffer <cpfeiffer at rev-crew dot info>
# shellcheck disable=SC2034,SC2154
# shellcheck shell=bash

pkgname=dotnet-mediatr-12
pkgver=12.5.0
# version: the MediatR.Contracts of MediatR 12
_contractsver=2.0.1
pkgrel=2
pkgdesc="Simple mediator implementation in .NET, MediatR 12 and MediatR.Contracts (NuGet packages)"
arch=(any)
url='https://github.com/jbogard/MediatR'
license=(Apache-2.0)
_dotnetsdkver="10.0"
makedepends=(
  "dotnet-build-deps-$_dotnetsdkver"
)
# MediatR 13 and later come under the Reciprocal Public License or a commercial licence instead of
# Apache 2.0, so this packages the last release of MediatR 12.
# The commit it was published from. MediatR.Contracts 2.0.1 was published from an earlier commit,
# only its project file changed since.
_commit="8a64581e2570e7410c5f44835d9ea112beccbe6b"
source=("MediatR-$_commit.tar.gz::$url/archive/$_commit.tar.gz")
sha512sums=('9923173eb9f1225c0535294cd4eff087440acdde2861c3a68182d9badc9e4c2312d69e0981404d31c97df652dc6cca1116f87cc5f8d8a6defe5ea1c116270809')
b2sums=('7b4b97f6bf51ab9d32c48b624be2a26f3a000b6a6ef49df83dd46e7ea31a591bd45afc88f5f3d32daeb8fed7175014035feec70afa35d5318a5633a805dd9420')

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

  # The repository information usually comes from git, which would find the repository this PKGBUILD
  # is in instead. The runtime packages from the source-built artifacts are newer than the versions
  # referenced (NU1603).
  # NuGet's audit warnings about vulnerable packages stay warnings as well (NU1901 to NU1904): it
  # flags .NET's own packages until Arch Linux's .NET has the fix, which comes with the installed
  # runtime, not with what a library is built against. They come from the environment rather than
  # -p:, as a global property would replace the projects' own WarningsNotAsErrors, which they extend.
  export WarningsNotAsErrors='NU1603;NU1901;NU1902;NU1903;NU1904'
  _build_arguments=(
    --configuration Release
    -p:SourceRevisionId="$_commit"
    -p:EnableSourceControlManagerQueries=false
    -p:RepositoryType=git
    -p:RepositoryCommit="$_commit"
    -p:RepositoryUrl="$url"
    -p:IncludeSymbols=false
  )
  # MinVer computes the version of MediatR from the git tag
  _mediatr_arguments=(
    -p:MinVerSkip=true
    -p:Version="$pkgver"
    -p:AssemblyVersion="${pkgver%%.*}.0.0.0"
    -p:FileVersion="$pkgver.0"
  )
}

# .NET runtime packages MediatR is built against
_runtimepackages=(
  Microsoft.Bcl.AsyncInterfaces
  Microsoft.Extensions.DependencyInjection.Abstractions
)

# Writes NuGet.Config with the feed $1 (as key=url) for everything but MediatR.Contracts, which is
# built first, and the runtime packages, which are taken from the source-built artifacts if prepare()
# found them there and $2 isn't "tests"
_nuget_config() {
  local _package
  {
    cat <<EOF
<?xml version="1.0" encoding="utf-8"?>
<configuration>
  <packageSources>
    <clear />
    <add key="mediatr" value="$srcdir/nupkg" />
    <add key="dotnet-source-built" value="$srcdir/nuget-local" />
    <add key="${1%%=*}" value="${1#*=}" />
  </packageSources>
  <packageSourceMapping>
    <clear />
    <packageSource key="mediatr">
      <package pattern="MediatR.Contracts" />
    </packageSource>
EOF
    if [[ -f "$srcdir/runtime-packages" && "${2-}" != tests ]]; then
      echo '    <packageSource key="dotnet-source-built">'
      for _package in "${_runtimepackages[@]}"; do
        echo "      <package pattern=\"$_package\" />"
      done
      echo '    </packageSource>'
    fi
    cat <<EOF
    <packageSource key="${1%%=*}">
      <package pattern="*" />
    </packageSource>
  </packageSourceMapping>
</configuration>
EOF
  } >NuGet.Config
}

prepare() {
  # The SDK to build with (_dotnet_sdk), for dotnet anywhere in $srcdir
  printf '{ "sdk": { "version": "%s", "rollForward": "latestPatch" } }\n' "$(_dotnet_sdk)" >"$srcdir/global.json"
  # The runtime packages come from the .NET dotnet-build-deps-10.0 chooses, so the build never mixes
  # two builds of .NET: the source-built artifacts of Arch Linux (dotnet-source-built-artifacts)
  # with dotnet-build-deps-10.0, Microsoft's build from nuget.org with dotnet-build-deps-10.0-bin.
  mkdir -p nuget-local nupkg
  local _artifacts
  # Only its .NET's: those of other .NET versions share the folder
  for _artifacts in /usr/share/dotnet/source-built-artifacts/Private.SourceBuilt.Artifacts."$_dotnetsdkver".*.tar.gz; do
    [[ -f "$_artifacts" ]] || continue
    bsdtar -xf "$_artifacts" -C nuget-local "${_runtimepackages[@]/%/.*.nupkg}"
    touch runtime-packages
  done

  cd "MediatR-$_commit" || exit
  _nuget_config "nuget.org=https://api.nuget.org/v3/index.json"
}

build() {
  _dotnet_env
  cd "MediatR-$_commit" || exit
  # The assemblies are signed with the key in the repository, giving them the same strong names as
  # upstream's
  dotnet pack src/MediatR.Contracts/MediatR.Contracts.csproj "${_build_arguments[@]}" --output "$srcdir/nupkg"
  dotnet pack src/MediatR/MediatR.csproj "${_build_arguments[@]}" "${_mediatr_arguments[@]}" \
    --output "$srcdir/nupkg"
}

check() {
  _dotnet_env
  cd "MediatR-$_commit" || exit
  # A temp folder of their own, so files with fixed names that another user's build left in /tmp
  # can't get in the way. It stays in /tmp rather than $srcdir, as .NET's named pipes are sockets in
  # it, whose paths can't be longer than 108 bytes.
  local _test_tmp
  _test_tmp=$(mktemp -d)
  local -x TMPDIR="$_test_tmp"
  # Lamar, which the tests use, needs the runtime packages of .NET 8 from nuget.org, so MediatR is
  # restored (NuGet doesn't notice the changed package source mapping) and built again against them
  _nuget_config "nuget.org=https://api.nuget.org/v3/index.json" tests
  dotnet build test/MediatR.Tests/MediatR.Tests.csproj "${_build_arguments[@]}" "${_mediatr_arguments[@]}" \
    --force --no-incremental
  # The test runner targets .NET 8
  DOTNET_ROLL_FORWARD=Major dotnet test test/MediatR.Tests/MediatR.Tests.csproj "${_build_arguments[@]}" \
    "${_mediatr_arguments[@]}" --no-build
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
  install -Dm644 "$srcdir/nupkg/MediatR.$pkgver.nupkg" "$srcdir/nupkg/MediatR.Contracts.$_contractsver.nupkg" \
    -t "$pkgdir/usr/share/nuget/packages/"
  install -Dm644 "MediatR-$_commit/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/"

  _check_prebuilt "$srcdir/nuget"
}
