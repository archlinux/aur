# Maintainer: Christian Pfeiffer <cpfeiffer at rev-crew dot info>
# shellcheck disable=SC2034,SC2154
# shellcheck shell=bash

pkgname=powershell-pstoml
_module=PSToml
pkgver=0.5.0
pkgrel=1
pkgdesc="TOML parser and writer for PowerShell, PSToml"
# Its assemblies are compiled to ReadyToRun images for the architecture
arch=(x86_64 aarch64)
url='https://github.com/jborean93/PSToml'
license=(MIT)
# The .NET of powershell, whose assemblies the ReadyToRun images are compiled against. The module
# itself is built for .NET 8, like upstream's, so powershell-lts loads it as well.
_dotnetsdkver="11.0"
depends=(
  powershell
)
makedepends=(
  "dotnet-build-deps-$_dotnetsdkver"
  dotnet-tomlyn
  git
  powershell-platyps
)
# The tests are written for Pester 5 (manifest.psd1)
checkdepends=(powershell-pester)
source=("git+$url.git#tag=v$pkgver"
  "build-help.ps1"
  "invoke-tests.ps1"
  "crossgen2-pack.targets")
sha512sums=('d0f5a43d93d15b289f02ef8ba5988d94139b902f4e558ab13612f7cec5e5dd7ba8a97239db745953b89e7fbc0b1e56850c74f81993ff4e0ed842f74d134fe78d'
  '1b4eba972336f8627da27a5f6073bd88031b810b5dcabbf548c84c5db7d13cfb7335f388d392bef68656504e7724a803c3c14a24cf171f3a18d70ac394438d2a'
  '39082101560f02ae6a663e3d073e2453d5a3d96a2e3af98aa8e2a0e66b30994a1eb7bb02b36df71d8c5fd4ab798ebc712c76edb56f0181406701c63f0e265700'
  '0e1d6cc06c5ba0fcb465d3560d15dc63372e612be3c398cac09f225a40c6a8032781733e1aeda503ea64da97c9b9470fc5554bca2f6254ae45b9d0b3cf8d37a9')
b2sums=('d4ae9c55b70edbe833c9140b1818106fc8b97d0ee26b08d2d48cb76bde3f42f3ccba1976ff55f449eb699d4f6dd133e3c648842eae4440ba5f471eb9dad437e3'
  'd0d3a27315122a8fcd447828e57f8886720e446150d105a26999553543c02205efd8ad98ebf302148d908d20017911fbadb7e453f15ef8d3f4ea2e5828126577'
  'f003eb27877a90eac2e31afac5bee264c3504c44e380b1fdb652b653d9517e24107f6cd724099dfe00d3fdca82d22ce79bc2e5e0956baa81b4130ec6e2daed04'
  '1c6d0dd9a35c57922f1ee7d746785106cb16666106b806a787c80e2a9e18c3523a241e68b6c0d964ff8378ef1c41a4875bb3ecb3366a21ff0e54b833c4e7d8a4')

# The .NET SDK to build with: the one the installed selector names (dotnet-build-deps-11.0, or its
# -bin variant), whose version is its SDK's (11.0.1.sdk101 for 11.0.101), rather than the newest one
# installed, which dotnet would take, e.g. a prerelease of the next .NET. Without a selector (makepkg -d,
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

# The release of .NET $_dotnetsdkver the SDK of _dotnet_sdk builds for, the latest one it knows
# (LatestRuntimeFrameworkVersion of its bundled versions), whose runtime and crossgen2 packs it restores:
# the version of the packages of .NET the packages reference. For the source-built SDK, its own
# runtime, whose artifacts have them; Microsoft's may know a newer one than the runtime installed.
_dotnet_runtime() {
  awk -v tfm="net$_dotnetsdkver" '
    /<KnownFrameworkReference Include="Microsoft\.NETCore\.App"/ { framework = 1; target = 0 }
    framework && index($0, "TargetFramework=\"" tfm "\"") { target = 1 }
    framework && target && match($0, /LatestRuntimeFrameworkVersion="[^"]+"/) {
      print substr($0, RSTART + 31, RLENGTH - 32)
      exit
    }
    framework && /\/>/ { framework = 0 }
  ' "/usr/share/dotnet/sdk/$(_dotnet_sdk)/Microsoft.NETCoreSdk.BundledVersions.props"
}

_dotnet_env() {
  export NUGET_PACKAGES="$srcdir/nuget"
  export DOTNET_CLI_HOME="$srcdir/dotnet-home"
  export DOTNET_CLI_TELEMETRY_OPTOUT=1
  export DOTNET_NOLOGO=1
  # RID of the .NET SDK, the build host crossgen2 runs on: arch-x64 for the source-built .NET of Arch,
  # linux-arm64 for Microsoft's build
  _host_rid=$(dotnet --info | sed -n -E 's/^ *RID: *//p')
  _runtimever=$(_dotnet_runtime)
  # The architecture and RID the assemblies are compiled for follow the package architecture ($CARCH), like
  # powershell's: the host's RID on a native build, Microsoft's portable linux-<arch> one from nuget.org
  # on a cross build (an x86_64 host building for aarch64), which has no source-built .NET for the target
  case "$CARCH" in
    x86_64) _arch=x64 ;;
    aarch64) _arch=arm64 ;;
  esac
  if [[ "$_host_rid" == *-"$_arch" ]]; then
    _rid="$_host_rid"
  else
    _rid="linux-$_arch"
  fi
}

# Compiles the given assemblies to ReadyToRun images in place, like powershell's
# Invoke-ReadyToRunCompiler: against the .NET runtime and PowerShell. A cross build compiles against
# the runtime pack of the target, which has System.Private.CoreLib in native/. Needs the crossgen2
# _crossgen2_setup restored.
_readytorun() {
  local _runtimepath _assembly
  _runtimepath=$(find /usr/share/dotnet/shared/Microsoft.NETCore.App -mindepth 1 -maxdepth 1 -name "$_dotnetsdkver.*" | sort -V | tail -n 1)
  local _runtime=("$_runtimepath/*.dll")
  if [[ "$_rid" != "$_host_rid" ]]; then
    _runtime=("$NUGET_PACKAGES/microsoft.netcore.app.runtime.$_rid/$_runtimever/runtimes/$_rid/"{lib/"net$_dotnetsdkver",native}/'*.dll')
  fi
  local _reference _references=()
  for _reference in "${_runtime[@]}" '/usr/lib/powershell-7/*.dll'; do
    _references+=(-r "$_reference")
  done
  for _assembly in "$@"; do
    "$NUGET_PACKAGES/microsoft.netcore.app.crossgen2.$_host_rid/$_runtimever/tools/crossgen2" "$_assembly" \
      --out "$_assembly.r2r" --targetos linux --targetarch "$_arch" -O "${_references[@]}"
    mv "$_assembly.r2r" "$_assembly"
  done
}

# The crossgen2 of the .NET runtime, which the SDK gets for a project published with ReadyToRun: from
# the source-built artifacts with dotnet-build-deps-11.0 (see crossgen2-pack.targets), Microsoft's
# build from nuget.org with dotnet-build-deps-11.0-bin. A cross build has the runtime pack of the
# target from nuget.org, the artifacts only have the host's.
_crossgen2_setup() {
  cd "$srcdir" || exit
  mkdir -p crossgen2 nuget-local
  local _artifacts _packs=("Microsoft.NETCore.App.Crossgen2.$_host_rid.*.nupkg")
  if [[ "$_rid" == "$_host_rid" ]]; then
    _packs+=("Microsoft.NETCore.App.Runtime.$_rid.*.nupkg")
  fi
  # Only its .NET's: .NET 11 has a folder of its own (source-built-artifacts-11.0), earlier ones share
  # source-built-artifacts
  for _artifacts in /usr/share/dotnet/source-built-artifacts*/Private.SourceBuilt.Artifacts."$_dotnetsdkver".*.tar.gz; do
    [[ -f "$_artifacts" ]] || continue
    bsdtar -xf "$_artifacts" -C nuget-local "${_packs[@]}"
  done
  cd crossgen2 || exit
  cat >nuget.config <<EOF
<?xml version="1.0" encoding="utf-8"?>
<configuration>
  <packageSources>
    <clear />
    <add key="dotnet-source-built" value="$srcdir/nuget-local" />
    <add key="nuget.org" value="https://api.nuget.org/v3/index.json" />
  </packageSources>
</configuration>
EOF
  cat >crossgen2.csproj <<EOF
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <TargetFramework>net$_dotnetsdkver</TargetFramework>
    <RuntimeIdentifier>$_rid</RuntimeIdentifier>
    <SelfContained>false</SelfContained>
    <PublishReadyToRun>true</PublishReadyToRun>
    <DisableTransitiveFrameworkReferenceDownloads>true</DisableTransitiveFrameworkReferenceDownloads>
  </PropertyGroup>
</Project>
EOF
  dotnet restore -p:CustomAfterMicrosoftCommonTargets="$srcdir/crossgen2-pack.targets"
  cd "$srcdir" || exit
}

prepare() {
  # The SDK to build with (_dotnet_sdk), for dotnet anywhere in $srcdir
  printf '{ "sdk": { "version": "%s", "rollForward": "latestPatch" } }\n' "$(_dotnet_sdk)" >"$srcdir/global.json"
  cd PSToml || exit
  # Only the build for PowerShell 7 (.NET 8), the one for Windows PowerShell (.NET Framework) would
  # need prebuilt reference assemblies. Source link isn't needed for this build.
  find src -name '*.csproj' -exec sed -i -e 's|<TargetFrameworks>net472;net8.0</TargetFrameworks>|<TargetFrameworks>net8.0</TargetFrameworks>|' \
    -e '/Microsoft.SourceLink.GitHub/d' {} +
  # Tomlyn from dotnet-tomlyn, built from source, everything else from nuget.org: the package of
  # System.Management.Automation the module is compiled against, which isn't part of it
  cat >nuget.config <<EOF
<?xml version="1.0" encoding="utf-8"?>
<configuration>
  <packageSources>
    <clear />
    <add key="system" value="/usr/share/nuget/packages" />
    <add key="nuget.org" value="https://api.nuget.org/v3/index.json" />
  </packageSources>
  <packageSourceMapping>
    <packageSource key="system">
      <package pattern="Tomlyn" />
    </packageSource>
    <packageSource key="nuget.org">
      <package pattern="*" />
    </packageSource>
  </packageSourceMapping>
</configuration>
EOF
}

build() {
  _dotnet_env
  _crossgen2_setup
  cd PSToml || exit
  # The module in output/, like the BuildManaged, BuildModule and BuildDocs tasks of
  # tools/InvokeBuild.ps1 assemble it, where the tests look for it
  local _release="$srcdir/PSToml/output/$_module/$pkgver"
  rm -rf "$srcdir/PSToml/output"
  dotnet publish "src/$_module/$_module.csproj" --configuration Release --framework net8.0 -p:Version="$pkgver" \
    --output "$_release/bin/net8.0"
  cp -R module/. "$_release/"
  _readytorun "$_release"/bin/net8.0/*.dll
  pwsh -NoProfile -NonInteractive -File "$srcdir/build-help.ps1" -DocsPath "$srcdir/PSToml/docs/en-US" \
    -OutputPath "$_release/en-US"
}

check() {
  _dotnet_env
  # The ReadyToRun images of a cross build ($CARCH differs from the build host) are for another
  # architecture, run the tests natively on the target instead
  if [[ "$_rid" != "$_host_rid" ]]; then
    echo 'powershell-pstoml: skipping the tests on a cross build; run them natively on the target' >&2
    return 0
  fi
  # A temp folder of their own, so files with fixed names that another user's build left in /tmp
  # can't get in the way. It stays in /tmp rather than $srcdir, as .NET's named pipes are sockets in
  # it, whose paths can't be longer than 108 bytes.
  local _test_tmp
  _test_tmp=$(mktemp -d)
  local -x TMPDIR="$_test_tmp"
  # With the user's PowerShell data in $srcdir
  HOME="$srcdir/home" pwsh -NoProfile -NonInteractive -File "$srcdir/invoke-tests.ps1" -Path "$srcdir/PSToml/tests"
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
  # The files of the PowerShell Gallery package, the module the build assembles in output/
  local _destdir="$pkgdir/usr/share/powershell/Modules/$_module/$pkgver"
  install -dm755 "$_destdir"
  cp -R --no-preserve=ownership "PSToml/output/$_module/$pkgver/." "$_destdir/"
  install -Dm644 PSToml/LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"

  _check_prebuilt "$srcdir/nuget"
}
