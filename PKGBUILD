# Maintainer: Christian Pfeiffer <cpfeiffer at rev-crew dot info>
# shellcheck disable=SC2034,SC2154
# shellcheck shell=bash

pkgname=dotnet-system-data-sqlclient
_nugetid=System.Data.SqlClient
pkgver=4.9.1
pkgrel=3
pkgdesc="The legacy SQL Server data provider for .NET, System.Data.SqlClient (NuGet package)"
arch=(any)
url='https://github.com/dotnet/maintenance-packages'
license=(MIT)
_dotnetsdkver="10.0"
makedepends=(
  "dotnet-build-deps-$_dotnetsdkver"
  jq
)
# The commit the package was published from, and the official build of it, see the file version
# 4.900.126.11103 of its assemblies (Arcade encodes the date and build number in it)
_commit="84b081710c66cc560b77d4de38cee493c3a38e9d"
_officialbuildid="20260211.3"
source=("maintenance-packages-$_commit.tar.gz::$url/archive/$_commit.tar.gz")
sha512sums=('1aaf6686b04a0ef15dc6228bfa0d8026065bc6a2bffcaac0d26754b6e27b029c1d895d84891e896545c9d6460e71f0b760cbd609f4fb54bc66b350cb2a98eb30')
b2sums=('4aed705ecd4cad427cd7d1fd7ff1bbebcfa14cdf34d9a4ec1c9b90a1b92ed042dd244216b1599c45d92db9cee7753c7bfc73d784505dbc6e8340c42a49a4e580')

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
  # Arcade looks for a .NET installed into the repository otherwise, e.g. for the test host
  DOTNET_INSTALL_DIR="$(dirname "$(readlink -f /usr/bin/dotnet)")"
  export DOTNET_INSTALL_DIR

  # Package validation would need the previous release from nuget.org. The repository information
  # usually comes from git, which would find the repository this PKGBUILD is in instead.
  _build_arguments=(
    --configuration Release
    -p:EnablePackageValidation=false
    -p:RepositoryCommit="$_commit"
    -p:RepositoryUrl="$url"
    -p:SourceRevisionId="$_commit"
    -p:EnableSourceControlManagerQueries=false
  )
  # The source-built Arcade is a newer version than upstream's (8.x), keep its frameworks and use its
  # build tasks
  if [[ -f "$srcdir/arcade-version" ]]; then
    _build_arguments+=(
      -p:NetCurrent=net8.0
      -p:NetMinimum=net6.0
      -p:MicrosoftDotNetBuildTasksTargetFrameworkVersion="$(<"$srcdir/arcade-version")"
    )
  fi
}

# Arcade's packages, the build SDK of the repository
_arcadepackages=(
  Microsoft.DotNet.Arcade.Sdk
  Microsoft.DotNet.Build.Tasks.TargetFramework
  Microsoft.DotNet.XliffTasks
)

# Writes NuGet.config with the given feeds ($@, as key=url) for everything but Arcade, which is taken
# from the source-built artifacts if prepare() found it there, otherwise from Microsoft's dotnet-eng
# feed like upstream does
_nuget_config() {
  local _arcade=("${_arcadepackages[@]}") _local=() _feed
  local _dotneteng=("dotnet-eng=https://pkgs.dev.azure.com/dnceng/public/_packaging/dotnet-eng/nuget/v3/index.json")
  # dotnet-eng is among the given feeds for everything, or only used for Arcade
  if [[ " $* " == *" dotnet-eng="* ]]; then
    _dotneteng=()
    _arcade=()
  fi
  if [[ -f "$srcdir/arcade-version" ]]; then
    _local=("${_arcadepackages[@]}")
    _arcade=()
  fi
  {
    cat <<EOF
<?xml version="1.0" encoding="utf-8"?>
<configuration>
  <packageSources>
    <clear />
    <add key="dotnet-source-built" value="$srcdir/nuget-local" />
EOF
    for _feed in "${_dotneteng[@]}" "$@"; do
      echo "    <add key=\"${_feed%%=*}\" value=\"${_feed#*=}\" />"
    done
    echo '  </packageSources>'
    echo '  <packageSourceMapping>'
    echo '    <clear />'
    _nuget_mapping dotnet-source-built "${_local[@]}"
    _nuget_mapping dotnet-eng "${_arcade[@]}"
    for _feed in "$@"; do
      _nuget_mapping "${_feed%%=*}" '*'
    done
    echo '  </packageSourceMapping>'
    echo '</configuration>'
  } >NuGet.config
}

# Prints the package source mapping of the feed $1 for the package patterns $2..., if there are any
_nuget_mapping() {
  (($# > 1)) || return 0
  echo "    <packageSource key=\"$1\">"
  shift
  printf '      <package pattern="%s" />\n' "$@"
  echo '    </packageSource>'
}

prepare() {
  # Arcade comes from the .NET dotnet-build-deps-10.0 chooses: the source-built artifacts of Arch
  # Linux (dotnet-source-built-artifacts) with dotnet-build-deps-10.0, Microsoft's dotnet-eng feed
  # with dotnet-build-deps-10.0-bin.
  mkdir -p nuget-local
  local _artifacts _nupkg _version
  # Only its .NET's: those of other .NET versions share the folder
  for _artifacts in /usr/share/dotnet/source-built-artifacts/Private.SourceBuilt.Artifacts."$_dotnetsdkver".*.tar.gz; do
    [[ -f "$_artifacts" ]] || continue
    bsdtar -xf "$_artifacts" -C nuget-local "${_arcadepackages[@]/%/.*.nupkg}"
  done
  for _nupkg in nuget-local/Microsoft.DotNet.Arcade.Sdk.*.nupkg; do
    [[ -f "$_nupkg" ]] || continue
    _version="${_nupkg##*/Microsoft.DotNet.Arcade.Sdk.}"
    echo "${_version%.nupkg}" >arcade-version
  done

  # Upstream builds with the .NET 8 SDK. dotnet only works outside the repository until its
  # global.json is updated.
  local _sdkver _arcadever
  _sdkver=$(_dotnet_sdk)

  cd "maintenance-packages-$_commit" || exit
  # Upstream's NuGet.config, which has the feeds the tests need
  mv NuGet.config NuGet.config.upstream
  _arcadever=$(jq -r '."msbuild-sdks"."Microsoft.DotNet.Arcade.Sdk"' global.json)
  [[ -f "$srcdir/arcade-version" ]] && _arcadever=$(<"$srcdir/arcade-version")
  jq --arg sdk "$_sdkver" --arg arcade "$_arcadever" \
    '.sdk.version = $sdk | .tools.dotnet = $sdk | ."msbuild-sdks"."Microsoft.DotNet.Arcade.Sdk" = $arcade' \
    global.json >global.json.new
  mv global.json.new global.json
  # ApiCompat is only needed for package validation
  sed -i '/<GlobalPackageReference Include="Microsoft.DotNet.ApiCompat.Task"/d' Directory.Packages.props
}

build() {
  _dotnet_env
  cd "maintenance-packages-$_commit" || exit
  # Versions as in the official build. The assemblies are public signed with Microsoft's key, giving
  # them the same strong name as upstream's.
  _nuget_config "nuget.org=https://api.nuget.org/v3/index.json"
  dotnet pack "src/$_nugetid/src/$_nugetid.csproj" "${_build_arguments[@]}" \
    -p:OfficialBuildId="$_officialbuildid" -p:DotNetFinalVersionKind=release --output "$srcdir/nupkg"
}

check() {
  _dotnet_env
  cd "maintenance-packages-$_commit" || exit
  # A temp folder of their own, so files with fixed names that another user's build left in /tmp
  # can't get in the way. It stays in /tmp rather than $srcdir, as .NET's named pipes are sockets in
  # it, whose paths can't be longer than 108 bytes.
  local _test_tmp
  _test_tmp=$(mktemp -d)
  local -x TMPDIR="$_test_tmp"
  # The tests need packages from the feeds upstream uses
  local _feeds=()
  mapfile -t _feeds < <(sed -n -E 's|.*<add key="([^"]+)" value="(https[^"]+)".*|\1=\2|p' NuGet.config.upstream)
  _nuget_config "${_feeds[@]}" "nuget.org=https://api.nuget.org/v3/index.json"
  # Only the build for Unix and the newest .NET, the test runner doesn't support .NET 6 anymore. The
  # newer analyzers of the .NET 10 SDK warn about the test tools, which is an error upstream.
  # xunit.runner.visualstudio 2.x, like upstream's Arcade 8 has, instead of the 3.x of the
  # source-built Arcade: 3.x serialises the test cases, and the SkippedTestCase of XUnitExtensions
  # 8.x reads its skip reason back only after the base class has asked for it, so the
  # ConditionalFact tests run anyway, e.g. the ones that need a SQL Server (TEST_TCP_CONN_STR).
  # Fixed in XUnitExtensions 10.x (https://github.com/dotnet/arcade/pull/15667), not backported to
  # 8.x: drop XUnitRunnerVisualStudioVersion once upstream's MicrosoftDotNetXUnitExtensionsVersion
  # (eng/Versions.props, with its Arcade) is 10.x or newer.
  DOTNET_ROLL_FORWARD=Major dotnet test "src/$_nugetid/tests/$_nugetid.Tests.csproj" "${_build_arguments[@]}" \
    -p:TargetFrameworks=net8.0-unix -p:TreatWarningsAsErrors=false -p:XUnitRunnerVisualStudioVersion=2.8.2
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
  install -Dm644 "maintenance-packages-$_commit/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/"

  _check_prebuilt "$srcdir/nuget"
}
