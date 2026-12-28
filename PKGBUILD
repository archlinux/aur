# Maintainer: LaminateStraw <aam027@bucknell.edu>

pkgname=optiscaler-client-git
pkgver=1.1.0.r0.g4e60dc5
pkgrel=1
pkgdesc="GUI manager for OptiScaler. Git version"
arch=('x86_64')
url="https://github.com/Optiscaler-Client/Optiscaler-Client"
license=('GPL-3.0-only')
provides=("optiscaler-client")
source=("${pkgname%-git}::git+https://github.com/Optiscaler-Client/Optiscaler-Client.git")
sha256sums=('SKIP')

depends=('dotnet-runtime-10.0')
makedepends=('dotnet-sdk-10.0' 'git')

pkgver() {
  cd "$srcdir/${pkgname%-git}"
  git describe --long --tags --abbrev=7 | sed 's/^[^0-9]*//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "$srcdir/${pkgname%-git}"

  export DOTNET_CLI_TELEMETRY_OPTOUT=1
  export DOTNET_SKIP_FIRST_TIME_EXPERIENCE=1
  export DOTNET_NOLOGO=1

  msg2 "Building .NET Application..."
  dotnet publish -c Release -r linux-x64 \
    --self-contained false \
    -p:PublishSingleFile=false \
    -p:EnableCompressionInSingleFile=false \
    -p:IncludeNativeLibrariesForSelfExtract=false \
    -p:DebugType=none \
    -p:DebugSymbols=false \
    -o build_output

  msg2 "Generating .desktop file..."
  cat > optiscaler-client.desktop <<'EOF'
[Desktop Entry]
Name=OptiScaler Client
Comment=GUI Manager for OptiScaler
Exec=optiscaler-client
Icon=/usr/share/pixmaps/optiscaler-client.ico
Terminal=false
Type=Application
Categories=Utility;Game;
EOF
}

package() {
  cd "$srcdir/${pkgname%-git}"

  # Install application files
  install -dm755 "$pkgdir/usr/lib/optiscaler-client" "$pkgdir/usr/bin"
  cp -a build_output/. "$pkgdir/usr/lib/optiscaler-client/"
  chmod 755 "$pkgdir/usr/lib/optiscaler-client/OptiscalerClient"
  ln -s /usr/lib/optiscaler-client/OptiscalerClient "$pkgdir/usr/bin/optiscaler-client"

  # Install icon
  if [[ -f "assets/icon.ico" ]]; then
    install -Dm644 assets/icon.ico "$pkgdir/usr/share/pixmaps/optiscaler-client.ico"
  fi

  # Install .desktop shortcut
  install -Dm644 optiscaler-client.desktop "$pkgdir/usr/share/applications/optiscaler-client.desktop"

  # Install license
  if [[ -f "LICENSE" ]]; then
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  fi
}
