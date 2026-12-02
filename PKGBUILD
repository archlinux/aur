# Maintainer: xmengnet <my@liyp.cc>

pkgname=openvaala
pkgver=0.8.7
pkgrel=2
pkgdesc='Self-hostable agent runtime with desktop, WebView, terminal, ACP and Codex clients'
arch=('x86_64' 'aarch64')
url='https://github.com/VaalaCat/openvaala'
license=('MIT')
# GTK 3 和 WebKitGTK 由 MyGo 用 purego 在运行时加载，不需要 cgo。
depends=('gtk3' 'webkit2gtk-4.1')
# 发布 tag 已包含构建好的 www/out/web，构建不需要 Node.js 与 pnpm。
makedepends=('go>=1.27.3')
options=('!strip' '!debug')

source=("${pkgname}-${pkgver}.tar.gz::https://github.com/VaalaCat/openvaala/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('d2060f3f15ff4d1bb228559eb45288ca73e49f641a4af2b4d5092be4f7b76143')

_srcname="${pkgname}-${pkgver}"

if [[ $CARCH == x86_64 ]]; then
  _goarch=amd64
elif [[ $CARCH == aarch64 ]]; then
  _goarch=arm64
else
  echo "Unsupported architecture: $CARCH" >&2
  exit 1
fi

build() {
  cd "${srcdir}/${_srcname}"

  if [[ ! -f www/out/web/index.html ]]; then
    echo 'error: the release archive has no built WebUI (www/out/web/index.html)' >&2
    return 1
  fi

  # mygo.json 里的版本是仓库创建时的 0.2.0，MyGo 从它取应用版本。
  sed -i "s/\"version\": \"[^\"]*\"/\"version\": \"${pkgver}\"/" mygo.json

  export GOWORK=off
  export CGO_ENABLED=0
  export GOFLAGS='-buildvcs=false -buildmode=pie'
  export MYGO_LDFLAGS="-X github.com/VaalaCat/openvaala/pkg/defs.buildVersion=${pkgver} -bindnow"

  # go.mod 固定 MyGo 的版本，与上游 script/build-desktop.sh 一致。
  go run github.com/egoist/mygo/cmd/mygo build \
    -platform "linux/${_goarch}" -o "${srcdir}/build"
}

package() {
  cd "${srcdir}/${_srcname}"

  local _stage="${srcdir}/build/linux-${_goarch}"

  install -Dm755 "${_stage}/openvaala" "${pkgdir}/usr/bin/openvaala"
  install -Dm644 "${_stage}/openvaala.desktop" "${pkgdir}/usr/share/applications/openvaala.desktop"
  install -Dm644 "${_stage}/icon.svg" \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/openvaala.svg"

  # hicolor 不索引 1024 尺寸；256/512 图标从 mygo 生成的 .deb 里取出，免装图像工具。
  local _size
  for _size in 256 512; do
    install -d "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps"
    bsdtar xOf "${_stage}/openvaala_${pkgver}_${_goarch}.deb" data.tar.gz |
      bsdtar xOf - "usr/share/icons/hicolor/${_size}x${_size}/apps/openvaala.png" \
        > "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/openvaala.png"
  done

  install -d "${pkgdir}/usr/share/licenses/${pkgname}"
  install -m644 LICENSE www/THIRD_PARTY_NOTICES.md \
    "${_stage}/licenses/"*.txt "${_stage}/NotoSerif-OFL.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/"
}