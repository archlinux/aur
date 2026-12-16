# Maintainer: Christian Pfeiffer <cpfeiffer at rev-crew dot info>
# shellcheck disable=SC2034,SC2154
# shellcheck shell=bash

pkgname=dotnet-microsoft-identity-client
pkgver=4.94.0
pkgrel=1
pkgdesc="Microsoft Authentication Library for .NET (MSAL.NET), Microsoft.Identity.Client and its extensions (NuGet packages)"
arch=(any)
url='https://github.com/AzureAD/microsoft-authentication-library-for-dotnet'
license=(MIT)
_dotnetsdkver="10.0"
makedepends=(
  "dotnet-build-deps-$_dotnetsdkver"
)
# The commit the packages were published from
_commit="aa95fe1ff49f4c186926c7633e731dc8806f80fa"
_packages=(
  Microsoft.Identity.Client
  Microsoft.Identity.Client.Extensions.Msal
)
source=("microsoft-authentication-library-for-dotnet-$_commit.tar.gz::$url/archive/$_commit.tar.gz")
sha512sums=('03347d4e3df9d1ed9439f661066c07929fab0686211fcb79ee423bd85fbb61b1b68714c07efc2f2a2e76880b1739485b3f52ef2704aef10c78b91151cfc780c0')
b2sums=('fc5213769a4a29d8f3c4f56c6091a186c0ed8ae7ba0ca921baed7d5e6f35d576ffbe73c94efa0045149cc7d466eae004d7f564eae396b344556a3bf50bcd03db')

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

  # The version is passed in by the official build. The repository information usually comes from
  # git, which would find the repository this PKGBUILD is in instead.
  # Microsoft.IdentityModel.Abstractions from the source-built artifacts is newer than the version
  # referenced (NU1603).
  # NuGet's audit warnings about vulnerable packages stay warnings as well (NU1901 to NU1904): it
  # flags .NET's own packages until Arch Linux's .NET has the fix, which comes with the installed
  # runtime, not with what a library is built against. %3B is a ; that -p: doesn't split at.
  _build_arguments=(
    --configuration Release
    -p:MicrosoftIdentityClientVersion="$pkgver"
    -p:RepositoryCommit="$_commit"
    -p:RepositoryUrl="$url"
    -p:SourceRevisionId="$_commit"
    -p:EnableSourceControlManagerQueries=false
    -p:WarningsNotAsErrors=NU1603%3BNU1901%3BNU1902%3BNU1903%3BNU1904
  )
}

# .NET runtime packages MSAL is built against
_runtimepackages=(
  Microsoft.IdentityModel.Abstractions
)

# Writes NuGet.config, taking the runtime packages from the source-built artifacts if prepare() found
# them there, and everything else from nuget.org like upstream
_nuget_config() {
  local _package
  {
    cat <<EOF
<?xml version="1.0" encoding="utf-8"?>
<configuration>
  <packageSources>
    <clear />
    <add key="dotnet-source-built" value="$srcdir/nuget-local" />
    <add key="nuget.org" value="https://api.nuget.org/v3/index.json" />
  </packageSources>
  <packageSourceMapping>
    <clear />
EOF
    if [[ -f "$srcdir/runtime-packages" ]]; then
      echo '    <packageSource key="dotnet-source-built">'
      for _package in "${_runtimepackages[@]}"; do
        echo "      <package pattern=\"$_package\" />"
      done
      echo '    </packageSource>'
    fi
    cat <<EOF
    <packageSource key="nuget.org">
      <package pattern="*" />
    </packageSource>
  </packageSourceMapping>
</configuration>
EOF
  } >NuGet.config
}

prepare() {
  # The SDK to build with (_dotnet_sdk), for dotnet anywhere in $srcdir
  printf '{ "sdk": { "version": "%s", "rollForward": "latestPatch" } }\n' "$(_dotnet_sdk)" >"$srcdir/global.json"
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

  cd "microsoft-authentication-library-for-dotnet-$_commit" || exit
  # Upstream pins the .NET 8 SDK, the libraries build with newer ones just as well
  rm global.json
  # Upstream runs the unit tests on Windows only. They also target .NET Framework 4.8, which pulls in
  # the Windows-only desktop projects, and deploy their resources with Windows paths.
  # shellcheck disable=SC2016 # MSBuild properties, not shell expansions
  sed -i 's|<TargetFrameworks>$(TargetFrameworkNetDesktop48);$(TargetFrameworkNet)</TargetFrameworks>|<TargetFrameworks>$(TargetFrameworkNet)</TargetFrameworks>|' \
    tests/Microsoft.Identity.Test.Unit/Microsoft.Identity.Test.Unit.csproj
  grep -rl --include='*.cs' 'DeploymentItem(' tests/Microsoft.Identity.Test.Unit |
    xargs sed -i -E 's/DeploymentItem\((@?)"Resources\\\\?/DeploymentItem(\1"Resources\//'
  _nuget_config
}

build() {
  _dotnet_env
  cd "microsoft-authentication-library-for-dotnet-$_commit" || exit
  # On Linux, upstream's projects build for .NET Standard 2.0 and .NET 8, not the .NET Framework,
  # Android and iOS builds. The assemblies are signed with the key in the repository, giving them the
  # same strong names as upstream's.
  local _package
  for _package in "${_packages[@]}"; do
    dotnet pack "src/client/$_package/$_package.csproj" "${_build_arguments[@]}" --output "$srcdir/nupkg"
  done
}

check() {
  _dotnet_env
  cd "microsoft-authentication-library-for-dotnet-$_commit" || exit
  # A temp folder of their own, so files with fixed names that another user's build left in /tmp
  # can't get in the way. It stays in /tmp rather than $srcdir, as .NET's named pipes are sockets in
  # it, whose paths can't be longer than 108 bytes.
  local _test_tmp
  _test_tmp=$(mktemp -d)
  export TMPDIR="$_test_tmp"
  # Tests of features and behaviour that only exist on Windows, which upstream doesn't run elsewhere:
  local _filter=(
    # Managed identity with mTLS proof of possession, which needs Windows CNG keys (KeyGuard)
    'FullyQualifiedName!~ManagedIdentityTests.ImdsV2Tests.'
    'FullyQualifiedName!~ManagedIdentityTests.ManagedIdentityTests.GetManagedIdentityCapabilities_ImdsV2KeyGuard_ReportsKeyGuardAsync'
    # The key provider for it uses CNG on .NET 8 regardless of the platform (#if NET8_0)
    'FullyQualifiedName!~ManagedIdentityTests.InMemoryManagedIdentityKeyProviderTests.Cancellation_AfterCache_ReturnsCachedKey_IgnoringCancellation'
    'FullyQualifiedName!~ManagedIdentityTests.InMemoryManagedIdentityKeyProviderTests.Cancellation_BeforeCreation_Throws_And_SubsequentCallSucceeds'
    'FullyQualifiedName!~ManagedIdentityTests.InMemoryManagedIdentityKeyProviderTests.ReturnsRsa2048_AndCaches_Success'
    'FullyQualifiedName!~ManagedIdentityTests.InMemoryManagedIdentityKeyProviderTests.Rsa_SignsAndVerifies'
    # The broker is the Web Account Manager of Windows
    'FullyQualifiedName!~BrokerTests.RuntimeBrokerTests.'
    'FullyQualifiedName!~BrokerTests.BrokerTests.BrokerGetAccountsWithBrokerInstalledTestAsync'
    # It loads the broker's native library on Linux (msalruntime, prebuilt in
    # Microsoft.Identity.Client.NativeInterop), which needs webkit2gtk-4.1, and MSAL throws by design
    # when it can't be loaded (wam_runtime_init_failed)
    'FullyQualifiedName!~AppConfigTests.PublicClientApplicationBuilderTests.IsBrokerAvailable_net8'
    # They expect Windows line endings in the serialised JSON
    'FullyQualifiedName!~CacheSerializationTests.TestAppMetadata_Supports_AdditionalFields'
    'FullyQualifiedName!~CacheSerializationTests.TestMsalNet2XCacheSerializationInterop'
    'FullyQualifiedName!~CacheSerializationTests.TestSerializeMsalAccessTokenCacheItemWithAdditionalFields'
    'FullyQualifiedName!~CacheSerializationTests.TestSerializeMsalAccountCacheItemWithAdditionalFields'
    'FullyQualifiedName!~CacheSerializationTests.TestSerializeMsalIdTokenCacheItemWithAdditionalFields'
    'FullyQualifiedName!~CacheSerializationTests.TestSerializeMsalRefreshTokenCacheItemWithAdditionalFields'
    # It expects "Windows" as the OS in the telemetry headers
    'FullyQualifiedName!~TelemetryTests.MsalIdHelperTests.IdHelperAsync'
    # Setting an environment variable to an empty string only removes it on Windows
    'FullyQualifiedName!~CoreTests.EnvVariableContextTests.EnvVariableContextTest'
    # The file watcher raises two change events for touching a file on Linux (inotify)
    'FullyQualifiedName!~CacheExtension.FileIOWithRetriesTests.Touch_FiresEvent_Async'
    # It expects an interactive session, which MSAL takes on Linux from DISPLAY, which the tests run
    # without. Upstream ignores it in its official build (ONEBRANCH_BUILD) as well.
    'FullyQualifiedName!~WebUITests.NetCoreWebUIFactoryTests.NetCoreFactory_System'
  )
  # The test runner targets .NET 8. The tests parse timestamps in the current culture and time zone,
  # and expect the invariant culture and UTC like on upstream's CI. They run without the display of a
  # graphical session, so they behave the same whether one is there or not.
  env -u DISPLAY -u WAYLAND_DISPLAY TZ=UTC LC_ALL=C.UTF-8 DOTNET_ROLL_FORWARD=Major \
    dotnet test tests/Microsoft.Identity.Test.Unit/Microsoft.Identity.Test.Unit.csproj \
    "${_build_arguments[@]}" --filter "$(
      IFS='&'
      echo "${_filter[*]}"
    )"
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
  local _package
  for _package in "${_packages[@]}"; do
    install -Dm644 "$srcdir/nupkg/$_package.$pkgver.nupkg" -t "$pkgdir/usr/share/nuget/packages/"
  done
  install -Dm644 "microsoft-authentication-library-for-dotnet-$_commit/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/"

  _check_prebuilt "$srcdir/nuget"
}
