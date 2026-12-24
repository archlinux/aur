# Maintainer: username227 < gfrank227 [at] gmail [dot] com >
# Contributor: HurricanePootis <hurricanepootis@protonmail.com>
# Contributor: Marco Rubin <marco.rubin@protonmail.com>

## options
if [ -z "$_srcinfo" ] && [ -z "$_pkgver" ]; then
  : ${_autoupdate:=true}
fi

: ${_install_path:=usr/lib}

## basic info
_pkgname="ryujinx"
pkgname="$_pkgname-git"
pkgver=r4902.a33bbeead
pkgrel=1
pkgdesc="Experimental Nintendo Switch Emulator written in C#"
url="https://ryujinx.app"
license=('MIT')
arch=('x86_64')

depends=(
  'libgcc'
  'libstdc++'
  'zlib'
  'dotnet-runtime'
)
makedepends=(
  'desktop-file-utils'
  'dotnet-sdk'
  'git'
)

options=('!strip' '!debug')

_source_ryujinx() {
  _pkgsrc="ryujinx"
  _pkgext="tar.gz"
  source=("git+https://git.ryujinx.app/ryubing/ryujinx")
  sha256sums=('SKIP')
}

pkgver() {
	cd "$srcdir/ryujinx"
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
	sed -i \
	-e 's/\[with(MaxNrr)\]/new(MaxNrr)/' \
	-e 's/\[with(MaxNro)\]/new(MaxNro)/' \
	"$srcdir/ryujinx/src/Ryujinx.Horizon/Services/Ro/Ipc/RoInterface.cs"
}

build() (
  export HOME="$SRCDEST/nuget-home"
  export DOTNET_CLI_TELEMETRY_OPTOUT=1
  export DOTNET_CLI_HOME=${HOME}
  _pkgver=$(cut -c2-5 <<< $pkgver)

  local _runtime="linux-x64"
  local _args=(
    -c Release
    -r "$_runtime"
    --self-contained true
    -p:ExtraDefineConstants=DISABLE_UPDATER
    -p:PublishSingleFile=true
    -p:Version="${_pkgver%%.[A-Za-z]*}-Canary"
  )
#  dotnet build "${_args[@]}" "$_pkgsrc/src/Ryujinx"
  echo "Building AVA Interface..."
  dotnet publish "${_args[@]}" -o publish_ava "$_pkgsrc/src/Ryujinx"

  echo "Shutting down dotnet build server in background."
  (timeout -k 45 30 dotnet build-server shutdown) > /dev/null 2>&1 &
)

package() {
  # program
  mkdir -pm755 "$pkgdir/$_install_path/$_pkgname"
  cp -a publish_ava/* "$pkgdir/$_install_path/$_pkgname/"
  
  # symlinks
  install -dm755 "$pkgdir/usr/bin"
  ln -s "/$_install_path/ryujinx/Ryujinx" "$pkgdir/usr/bin/ryujinx"

  # .desktop
  install -Dm644 "$_pkgsrc"/distribution/linux/app.ryujinx.Ryujinx.desktop "$pkgdir/usr/share/applications/ryujinx.desktop"

  # icon
  install -Dm644 "$_pkgsrc"/distribution/misc/Logo.png "$pkgdir/usr/share/pixmaps/ryujinx.png"

  # mimetype
  install -Dm644 "$_pkgsrc"/distribution/linux/mime/Ryujinx.xml "$pkgdir/usr/share/mime/packages/ryujinx.xml"

  # license
  install -Dm644 "$_pkgsrc"/LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  # fix permissions
  find "$pkgdir" -type d -exec chmod 755 {} \;
  find "$pkgdir" -type f -exec chmod 644 {} \;
  chmod 755 "$pkgdir/$_install_path/$_pkgname/Ryujinx"
  chmod 755 "$pkgdir/$_install_path/$_pkgname/Ryujinx.sh"

  # fix desktop file
  desktop-file-edit --set-key="Exec" --set-value="ryujinx %f" "$pkgdir/usr/share/applications/ryujinx.desktop"
  desktop-file-edit --set-icon="ryujinx" "$pkgdir/usr/share/applications/ryujinx.desktop"
}

# update_version() {
#  : ${_pkgver:=$pkgver}
#
#  if [[ "${_autoupdate::1}" != "t" ]]; then
#    return
#  fi
#
#  local _response _tag _pkgver_new
#  _response=$(curl -Ssf "$url/releases")
#  _tag=$(
#    printf '%s' "$_response" \
#      | grep -E '/tree/([0-9\.]+)"' \
#      | sed -E 's&^.*/tree/([0-9\.]+)".*$&\1&' \
#      | sort -rV | head -1
#  )
#  _pkgver_new="${_tag#v}"
#
#  if [ "$_pkgver" != "${_pkgver_new:?}" ]; then
#    _pkgver="${_pkgver_new:?}"
#    else
#  fi
#}

# _update_version
_source_ryujinx
