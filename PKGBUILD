# Maintainer: WillyJL <me@willyjl.dev>

pkgname=sublay
pkgver=0.1.2
pkgrel=1
# The Python binding of transcribe.cpp and its native library with the Vulkan backend, from PyPI:
# Arch has neither, and the AUR only the C library, whose version the binding must match.
_tcver=0.5.2
pkgdesc='Fully local subtitles and translation of live system audio, videos and images'
arch=('x86_64')
url='https://github.com/WillyJL/sublay'
license=('GPL-3.0-or-later' 'MIT')
depends=(
  'ffmpeg'
  'hicolor-icon-theme'
  'libpulse'
  'libwebp'
  'python'
  'python-argcomplete'
  'python-numpy'
  'python-onnxruntime'
  'python-opencv'
  'python-pillow'
  'python-pyqt6'
  'python-rapidocr'
  'qt6-imageformats'
  'qt6-svg'
  'vulkan-driver'
  'vulkan-icd-loader'
)
makedepends=('python-build' 'python-hatchling' 'python-installer')
checkdepends=('noto-fonts' 'noto-fonts-cjk' 'python-pytest')
optdepends=(
  'pipewire-pulse: live subtitles of the system audio (or pulseaudio)'
  'spectacle: screenshots for --image region on KDE Plasma'
  'gnome-screenshot: screenshots for --image region on GNOME'
  'grim: screenshots for --image region on wlroots compositors'
  'wl-clipboard: images from the clipboard on Wayland'
  'noto-fonts-cjk: Chinese, Japanese and Korean text in the overlay and windows'
)
conflicts=('python-transcribe-cpp')
_tcwheels=(
  "transcribe_cpp-$_tcver-py3-none-any.whl"
  "transcribe_cpp_native-$_tcver-py3-none-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl"
)
source=(
  "$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
  "https://files.pythonhosted.org/packages/ac/09/9b0707b0a33cf0c73859f9169e3c75c859ae38890e9a454f10d478e4a3c5/${_tcwheels[0]}"
  "https://files.pythonhosted.org/packages/3a/05/92dc97bdb90e53bbd6c9fca180e75039190a159e0ad2b3224e86339d9cc6/${_tcwheels[1]}"
)
noextract=("${_tcwheels[@]}")
sha256sums=('02961d974c375c30b3b3bef49954cb4efcd1232dbe5ee0f8b88714ddb01bd42e'
            'd3402e52b15f21df19434b2114a3b7453371c88c00b7ae758da6a4574c58f9b0'
            'fbbf5c914ab5ac064ea0c2b2ea68b237b6631720e33b0ee8a864f01c93096c21')

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
  for shell in bash zsh fish; do
    PYTHONPATH="$PWD" python -c 'import sys; from sublay.completion import script; print(script(sys.argv[1]))' \
      "$shell" > "completion.$shell"
  done
}

check() {
  rm -rf test-env
  python -m venv --system-site-packages test-env
  for wheel in "$pkgname-$pkgver"/dist/*.whl "${_tcwheels[@]}"; do
    test-env/bin/python -m installer "$wheel"
  done
  cd "$pkgname-$pkgver"
  # The style tests need ruff, ty and deno, the project's development tools.
  QT_QPA_PLATFORM=offscreen ../test-env/bin/python -m pytest --ignore tests/test_style.py
}

package() {
  cd "$pkgname-$pkgver"
  for wheel in dist/*.whl "${_tcwheels[@]/#/$srcdir/}"; do
    python -m installer --destdir="$pkgdir" "$wheel"
  done

  install -Dm644 completion.bash "$pkgdir/usr/share/bash-completion/completions/sublay"
  install -Dm644 completion.zsh "$pkgdir/usr/share/zsh/site-functions/_sublay"
  install -Dm644 completion.fish "$pkgdir/usr/share/fish/vendor_completions.d/sublay.fish"

  install -Dm644 sublay/icons/sublay.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/sublay.svg"
  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/sublay.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=sublay
GenericName=Subtitles and translation
Comment=Live and offline subtitles and translation of audio, video and images
Exec=sublay
Icon=sublay
Terminal=false
Categories=Utility;Accessibility;
StartupNotify=false
EOF

  local site
  site=$(python -c 'import site; print(site.getsitepackages()[0])')
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  ln -s "$site/transcribe_cpp_native-$_tcver.dist-info/licenses" "$pkgdir/usr/share/licenses/$pkgname/transcribe-cpp"
}
