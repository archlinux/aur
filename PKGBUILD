# Maintainer: Christian Pfeiffer <cpfeiffer at rev-crew dot info>
# shellcheck disable=SC2034,SC2154
# shellcheck shell=bash

pkgname=dotnet-nerdbank-streams
_nugetid=Nerdbank.Streams
pkgver=2.14.416
pkgrel=2
pkgdesc="Streams for full duplex in-proc communication, wrap a WebSocket, split a stream into multiple channels, Nerdbank.Streams (NuGet package)"
arch=(any)
url='https://github.com/dotnet/Nerdbank.Streams'
license=(MIT)
_dotnetsdkver="10.0"
makedepends=(
  "dotnet-build-deps-$_dotnetsdkver"
  dotnet-vs-threading
  dotnet-vs-validation
  jq
)
# The commit the package was published from, and the commit of the MessagePack submodule it uses
# some sources of
_commit="bc07eb9abd9b0f70c5f6de5b10e050db23a01f11"
_messagepackcommit="a718919a6b01ca8bb883f579b3cc78f8cc219a81"
source=("Nerdbank.Streams-$_commit.tar.gz::$url/archive/$_commit.tar.gz"
  "MessagePack-CSharp-$_messagepackcommit.tar.gz::https://github.com/AArnott/MessagePack-CSharp/archive/$_messagepackcommit.tar.gz")
sha512sums=('342356104939f18e9adc883f18e316c77759bafa31f9ce4dad5a134931504ddfbc6fdfd2a9defa5ca5018859d52b287feadeedca4575ab9a9b7b6a372da86b88'
  '94707a0f85e6fdb7c14be2d73e150ecd499846a795a316ca2534ee793877c3cc903f983790a7985668e5905700099f26692ba99b45ebb3d3556d18b7215701db')
b2sums=('22f8a1946edfc88461432fe033d97955441c0a861fdc8ca0a73e39bd596ebe493d1a532e2ee7789c9ab39250928636c3d973a6db1e4fc185424016d31a8e5ca9'
  '7f2cda90be668caed1410eaa5c7df29ca3eea644fac278f6740b47ec0116f10e6bd3478f391ced4ad9671897d27196fa49c8a7cf910b464b712292c9fc629fd5')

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

  # Versions as in the official build, which Nerdbank.GitVersioning computes from git. The patch
  # version is the git height, and the file version ends in the first two bytes of the commit. The
  # repository information usually comes from git, which would find the repository this PKGBUILD is
  # in instead. The packages from the source-built artifacts and the system feed are newer than the
  # versions referenced (NU1603).
  # NuGet's audit warnings about vulnerable packages stay warnings as well (NU1901 to NU1904): it
  # flags .NET's own packages until Arch Linux's .NET has the fix, which comes with the installed
  # runtime, not with what a library is built against. They come from the environment rather than
  # -p:, as a global property would replace the projects' own WarningsNotAsErrors, which they extend.
  export WarningsNotAsErrors='NU1603;NU1901;NU1902;NU1903;NU1904'
  _build_arguments=(
    --configuration Release
    -p:Version="$pkgver"
    -p:AssemblyVersion="${pkgver%.*}.0.0"
    -p:FileVersion="$pkgver.$((16#${_commit:0:4}))"
    -p:InformationalVersion="$pkgver+${_commit:0:10}"
    -p:IncludeSourceRevisionInInformationalVersion=false
    -p:EnableSourceControlManagerQueries=false
    -p:RepositoryType=git
    -p:RepositoryBranch="refs/heads/v${pkgver%.*}"
    -p:RepositoryCommit="$_commit"
    -p:RepositoryUrl="$url"
  )
}

# .NET runtime packages the library is built against
_runtimepackages=(
  Microsoft.Bcl.AsyncInterfaces
  System.IO.Pipelines
)

# Packages built from source by other packages (makedepends), in the system feed
_systempackages=(
  Microsoft.VisualStudio.Threading.Only
  Microsoft.VisualStudio.Validation
)

# Writes nuget.config with the feed $1 (as key=url) for everything but the packages of the system
# feed and the runtime packages, which are taken from the source-built artifacts if prepare() found
# them there
_nuget_config() {
  local _package
  {
    cat <<EOF
<?xml version="1.0" encoding="utf-8"?>
<configuration>
  <packageSources>
    <clear />
    <add key="dotnet-system" value="/usr/share/nuget/packages" />
    <add key="dotnet-source-built" value="$srcdir/nuget-local" />
    <add key="${1%%=*}" value="${1#*=}" />
  </packageSources>
  <packageSourceMapping>
    <clear />
    <packageSource key="dotnet-system">
EOF
    for _package in "${_systempackages[@]}"; do
      echo "      <package pattern=\"$_package\" />"
    done
    echo '    </packageSource>'
    if [[ -f "$srcdir/runtime-packages" ]]; then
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
  } >nuget.config
}

prepare() {
  # The runtime packages come from the .NET dotnet-build-deps-10.0 chooses, so the build never mixes
  # two builds of .NET: the source-built artifacts of Arch Linux (dotnet-source-built-artifacts)
  # with dotnet-build-deps-10.0, Microsoft's build from nuget.org with dotnet-build-deps-10.0-bin.
  mkdir -p nuget-local
  local _artifacts
  # Only its .NET's: those of other .NET versions share the folder
  for _artifacts in /usr/share/dotnet/source-built-artifacts/Private.SourceBuilt.Artifacts."$_dotnetsdkver".*.tar.gz; do
    [[ -f "$_artifacts" ]] || continue
    bsdtar -xf "$_artifacts" -C nuget-local "${_runtimepackages[@]/%/.*.nupkg}"
    touch runtime-packages
  done

  cd "Nerdbank.Streams-$_commit" || exit
  # The submodule's empty folder, or the link of a previous build, which -n replaces
  [[ -L ext/MessagePack ]] || rmdir ext/MessagePack
  ln -sfn "$srcdir/MessagePack-CSharp-$_messagepackcommit" ext/MessagePack
  # Upstream pins a newer feature band of the .NET SDK, which isn't needed: the one we build with
  jq --arg sdk "$(_dotnet_sdk)" '.sdk = { version: $sdk, rollForward: "latestPatch" }' global.json >global.json.new
  mv global.json.new global.json
  # Nerdbank.GitVersioning needs git, see _dotnet_env for the versions
  sed -i '/GlobalPackageReference Include="Nerdbank.GitVersioning"/d' Directory.Packages.props
  sed -i 's/ DependsOnTargets="GetBuildVersion"//' Directory.Build.props
  _nuget_config "nuget.org=https://api.nuget.org/v3/index.json"
}

build() {
  _dotnet_env
  cd "Nerdbank.Streams-$_commit" || exit
  # The assemblies are signed with the key in the repository, giving them the same strong names as
  # upstream's
  dotnet pack "src/$_nugetid/$_nugetid.csproj" "${_build_arguments[@]}" --output "$srcdir/nupkg"
}

check() {
  _dotnet_env
  cd "Nerdbank.Streams-$_commit" || exit
  # A temp folder of their own, so files with fixed names that another user's build left in /tmp
  # can't get in the way. It stays in /tmp rather than $srcdir, as .NET's named pipes are sockets in
  # it, whose paths can't be longer than 108 bytes.
  local _test_tmp
  _test_tmp=$(mktemp -d)
  local -x TMPDIR="$_test_tmp"
  # The test runner targets .NET 8. global.json selects Microsoft.Testing.Platform for dotnet test.
  # OfferNullErrorCompletedPipe expects the message .NET 8 gives NullReferenceException(null), newer
  # .NET gives it the default message.
  DOTNET_ROLL_FORWARD=Major dotnet test --project "test/$_nugetid.Tests/$_nugetid.Tests.csproj" "${_build_arguments[@]}" \
    --filter-not-method '*.OfferNullErrorCompletedPipe'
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
  install -Dm644 "Nerdbank.Streams-$_commit/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/"

  _check_prebuilt "$srcdir/nuget"
}
