# Maintainer: Adiker <https://github.com/Adiker>

pkgname=unigetui-git
pkgver=2027.1.0.r44.gb4120db
pkgrel=1
pkgdesc='Unified graphical interface for CLI package managers (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/Devolutions/UniGetUI'
license=('MIT')
depends=(
  'dbus'
  'fontconfig'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'icu'
  'libgl'
  'libice'
  'libsm'
  'libx11'
  'libxcursor'
  'libxext'
  'libxi'
  'libxrandr'
  'openssl'
  'zlib'
)
makedepends=(
  'clang'
  'dotnet-sdk-10.0'
  'git'
  'lld'
)
optdepends=(
  'zenity: graphical password prompt for sudo elevation'
  'polkit: fallback elevation via pkexec'
  'flatpak: manage Flatpak packages'
  'paru: manage AUR packages'
  'yay: manage AUR packages'
)
provides=('unigetui')
conflicts=('unigetui')
options=('!strip' '!debug' '!lto')
source=("unigetui::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd unigetui
  git describe --tags --long --match 'v[0-9]*' --abbrev=7 |
    sed -E 's/^v//;s/-([0-9]+)-g([0-9a-f]+)$/.r\1.g\2/;s/-/./g'
}

prepare() {
  cd unigetui

  local rid_arch=x64
  [[ $CARCH == aarch64 ]] && rid_arch=arm64

  # Arch ships dotnet-sdk-10.0 in the 10.0.1xx feature band rather than
  # upstream's pinned 10.0.4xx band; allow any 10.0.x SDK while staying on .NET 10.
  cat > global.json <<'EOF'
{
  "sdk": {
    "version": "10.0.100",
    "rollForward": "latestFeature"
  }
}
EOF

  export DOTNET_CLI_TELEMETRY_OPTOUT=1
  export DOTNET_SKIP_FIRST_TIME_EXPERIENCE=1
  export NUGET_PACKAGES="$srcdir/nuget-packages"

  dotnet restore src/UniGetUI.Avalonia/UniGetUI.Avalonia.csproj \
    --runtime "linux-$rid_arch" \
    /p:Configuration=Release \
    /p:Platform="$rid_arch" \
    /p:PublishAot=true

  dotnet restore src/UniGetUI.CliLauncher/UniGetUI.CliLauncher.csproj \
    --runtime "linux-$rid_arch" \
    /p:Configuration=Release \
    /p:Platform="$rid_arch" \
    /p:PublishAot=true
}

build() {
  cd unigetui

  local rid_arch=x64
  [[ $CARCH == aarch64 ]] && rid_arch=arm64

  local base_ver four_part_ver
  base_ver="$(printf '%s\n' "$pkgver" | sed -E 's/\.r[0-9]+\.g[0-9a-f]+$//')"
  four_part_ver="$(awk -F. '{printf "%d.%d.%d.%d\n", $1+0, $2+0, $3+0, $4+0}' <<< "$base_ver")"

  sed -i -E \
    "s|(public const string VersionName = \")[^\"]*(\";)|\1$pkgver\2|" \
    src/UniGetUI.Core.Data/CoreData.cs
  sed -i -E \
    -e "s|(AssemblyVersion\(\")[^\"]*(\"\))|\1$four_part_ver\2|" \
    -e "s|(AssemblyFileVersion\(\")[^\"]*(\"\))|\1$four_part_ver\2|" \
    -e "s|(AssemblyInformationalVersion\(\")[^\"]*(\"\))|\1$pkgver\2|" \
    src/SharedAssemblyInfo.cs

  export DOTNET_CLI_TELEMETRY_OPTOUT=1
  export DOTNET_SKIP_FIRST_TIME_EXPERIENCE=1
  export NUGET_PACKAGES="$srcdir/nuget-packages"

  rm -rf "$srcdir/publish"
  dotnet publish src/UniGetUI.Avalonia/UniGetUI.Avalonia.csproj \
    --configuration Release \
    --runtime "linux-$rid_arch" \
    --self-contained true \
    --output "$srcdir/publish" \
    /p:Platform="$rid_arch" \
    /p:PublishProfile="linux-${rid_arch}-NativeAot" \
    /p:LinkerFlavor=lld \
    /p:NativeDebugSymbols=false \
    /p:UseSharedCompilation=false

  find "$srcdir/publish" -type f \( -name '*.dbg' -o -name '*.pdb' \) -delete
}

package() {
  cd unigetui

  install -dm755 "$pkgdir/usr/lib/unigetui"
  cp -a "$srcdir/publish/." "$pkgdir/usr/lib/unigetui/"
  chmod 755 "$pkgdir/usr/lib/unigetui/UniGetUI" "$pkgdir/usr/lib/unigetui/uniget"

  install -dm755 "$pkgdir/usr/bin"
  cat > "$pkgdir/usr/bin/unigetui" <<'EOF'
#!/bin/sh
exec /usr/lib/unigetui/UniGetUI "$@"
EOF
  cat > "$pkgdir/usr/bin/uniget" <<'EOF'
#!/bin/sh
exec /usr/lib/unigetui/uniget "$@"
EOF
  chmod 755 "$pkgdir/usr/bin/unigetui" "$pkgdir/usr/bin/uniget"

  install -dm755 "$pkgdir/usr/share/applications"
  sed \
    -e 's|@COMMENT@|UniGetUI - GUI for package managers|g' \
    -e 's|@EXEC@|/usr/bin/unigetui|g' \
    -e 's|@ICON@|unigetui|g' \
    src/SharedAssets/Linux/unigetui.desktop.in \
    > "$pkgdir/usr/share/applications/unigetui.desktop"
  chmod 644 "$pkgdir/usr/share/applications/unigetui.desktop"

  install -Dm644 src/SharedAssets/Assets/Images/icon.png \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/unigetui.png"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [[ -f "$pkgdir/usr/lib/unigetui/THIRD-PARTY-NOTICES.txt" ]]; then
    install -Dm644 "$pkgdir/usr/lib/unigetui/THIRD-PARTY-NOTICES.txt" \
      "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.txt"
  fi
}
