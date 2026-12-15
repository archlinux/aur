# Maintainer: Rubin Simons <me@rubin55.org>

_sdk=11.0
_branch=main
_pkgname=marksman
pkgname=${_pkgname}-git
pkgver=r533.5cee45b
pkgrel=2
pkgdesc="Write Markdown with code assist and intelligence in the comfort of your favourite editor."
arch=('x86_64' 'aarch64')
url="https://github.com/artempyanykh/${_pkgname}"
license=('GPL')
makedepends=("dotnet-sdk-${_sdk}" "git")
depends=("dotnet-runtime-${_sdk}")
source=("${pkgname}::git+${url}.git#branch=${_branch}")
sha256sums=('SKIP')

pkgver() {
	cd "${srcdir}/${pkgname}"
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "${srcdir}/${pkgname}"
  # Retarget from .NET 9 to the packaged SDK version.
  sed -i "s/9\.0\.100/${_sdk}.100/" global.json
  sed -i "s/>net9\.0</>net${_sdk}</" */*.?sproj
}

build() {
  cd "${srcdir}/${pkgname}"
  # Disable dotnet telemetry
  export DOTNET_CLI_TELEMETRY_OPTOUT=1

  dotnet build --configuration Release Marksman.sln
  dotnet publish --configuration Release Marksman.sln --output "$PWD"/publish
}

package() {
  mkdir -p "$pkgdir"/usr/lib
  mkdir -p "$pkgdir"/usr/bin
  cp -dr --no-preserve='ownership' ${pkgname}/publish "$pkgdir"/usr/lib/marksman

  ln -s /usr/lib/marksman/marksman "$pkgdir"/usr/bin/marksman
}
