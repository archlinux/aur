# Maintainer: Christian Pfeiffer <cpfeiffer at rev-crew dot info>
# shellcheck disable=SC2034,SC2154
# shellcheck shell=bash

pkgname=powershell-platyps
_module=platyPS
pkgver=0.14.2
pkgrel=1
pkgdesc="Writes PowerShell external help in markdown, platyPS (version 0)"
# Its assemblies are compiled to ReadyToRun images for the architecture
arch=(x86_64 aarch64)
url='https://github.com/PowerShell/platyPS'
license=(MIT)
# The .NET of powershell, whose assemblies the ReadyToRun images are compiled against. The module
# itself is built for .NET 8, so powershell-lts loads it as well.
_dotnetsdkver="11.0"
depends=(
  powershell
)
makedepends=(
  "dotnet-build-deps-$_dotnetsdkver"
  git
)
# The tests of the module are written for Pester 4 (appveyor.yml)
checkdepends=(powershell-pester-4)
# YamlDotNet 5, the version platyPS is written for: its API changed a lot since, so it isn't
# dotnet-yamldotnet. It's built into the module, like upstream's.
# version: the one platyPS is written for
_yamldotnetver=5.0.0
source=("git+$url.git#tag=$pkgver"
  "git+https://github.com/aaubry/YamlDotNet.git#tag=v$_yamldotnetver"
  "build-help.ps1"
  "invoke-tests.ps1"
  "crossgen2-pack.targets")
sha512sums=('db7d147644d74081c49d8ea2700138e56f5deecf390f7ad704ce6decf0dc4f1719fce2c3325c778d32c6f9d80f46c0dce3ee49942cf6ff9e72a2d30715eb149f'
  'd93763f7840a6f9fa4d20fc38a08d8f39c71d3a8603019ec4733c2b42b085829a4e3a82b6c9ab7ca09c615737f632057749884fa2884c2adcba0799c15e6dc9f'
  '56e0959b8eb60c8172bd8053aadd031f8c57b1ff2741d4aa2c9f6169bdd3642565af191cd70936daf3ad0e42d02b1f5c7b3d6758690fa969bbcf576f341d08fb'
  'c3407fe5474768a62bc63b9c1e7294026f2c06c593e56d5595fb61c154a164cb8a659d8fccbf5790bed7981949a62b0c2745958c8924c1a97722009db808c519'
  '0e1d6cc06c5ba0fcb465d3560d15dc63372e612be3c398cac09f225a40c6a8032781733e1aeda503ea64da97c9b9470fc5554bca2f6254ae45b9d0b3cf8d37a9')
b2sums=('561dfa14710bcea1e4326d79d30f1a78a71550bd03a573e915b3d8d931a51ca74b5ad5bb4cb65fac1f4e9d1965330515a4a322f4459a6464e12c500a1479215f'
  'a06533f981bb46bf2627833a0263be3ec6dc33380a1da573fb44c1a62304f4ea4791221f1c8cc99d0e91d2c3a9f2b55826ebcbe675c5008af3757d6826ed5568'
  'b712eb4aebc276f7586e33b3904e140a5703cd1da0010217ef464d8c876eb3e70c2b217e6f20eb65f5e23a2e9105062e918b32d4bcf0a35e2832736bb5197fed'
  '7479569283008d7f0275de711ec2fc9abb4bb69b0ab224549c72fbfa8ee484786694ec757d058a1e9c2368c7c14a2012c66ad4a63ac2123bce2ca915fd3e8dcb'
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

  ## YamlDotNet, for .NET 8
  cd "$srcdir"/YamlDotNet || exit
  # The code for .NET Standard 1.3 is the one for current .NET. HashCode clashes with System.HashCode.
  sed -i -e "s|<TargetFrameworks>[^<]*</TargetFrameworks>|<TargetFrameworks>net8.0</TargetFrameworks>\n    <DefineConstants>\$(DefineConstants);NETSTANDARD1_3</DefineConstants>|" \
    -e "s|'netstandard1.3'|'net8.0'|g" \
    -e '/<PackageReference Include="System.Runtime.Serialization.Formatters">/,/<\/PackageReference>/d' \
    -e '/<PackageReference Include="System.ComponentModel.TypeConverter">/,/<\/PackageReference>/d' \
    YamlDotNet/YamlDotNet.csproj
  sed -i 's/\bHashCode\.CombineHashCodes/YamlDotNet.Core.HashCode.CombineHashCodes/' \
    YamlDotNet/Serialization/YamlAttributeOverrides.cs

  ## platyPS, for .NET 8 against YamlDotNet from source, which current .NET has
  ## System.Collections.NonGeneric of
  cd "$srcdir"/platyPS || exit
  sed -i -e "s|<TargetFrameworks>[^<]*</TargetFrameworks>|<TargetFrameworks>net8.0</TargetFrameworks>|" \
    -e '/System.Collections.NonGeneric/d' \
    -e "s|<PackageReference Include=\"YamlDotNet\" Version=\"[^\"]*\" />|<ProjectReference Include=\"$srcdir/YamlDotNet/YamlDotNet/YamlDotNet.csproj\" />|" \
    src/Markdown.MAML/Markdown.MAML.csproj
  # The tests for the installed .NET, upstream's for .NET Core 2.0, which has System.Xml built in
  sed -i -e "s|<TargetFramework>netcoreapp2.0</TargetFramework>|<TargetFramework>net$_dotnetsdkver</TargetFramework>|" \
    -e '/<PackageReference Include="System\.Xml\./d' \
    test/Markdown.MAML.Test/Markdown.MAML.Test.csproj
  # Tests: the markdown New-MarkdownHelp generates from a command lists ProgressAction, a common
  # parameter since PowerShell 7.4, as a parameter of the command, which these tests count, sort and
  # compare. platyPS 1.x knows it (https://github.com/PowerShell/platyPS/issues/595), 0.14.2 won't
  # (https://github.com/PowerShell/platyPS/issues/663). New-ExternalHelp from markdown isn't affected.
  sed -i "s/It 'Get-Help has ValidateSet entry in syntax block'/& -Skip/" test/Pester/FullLoop.Tests.ps1
  sed -i -e "s/It 'uses alphabetic order when specified'/& -Skip/" \
    -e "s/It 'generates markdown with correct parameter set names'/& -Skip/" \
    -e "s/It 'use full type name when specified'/& -Skip/" \
    -e "s/It 'not use full type name when specified'/& -Skip/" \
    -e 's/It "generates right order for syntax"/& -Skip/' \
    test/Pester/PlatyPs.Tests.ps1
}

build() {
  _dotnet_env
  _crossgen2_setup
  cd "$srcdir"/platyPS || exit
  dotnet publish src/Markdown.MAML --configuration Release --framework net8.0 \
    -p:TreatWarningsAsErrors=false --output "$srcdir/platyPS-publish"

  # The module, assembled in out/ like build.ps1 does, where the tests look for it
  local _out="$srcdir/platyPS/out/$_module"
  rm -rf "${_out%/*}"
  mkdir -p "$_out"/{docs,templates}
  cp -R src/platyPS/. "$_out"/
  cp "$srcdir"/platyPS-publish/{Markdown.MAML,YamlDotNet}.dll "$_out"/
  cp platyPS.schema.md "$_out"/
  cp docs/* "$_out"/docs/
  cp templates/* "$_out"/templates/
  # The version, which build.ps1 sets from the tag of the release
  sed -i "s/ModuleVersion = '0.0.1'/ModuleVersion = '$pkgver'/" "$_out/$_module.psd1"
  _readytorun "$_out"/{Markdown.MAML,YamlDotNet}.dll
  # Its own help, built with itself like build.ps1 does
  pwsh -NoProfile -NonInteractive -File "$srcdir/build-help.ps1" -PlatyPSPath "$_out" -DocsPath "$srcdir/platyPS/docs" \
    -OutputPath "$_out/en-US"
}

check() {
  _dotnet_env
  # The ReadyToRun images of a cross build ($CARCH differs from the build host) are for another
  # architecture, run the tests natively on the target instead
  if [[ "$_rid" != "$_host_rid" ]]; then
    echo 'powershell-platyps: skipping the tests on a cross build; run them natively on the target' >&2
    return 0
  fi
  cd "$srcdir"/platyPS || exit
  # A temp folder of their own, so files with fixed names that another user's build left in /tmp
  # can't get in the way. It stays in /tmp rather than $srcdir, as .NET's named pipes are sockets in
  # it, whose paths can't be longer than 108 bytes.
  local _test_tmp
  _test_tmp=$(mktemp -d)
  local -x TMPDIR="$_test_tmp"
  # NuGet's audit warnings stay warnings: the old test SDK upstream pins depends on a Newtonsoft.Json
  # with an advisory. From the environment rather than -p:, as a global property would replace the
  # projects' own WarningsNotAsErrors.
  local -x WarningsNotAsErrors='NU1901;NU1902;NU1903;NU1904'
  dotnet test test/Markdown.MAML.Test/Markdown.MAML.Test.csproj --configuration Release
  # With the user's PowerShell data in $srcdir
  HOME="$srcdir/home" pwsh -NoProfile -NonInteractive -File "$srcdir/invoke-tests.ps1" -Path "$srcdir/platyPS"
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
  # The files of the PowerShell Gallery package, the module build.ps1 assembles
  local _destdir="$pkgdir/usr/share/powershell/Modules/$_module/$pkgver"
  install -dm755 "$_destdir"
  cp -R --no-preserve=ownership "platyPS/out/$_module/." "$_destdir/"
  install -Dm644 platyPS/LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"

  _check_prebuilt "$srcdir/nuget"
}
