# classicuo-launcher-bin

AUR-пакет с официальным Linux-бинарником **ClassicUO Launcher** — лаунчера
для клиента Ultima Online [ClassicUO](https://www.classicuo.org/).

## Состав пакета

| Файл | Назначение |
| --- | --- |
| `PKGBUILD` | Рецепт сборки пакета |
| `.SRCINFO` | Метаданные для AUR (генерируются из `PKGBUILD`) |
| `classicuo-launcher.sh` | Обёртка запуска из пользовательского каталога |
| `classicuo-launcher.desktop` | Ярлык для меню приложений |
| `classicuo-launcher.png` | Иконка приложения (256×256) |

Бинарник скачивается с официального репозитория `ClassicUO/deploy` и
закреплён на конкретном коммите, поэтому контрольная сумма стабильна.
Локальный файл `ClassicUOLauncher` из этой папки полностью совпадает с
загружаемым (SHA-256 `2c17ae32…`).

Лаунчер устанавливает и обновляет клиент ClassicUO в подкаталоге `ClassicUO`
рядом со своим исполняемым файлом. Поэтому сам бинарник ставится в
`/usr/lib/classicuo-launcher`, а `/usr/bin/classicuo-launcher` — это обёртка:
при первом запуске она копирует бинарник в `~/ClassicUOLauncher` и запускает
копию оттуда. Так встроенный апдейтер может писать в
`~/ClassicUOLauncher/ClassicUO`. Каталог можно переопределить переменной
`CLASSICUO_LAUNCHER_DIR`.

## Сборка и установка

```bash
cd classicuo-launcher-bin
makepkg -si
```

После установки лаунчер доступен как `classicuo-launcher` и в меню
приложений как **ClassicUO Launcher**.

## Публикация в AUR

Имя пакета — `classicuo-launcher-bin`.

```bash
# 1. Создайте пакет classicuo-launcher-bin на https://aur.archlinux.org
# 2. Склонируйте пустой репозиторий:
git clone ssh://aur@aur.archlinux.org/classicuo-launcher-bin.git
cd classicuo-launcher-bin

# 3. Скопируйте сюда PKGBUILD, .SRCINFO, .desktop и .png
# 4. Проверьте и отправьте:
makepkg --printsrcinfo > .SRCINFO
git add PKGBUILD .SRCINFO classicuo-launcher.sh \
  classicuo-launcher.desktop classicuo-launcher.png
git commit -m "classicuo-launcher-bin 0.1.0.20261008-2"
git push
```

## Обновление пакета

1. Возьмите SHA нового коммита из
   <https://github.com/ClassicUO/deploy/commits/main/launcher/linux-x64>.
2. Обновите `_commit` и `pkgver` (формат `<версия приложения>.<дата коммита>`).
3. Пересчитайте суммы и метаданные:

```bash
updpkgsums
makepkg --printsrcinfo > .SRCINFO
```

## Примечание

Встроенный самоапдейтер лаунчера работает: обёртка запускает копию бинарника
из `~/ClassicUOLauncher`, поэтому лаунчер может обновлять и себя, и клиент
ClassicUO. Пакет остаётся базовой версией: при обновлении пакета обёртка
заменяет копию, только если бинарник из пакета новее, и не перезаписывает
копию, которую лаунчер обновил сам.
