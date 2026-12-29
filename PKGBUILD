# Maintainer: fgonzalezurriola <fgonzalezurriola@gmail.com>
pkgname=shaula
pkgver=0.2.0
pkgrel=1
pkgdesc='Capture, annotate, save, and copy screenshots on Wayland'
arch=('x86_64' 'aarch64')
url='https://github.com/fgonzalezurriola/shaula'
license=('MIT')
depends=(
  'cairo'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk4'
  'gtk4-layer-shell'
  'hicolor-icon-theme'
  'pango'
  'wl-clipboard'
  'xdg-desktop-portal'
)
makedepends=(
  'clang'
  'librsvg'
  'lld'
  'meson'
  'ninja'
  'pkgconf'
)
optdepends=(
  'grim: native capture on Niri, Sway, Hyprland, and other screencopy compositors'
  'niri: compositor-specific setup integration'
  'quickshell: Noctalia 4 (noctalia-shell) bar integration'
  'noctalia: Noctalia 5 bar integration'
  'pipewire-audio: capture sound'
  'libpulse: capture sound without PipeWire'
  'ttf-geist: recommended UI font'
  'ttf-excalifont: recommended annotation font'
)
provides=('shaula')
conflicts=('shaula-bin')
install='shaula.install'
# The compiler is a prebuilt archive with no folder of its own.
_blood=0.0.22
_blood_url="https://github.com/anomalyco/blood/releases/download/v${_blood}"
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
source_x86_64=("${_blood_url}/blood-${_blood}-linux-x86_64.tar.gz")
source_aarch64=("${_blood_url}/blood-${_blood}-linux-arm64.tar.gz")
noextract=("blood-${_blood}-linux-x86_64.tar.gz" "blood-${_blood}-linux-arm64.tar.gz")
# Release automation replaces the checked-in marker with the immutable tag
# archive SHA-256 only inside the temporary AUR clone.
sha256sums=('dd894aaca99bf8e086fed418686c4558ff18c1c154c7e8b24f87dc6168b11a85')
sha256sums_x86_64=('f2189452575967f00d754e8a9c67dc6a915f9d8e8110b65514dcf52547e20b7b')
sha256sums_aarch64=('2a40114ff137097ea3910351f8859762712af567d5d4387ccf92ed15071da468')

prepare() {
  mkdir -p blood
  bsdtar -xf blood-${_blood}-linux-*.tar.gz -C blood
}

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  export PATH="${srcdir}/blood:${PATH}"
  meson setup build --prefix=/usr --buildtype=release
  meson compile -C build
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  DESTDIR="${pkgdir}" meson install -C build

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
