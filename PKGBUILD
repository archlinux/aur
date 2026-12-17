# Maintainer: Christian Pfeiffer <cpfeiffer at rev-crew dot info>
# shellcheck disable=SC2034,SC2154
# shellcheck shell=bash

# For the current .NET of Arch Linux (dotnet-sdk), like Arch Linux's dotnet-core: the package of
# dotnet-build-deps, which stands in for the versioned one of its version (provides). It moves on with
# the next .NET; the versioned package of an earlier one has a PKGBUILD of its own
# (dotnet-source-build-reference-packages-10.0), like dotnet-core-10.0.
_dotnetsdkver="11.0"
pkgname=dotnet-source-build-reference-packages
# The version of the source-built .NET SDK whose sources (the VMR) the commit is taken from
pkgver=11.0.101
pkgrel=1
pkgdesc="Reference, targeting and text-only NuGet packages of .NET's source build (SBRP), e.g. NETStandard.Library"
arch=(any)
url='https://github.com/dotnet/source-build-assets'
license=(MIT)
# Arcade, the MSBuild SDKs and ILAsm come from the source-built .NET $_dotnetsdkver, which Arch Linux's
# current one provides
makedepends=(
  "dotnet-sdk-$_dotnetsdkver"
  "dotnet-source-built-artifacts-$_dotnetsdkver"
)
provides=("$pkgname-$_dotnetsdkver=$pkgver")
conflicts=("$pkgname-$_dotnetsdkver")
# The commit of src/source-build-assets in the VMR (dotnet/dotnet, src/source-manifest.json) of the
# tag v$pkgver. The repository was renamed from source-build-reference-packages.
_commit="6831889551d4819e10bf3698d7d5e398a610575e"
source=("source-build-assets-$_commit.tar.gz::$url/archive/$_commit.tar.gz")
sha512sums=('9a7c3743e2803f4874f5f5cf575ef58324f4830899db81908e6631467a7cd2244e6d644234a6223c07cde303fd2c17f8d386c90952c8db21d81b686d97d0eded')
b2sums=('0faed5cbdac6f91a3b749e90688a061cc58c4aa9a86356665e9b6f4f29f4a7b2d3f161b023d692f7af1dc5fdb7bdadd592f2e9127a90a765041e942b4a218e96')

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
  # Arcade uses the installed SDK instead of downloading the one global.json names
  export DOTNET_INSTALL_DIR=/usr/share/dotnet
  # RID of the .NET SDK: arch-x64 for the source-built .NET of Arch Linux
  _rid=$(dotnet --info | sed -n -E 's/^ *RID: *//p')
}

# Writes NuGet.config with the packages from the source-built artifacts, and the given feeds ($@, as
# key=url) for everything else
_nuget_config() {
  local _feed
  {
    cat <<EOF
<?xml version="1.0" encoding="utf-8"?>
<configuration>
  <packageSources>
    <clear />
    <add key="dotnet-source-built" value="$srcdir/nuget-local" />
EOF
    for _feed in "$@"; do
      echo "    <add key=\"${_feed%%=*}\" value=\"${_feed#*=}\" />"
    done
    cat <<EOF
  </packageSources>
  <packageSourceMapping>
    <clear />
    <packageSource key="dotnet-source-built">
      <package pattern="*" />
    </packageSource>
EOF
    for _feed in "$@"; do
      printf '    <packageSource key="%s">\n      <package pattern="*" />\n    </packageSource>\n' "${_feed%%=*}"
    done
    cat <<EOF
  </packageSourceMapping>
</configuration>
EOF
  } >NuGet.config
}

prepare() {
  # Besides Arcade and the tools, some reference packages restore their dependencies from there, like
  # in the VMR (e.g. Newtonsoft.Json for NuGet.Packaging)
  mkdir -p nuget-local
  bsdtar -xf /usr/share/dotnet/source-built-artifacts/Private.SourceBuilt.Artifacts."$_dotnetsdkver".*.tar.gz -C nuget-local '*.nupkg'

  cd "source-build-assets-$_commit" || exit
  # The installed SDK and the Arcade of the source-built .NET, instead of the versions upstream pins
  local _sdkver _arcadever
  _sdkver=$(_dotnet_sdk)
  _arcadever=$(find "$srcdir/nuget-local" -name 'Microsoft.DotNet.Arcade.Sdk.*.nupkg' -printf '%f\n' |
    sed -E 's/^Microsoft\.DotNet\.Arcade\.Sdk\.(.*)\.nupkg$/\1/')
  sed -i -E \
    -e "s|(\"version\": \")[^\"]*\"|\1$_sdkver\"|" \
    -e "s|(\"dotnet\": \")[^\"]*\"|\1$_sdkver\"|" \
    -e "s|(\"Microsoft.DotNet.Arcade.Sdk\": \")[^\"]*\"|\1$_arcadever\"|" \
    global.json
  # The external packages are other projects' sources as git submodules (e.g. Newtonsoft.Json), which
  # are packaged on their own
  sed -i '/externalPackages.proj/d' eng/Build.props
}

build() {
  _dotnet_env
  cd "source-build-assets-$_commit" || exit
  # Only from the source-built artifacts, nothing is downloaded. ILAsm builds the targeting packs, in
  # the version and for the RID of the source-built .NET, ILDAsm in the same version (upstream pins the
  # .NET it was released with, which may be older than the one in the repositories).
  # - Without package validation, which compares each package with Microsoft's original from its feeds
  #   (the baseline, the same ID and version); the VMR's build leaves it out as well (DotNetBuildFromVMR)
  # - The repository information, which Arcade takes from git otherwise and requires for packages
  # upstream: workaround dotnet/source-build-assets#1871
  _nuget_config
  local _ilasmver
  _ilasmver=$(find "$srcdir/nuget-local" -name "runtime.$_rid.Microsoft.NETCore.ILAsm.*.nupkg" -printf '%f\n' |
    sed -E "s/^runtime\.$_rid\.Microsoft\.NETCore\.ILAsm\.(.*)\.nupkg$/\1/")
  ./build.sh --ci --configuration Release -p:EnablePackageValidation=false \
    -p:RepositoryType=git -p:RepositoryUrl="$url" -p:RepositoryCommit="$_commit" \
    -p:MicrosoftNetCoreIlasmPackageRuntimeId="$_rid" \
    -p:MicrosoftNETCoreILAsmVersion="$_ilasmver" \
    -p:MicrosoftNETCoreILDAsmVersion="$_ilasmver"
}

check() {
  _dotnet_env
  cd "source-build-assets-$_commit" || exit
  # A temp folder of their own, so files with fixed names that another user's build left in /tmp
  # can't get in the way. It stays in /tmp rather than $srcdir, as .NET's named pipes are sockets in
  # it, whose paths can't be longer than 108 bytes.
  local _test_tmp
  _test_tmp=$(mktemp -d)
  local -x TMPDIR="$_test_tmp"
  # The test framework comes from nuget.org
  _nuget_config "nuget.org=https://api.nuget.org/v3/index.json"
  # The validation tests check the built packages: the reference assemblies are marked as built by
  # SBRP, and no package is signed. The tests of generate.sh download the packages from nuget.org to
  # generate their sources again, which isn't needed for building them.
  dotnet test tests/SbrpTests/Sbrp.Tests.csproj --configuration Release \
    --filter 'FullyQualifiedName~ValidationTests'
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
  local _src="$srcdir/source-build-assets-$_commit"
  # In a feed of their own: some reference packages have their reference assemblies in lib/ (e.g.
  # System.Collections.Immutable), which must not end up in applications, so consumers map only the
  # packages they compile against to this feed
  install -Dm644 "$_src"/artifacts/packages/Release/{ReferenceOnly,Shipping}/*.nupkg \
    -t "$pkgdir/usr/share/nuget/dotnet-$_dotnetsdkver/reference-packages/"
  install -Dm644 "$_src/LICENSE.txt" -t "$pkgdir/usr/share/licenses/$pkgname/"

  _check_prebuilt "$srcdir/nuget"
}
