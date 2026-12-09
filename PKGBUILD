# Maintainer: Takahashi Rinta <1586182829@qq.com>

pkgname=kanesumi-runtime
pkgver=0.2.0
pkgrel=1
pkgdesc='Kanesumi runtime resources: UI translations and version stamp (data only)'
arch=('any')
url='https://github.com/ProjectArcturius/Kanesumi'
license=('Apache-2.0')
# 字体只声明依赖，不打包字体文件：应用走系统字体，运行时包只装数据。
depends=('noto-fonts' 'noto-fonts-cjk')
# 门户缺失时应用照常启动，只是文件选择 / 打开 URI / 外观设置返回不可用。
optdepends=(
  'xdg-desktop-portal: file chooser, open URI and appearance settings (portal frontend)'
  'xdg-desktop-portal-gtk: generic backend when the desktop does not ship one (portal backend)'
)
source=("$pkgname-$pkgver.tar.gz::https://github.com/ProjectArcturius/Kanesumi/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('7cf48ec55d98be3a0a734ee7593b196bb69232b3d25ce1e501c5e126c499b6a2')

prepare() {
  cd "Kanesumi-$pkgver"
  # 版本真源是 kanesumi-i18n 的 crate 版本；两处不一致时直接失败，避免装出与库不符的标记。
  local crate_ver
  crate_ver=$(sed -n 's/^version = "\(.*\)"/\1/p' kanesumi-i18n/Cargo.toml | head -n1)
  if [[ $crate_ver != "$pkgver" ]]; then
    printf 'pkgver=%s 与 kanesumi-i18n 版本 %s 不一致\n' "$pkgver" "$crate_ver" >&2
    return 1
  fi
}

package() {
  cd "Kanesumi-$pkgver"
  for tag in en-US ja-JP zh-CN zh-TW; do
    install -Dm644 "kanesumi-i18n/i18n/$tag/common.ftl" \
      "$pkgdir/usr/share/kanesumi/i18n/$tag/common.ftl"
  done
  install -d "$pkgdir/usr/share/kanesumi"
  printf '%s\n' "$pkgver" >"$pkgdir/usr/share/kanesumi/VERSION"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
