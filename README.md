# antigravity-server-bin-beta

[Antigravity Tools](https://github.com/lbjlaq/Antigravity-Manager) 的 **headless 服务版**，
只跟随上游 beta（滚动 `preview` 发布）。从官方 `antigravity-server-linux-<arch>.tar.gz`
重打包：本地起 Web 控制台与 OpenAI 兼容 API 代理，在浏览器里管理账号、配额与令牌。

## Install

```bash
paru -S antigravity-server-bin-beta
antigravity-server-bin-beta          # 前台运行，默认监听 0.0.0.0:8045
```

打开 `http://127.0.0.1:8045` 进控制台。首次启动会在 `~/.antigravity_tools/` 生成数据
（`accounts.json`、`gui_config.json`、各 SQLite 与 `logs/`），并自动生成 API Key。

### 登录密码

Web 控制台密码**就是 API Key**（启动日志的 `🔐 Web UI Password: (Same as API Key)`）。
它不打印在日志里，存在 `gui_config.json` 的 `proxy.api_key`（`admin_password` 为 `null`
时即表示两者相同）：

```bash
jq -r '.proxy.api_key' ~/.antigravity_tools/gui_config.json
```

想自己固定，用环境变量覆盖（unit 里 `Environment=ABV_API_KEY=...`）：
`ABV_API_KEY='你的密码' antigravity-server-bin-beta`。

注意控制台的静态页面本身不做登录校验（`GET /` 恒为 200），认证作用在 `/v1` 接口上；
API 调用带 `Authorization: Bearer <api_key>`。

### 监听地址

与上游一致，默认绑 `0.0.0.0:8045`（对局域网开放）。两种收窄方式：

| 方式 | 示例 | 说明 |
| --- | --- | --- |
| 环境变量 | `ABV_BIND_LOCAL_ONLY=1 antigravity-server-bin-beta` | 值为 `1`/`true` 时绑 127.0.0.1，其余值或不设都绑 0.0.0.0 |
| 命令行参数 | `-h 127.0.0.1 -p 8045` | **`-h` 必须与 `-p` 一起给**，只给 `-h` 或 `--host=` 会被上游忽略 |

命令行参数的优先级高于环境变量：同时给 `ABV_BIND_LOCAL_ONLY=1` 和 `--host 0.0.0.0`
时以命令行为准。要绑到具体网卡（如仅 Tailscale）用 `-h 100.x.y.z -p 8045`。

这个进程持有 OAuth 令牌、账号数据与 API Key，对外开放端口前请确认网络边界。

常用环境变量（上游语义）：`ABV_API_KEY` 固定 API Key、`ABV_BIND_LOCAL_ONLY=1` 只监听
127.0.0.1、`ABV_DATA_DIR` 指定数据目录、`ABV_MAX_BODY_SIZE` 请求体上限。

需要长期附加的参数（如换端口）可写进
`${XDG_CONFIG_HOME:-~/.config}/antigravity-server-bin-beta-flags.conf`，每行一个。
注意上游只在 `-h` `-p` 成对出现时才认 `--host`，所以监听设置不要只写一行 `--host`。

`antigravity-server-bin-beta switch` 等子命令切换客户端激活账号。

### 常驻运行

包内提供用户级 unit（`/usr/lib/systemd/user/antigravity-server-bin-beta.service`），
但**安装时不会自动启用**——它一旦 enable 就会开机自启，由你决定是否要它常驻：

```bash
systemctl --user enable --now antigravity-server-bin-beta.service
loginctl enable-linger     # 可选：未登录时也保持运行
```

unit 不覆盖监听地址，行为与直接执行命令一致（`0.0.0.0:8045`）。要只绑本机：

```bash
systemctl --user edit antigravity-server-bin-beta.service
```
```ini
[Service]
Environment=ABV_BIND_LOCAL_ONLY=1
```

日志：`journalctl --user -u antigravity-server-bin-beta -f`。

## 与上游其他包的关系

- 上游同一 release 还发桌面 GUI（`.deb` / AppImage），AUR 上由 `antigravity-tools-bin`
  打包；那个包也安装 `/usr/bin/antigravity-server`，与本包抢同一路径，故互相
  `conflicts`，装一个即可
- `antigravity-manager-bin` 是**另一个上游**（Draculabo/AntigravityManager），不冲突
- 本包只取 beta：稳定版走 `antigravity-tools-bin`

## 打包说明

- 版本源是滚动 tag `preview`，每次 beta 发布覆盖同名资产；版本号取自 release name
  `… (v5.0.6-beta.2)`，写成 `pkgver=5.0.6_beta.2`（pkgver 不允许连字符）
- 上游 tarball 顶层只有 `antigravity-server` 与 `dist/`；`dist/` 是 Web 控制台静态资源，
  **不能省**，否则 server 退化成纯 API 代理、控制台 404。程序按 exe 相对路径
  `../share/antigravity/dist` 找资源，本包布局是 `/opt/<pkgname>/dist`，因此启动器显式
  设置 `ABV_DIST_PATH`
- 二进制是 Tauri + WebKitGTK 构建，`readelf -d` 的 NEEDED 含 `libwebkit2gtk-4.1.so.0`
  与 `libgtk-3.so.0`，「headless」只是不开窗口，**运行时依赖不能省**
- 上游是 5.0.6-beta 的预发布资产，`CC-BY-NC-SA-4.0` 许可，仅限非商业使用

## Feedback

Issues and pull requests are welcome at [GitHub](https://github.com/awsl1414/aur-packages).

If this package helps you, consider giving us a ⭐!
