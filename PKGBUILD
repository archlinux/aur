# Maintainer: Nicholas Yang <nicolasyang243@proton.me>
pkgname=rime-wanxiang-base-bin
pkgver=18.4.0
pkgrel=1
pkgdesc="Wanxiang Pinyin input schema for Rime (Base edition)"
arch=('any')
url="https://github.com/amzxyz/rime-wanxiang"
license=('CC-BY-4.0')
depends=('rime-prelude')
optdepends=('rime-wanxiang-gram-zh-hans: Wanxiang Chinese grammar model for improved sentence input')
provides=('rime-wanxiang-base')
conflicts=('rime-wanxiang-base')
install="${pkgname}.install"
source=("${pkgname}-${pkgver}.zip::https://github.com/amzxyz/rime-wanxiang/releases/download/v${pkgver}/rime-wanxiang-base.zip")
noextract=("${pkgname}-${pkgver}.zip")
sha256sums=('2531f0749f6b86b126c53bdca089fcd2e4052dce5d34e2cdeb9488fefb31d5d6')

_rime_data_files=(
  dicts/abbrev.dict.yaml
  dicts/cuoyin.dict.yaml
  dicts/diming.dict.yaml
  dicts/duoyin.dict.yaml
  dicts/en.dict.yaml
  dicts/jichu.dict.yaml
  dicts/mingren.dict.yaml
  dicts/mixed.dict.yaml
  dicts/yiren.dict.yaml
  dicts/zi.dict.yaml
  lua/data/chaifen.txt
  lua/data/charset.reverse.bin
  lua/data/codex_emoji.txt
  lua/data/codex_sym.txt
  lua/data/en_abbrev.txt
  lua/data/english_chinese.txt
  lua/data/others.txt
  lua/data/sentence.txt
  lua/data/tips_show.txt
  lua/data/predict.userdb.txt
  lua/wanxiang/auto_phrase.lua
  lua/wanxiang/bit.lua
  lua/wanxiang/charset_filter.lua
  lua/wanxiang/custom_phrase.lua
  lua/wanxiang/force_upper_aux.lua
  lua/wanxiang/input_statistics.lua
  lua/wanxiang/key_binder.lua
  lua/wanxiang/librime.lua
  lua/wanxiang/number_conversion.lua
  lua/wanxiang/partial_commit.lua
  lua/wanxiang/random_tools.lua
  lua/wanxiang/set_input_types.lua
  lua/wanxiang/shijian.lua
  lua/wanxiang/super_calculator.lua
  lua/wanxiang/super_comment_preedit.lua
  lua/wanxiang/super_english.lua
  lua/wanxiang/super_filter.lua
  lua/wanxiang/super_lookup.lua
  lua/wanxiang/super_processor.lua
  lua/wanxiang/super_replacer.lua
  lua/wanxiang/super_sequence.lua
  lua/wanxiang/super_symbols.lua
  lua/wanxiang/super_tips.lua
  lua/wanxiang/unicode_conversion.lua
  lua/wanxiang/user_predict.lua
  lua/wanxiang/userdb.lua
  lua/wanxiang/version_display.lua
  lua/wanxiang/wanxiang.lua
  opencc/wanxiang/Custom_Emoji.txt
  opencc/wanxiang/Custom_STPhrases.txt
  opencc/wanxiang/HKVariants.ocd2
  opencc/wanxiang/STCharacters.ocd2
  opencc/wanxiang/STPhrases.ocd2
  opencc/wanxiang/TWVariants.ocd2
  opencc/wanxiang/emoji.ocd2
  opencc/wanxiang_emoji.json
  opencc/wanxiang_s2hk.json
  opencc/wanxiang_s2t.json
  opencc/wanxiang_s2tw.json
  wanxiang.dict.yaml
  wanxiang.schema.yaml
  wanxiang_abbrev.dict.yaml
  wanxiang_abbrev.schema.yaml
  wanxiang_algebra.yaml
  wanxiang_english.dict.yaml
  wanxiang_english.schema.yaml
  wanxiang_mixedcode.dict.yaml
  wanxiang_mixedcode.schema.yaml
  wanxiang_phrase.schema.yaml
  wanxiang_reverse.dict.yaml
  wanxiang_reverse.schema.yaml
  wanxiang_symbols.yaml
)

_doc_files=(
  README.md
  custom/wanxiang.custom.yaml
  custom/wanxiang_abbrev.custom.yaml
  custom/wanxiang_mixedcode.custom.yaml
  custom/wanxiang_phrase.custom.yaml
  custom/wanxiang_reverse.custom.yaml
  custom/万象键位映射.jpg
  custom/赞赏.jpg
  custom_phrase.dict.yaml
)

_ignored_files=(
  AGENTS.md
  default.yaml
  dicts/t9_abbrev.dict.yaml
  version.txt
  wanxiang_abbrev_t9.dict.yaml
  wanxiang_abbrev_t9.schema.yaml
  wanxiang_phrase_t9.schema.yaml
  wanxiang_t9.schema.yaml
  wanxiang_t9i.schema.yaml
  weasel.yaml
)

prepare() {
  mkdir -p "${srcdir}/${pkgname}-${pkgver}"
  bsdtar -xf "${srcdir}/${pkgname}-${pkgver}.zip" -C "${srcdir}/${pkgname}-${pkgver}"
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  local _expected _actual _unexpected _missing
  _expected=$(printf '%s\n' "${_rime_data_files[@]}" "${_doc_files[@]}" "${_ignored_files[@]}" | LC_ALL=C sort)
  _actual=$(find . -type f | sed 's|^\./||' | LC_ALL=C sort)

  if [[ "$_expected" != "$_actual" ]]; then
    _unexpected=$(LC_ALL=C comm -13 <(printf '%s\n' "$_expected") <(printf '%s\n' "$_actual"))
    _missing=$(LC_ALL=C comm -23 <(printf '%s\n' "$_expected") <(printf '%s\n' "$_actual"))
    if [[ -n "$_unexpected" ]]; then
      printf 'ERROR: Unexpected file(s) neither in allowlist nor denylist:\n%s\n' "$_unexpected" >&2
    fi
    if [[ -n "$_missing" ]]; then
      printf 'ERROR: Listed file(s) missing from archive (or duplicated in lists):\n%s\n' "$_missing" >&2
    fi
    return 1
  fi

  local _file
  for _file in "${_rime_data_files[@]}"; do
    install -Dm644 "$_file" "${pkgdir}/usr/share/rime-data/${_file}"
  done

  for _file in "${_doc_files[@]}"; do
    install -Dm644 "$_file" "${pkgdir}/usr/share/doc/${pkgname}/${_file}"
  done
}
