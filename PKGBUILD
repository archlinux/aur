# Maintainer: aur.chaotic.cx
# Contributor: novadragon <me@novadragon.space>

## options
: ${_build_debug:=true}

_pkgname="godot-export-templates"
pkgname="$_pkgname-linux"
pkgver=4.8
pkgrel=1
pkgdesc='Godot export templates - Linux x86_64'
url="https://github.com/godotengine/godot"
license=('MIT')
arch=('any')

makedepends=(
  'scons'
  'wayland'
)
optdepends=(
  'godot: use the templates'
)

provides=("$_pkgname")

options=('!strip' '!debug')

_godot_version="$pkgver-stable"
_pkgsrc="godot-$_godot_version"
_pkgext="tar.xz"
source=(
  "$_pkgsrc.$_pkgext"::"$url/releases/download/$_godot_version/$_pkgsrc.$_pkgext"
  "$_pkgsrc.$_pkgext.sha256"::"$url/releases/download/$_godot_version/$_pkgsrc.$_pkgext.sha256"
)
sha256sums=('c2686fa37cee39830d25424722d9d17a2c942e062efab5792cc0faeae43303d4'
  '4ed9b0241b7bdf90c68aaf86b2a80334296ba1c3853280e3570b12bfb91ee746')

prepare() {
  sha256sum -c "$_pkgsrc.$_pkgext.sha256"
}

build() {
  local _scons_opts=(
    arch=x86_64
    disable_path_overrides=no
    platform=linux
    tools=no
  )

  cd "$_pkgsrc"
  scons "${_scons_opts[@]}" target=template_release

  if [[ "${_build_debug::1}" == "t" ]]; then
    scons "${_scons_opts[@]}" target=template_debug
  fi
}

package() {
  local _templates=('release')

  if [[ "${_build_debug::1}" == "t" ]]; then
    _templates+=('debug')
  fi

  for i in "${_templates[@]}"; do
    install -Dm755 "$_pkgsrc/bin/godot.linuxbsd.template_$i.x86_64" "$pkgdir/usr/share/godot/export_templates/${_godot_version//-/.}/linux_$i.x86_64"
  done

  install -Dm644 "$_pkgsrc/LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
