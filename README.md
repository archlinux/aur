# 用 goquark 循环转存下载夸克分享链接

本目录提供一个脚本 [`quark_share_loop.py`](quark_share_loop.py)，解决如下需求：

> 用 goquark 直接下载分享的链接；如果不能直接下载，就一个文件夹一个文件夹地转存到
> 自己的网盘里，再下载；下载完成后删除网盘里的内容，再重复转存和下载的过程。

## 一、可行性调研结论

### 1.1 直接下载分享链接：**不可行**

在本机 `goquark 1.2.0`（`/usr/bin/goquark`）上验证：

- CLI 命令只有：`login / logout / device / whoami / ls / download / downloads / update / tui / mcp / version`。
- `download` 只接受**自己网盘里的路径或 fid**，不接受分享链接。实测：

  ```text
  $ goquark download 'https://pan.quark.cn/s/0000000000000000' /tmp/probe
  error: path not found: /https://pan.quark.cn/s/0000000000000000 (missing https:)
  ```

- GoQuark 的 MCP 工具里也没有 share / save / delete 能力。
- 因此不存在“把分享链接直接交给 goquark 下载”的路径；任何声称可以的做法都需要绕过 goquark，
  自己处理分享 API（那已经不是 goquark 了）。

脚本提供了 `--direct-probe` 开关，用事实再次验证这一点（只读，无副作用）。

### 1.2 转存 → 下载 → 删除 → 重复：**可行**

夸克 PC Web 端有一套未公开的 HTTP API，社区项目（如
[quark-auto-save](https://github.com/Cp0204/quark-auto-save)、
[Pearsoon/quark](https://github.com/Pearsoon/quark)、
[clouddrive-auto-save API 手册](https://github.com/zhaocongqi/clouddrive-auto-save/blob/main/docs/quark_apis.md)）
已稳定使用多年。本脚本复用 **goquark 已经登录好的 cookie 与设备参数**，直接调用这些 API：

| 步骤 | 接口 | 说明 |
| --- | --- | --- |
| 取分享凭证 | `POST /1/clouddrive/share/sharepage/token` | 用 `pwd_id`（和可选提取码）换 `stoken` |
| 列分享内容 | `GET /1/clouddrive/share/sharepage/detail` | 分页列出某个文件夹的条目，含 `fid`/`share_fid_token`/`dir` |
| 转存 | `POST /1/clouddrive/share/sharepage/save` | 把一批条目转存到自己的网盘，返回 `task_id` |
| 等任务 | `GET /1/clouddrive/task` | 轮询直到 `status=2`（完成） |
| 下载 | `goquark download <fid> <本地路径>` | 调用 goquark 真正把文件落地到本地（高速、分片、断点续传） |
| 删除 | `POST /1/clouddrive/file/delete` | 把刚转存的顶层节点移入回收站 |
| 可选彻底删除 | `POST /1/clouddrive/file/recycle/remove` | 从回收站清除（`--purge-recycle`） |

**为什么这样可行：**

1. goquark 自己的核心库就是这套 API 的封装（域名 `drive-pc.quark.cn`，参数 `pr=ucpro&fr=pc&ve=3.24.0`，
   请求头带 `ut/guid/mi` 设备标识和登录 cookie）。本脚本逐项复刻了这些约定，
   所以不需要二次登录，也不会与 goquark 的登录态/下载队列冲突。
2. 转存只搬动“引用”，几乎不消耗流量，适合一次性下载大分享。
3. 下载仍然走 goquark，保留其多连接加速与断点续传。
4. 删除只删本轮转存产生的顶层 fid，不会误删用户原有文件。

**必须说明的风险与限制：**

- 这是**非官方接口**，夸克随时可能变更；失效时脚本会报出具体接口与错误码，需要跟进适配。
- 转存有配额/频率限制（单次建议 ≤100 项，脚本已分批；转存任务可能触发容量不足）。
- 分享可能是“套娃”结构（文件夹里还有文件夹）。脚本用**队列逐文件夹**处理，每一轮只转存一个文件夹，
  下载完就删，符合“一个文件夹一个文件夹转存”的要求。
- 删除是不可逆操作：默认只移入回收站；`--purge-recycle` 会彻底删除，请谨慎。
- 请只对自己有权下载的内容使用，遵守夸克网盘服务条款与目标内容的版权要求。

## 二、准备

1. 安装 Python 3.8+ 与依赖：

   ```bash
   pip install requests
   ```

2. 确认 goquark 已登录（本脚本直接复用其登录态，不另行登录）：

   ```bash
   goquark whoami
   ```

3. 确认 goquark 可执行文件路径，默认是 `/usr/bin/goquark`（可用 `--goquark` 覆盖）。

## 三、用法

### 3.1 验证“直下不可行”（只读）

```bash
python3 quark_share_loop.py --direct-probe 'https://pan.quark.cn/s/xxxxxxxxxxxxxxxx'
```

预期输出：goquark 报 `path not found`，脚本结论为不可直下，并给出可行方案。退出码 1 表示“不可直下”。

### 3.2 试运行（不产生任何副作用）

```bash
python3 quark_share_loop.py --dry-run -v \
  'https://pan.quark.cn/s/xxxxxxxxxxxxxxxx#/list/share'
```

会打印：解析出的 `pwd_id`、入口 fid、每个待处理目录、将转存的条目、将下载的文件、将删除的顶层 fid。
`--dry-run` 仍会**只读**调用分享详情接口，因此能真实反映分享内容。

### 3.3 正式执行

```bash
python3 quark_share_loop.py \
  'https://pan.quark.cn/s/xxxxxxxxxxxxxxxx#/list/share'
# 默认下载到 goquark 配置里的 download_dir；想换目录时加 --out DIR
```

流程（对每个文件夹重复）：

1. 列出该文件夹的分享条目；
2. 把条目转存到网盘根目录，等待任务完成，记录新生成的顶层 fid；
3. 对该文件夹里的每个文件调用 `goquark download <fid> <本地路径>`，并等待下载队列完成；
4. 下载全部成功后删除第 2 步产生的顶层 fid（移入回收站）；
5. 把子文件夹压入队列，进入下一轮。

### 3.4 常用参数

| 参数 | 作用 |
| --- | --- |
| `--passcode 1234` | 提取码（也可写在链接 `?pwd=1234`） |
| `--out DIR` | 本地下载根目录；**不指定时读取 goquark 配置里的 `download_dir`**（本机为 `/data/Download`），配置缺失时回退到 goquark 默认的 `~/Downloads/GoQuark` |
| `--max-cycles N` | 最多执行 N 轮，便于先小批量验证 |
| `--only 路径` | 只处理指定路径（完整路径，如 `合集/子文件夹`）；祖先目录会自动放行遍历。用于小范围测试 |
| `--max-files N` | 最多下载 N 个文件，测试时可设 1 |
| `--keep-cloud-copy` | 下载后保留网盘副本（不删除） |
| `--keep-cloud-copy-on-error` | 仅当有下载失败时保留副本（默认就是失败保留） |
| `--stop-on-error` | 任一文件下载失败就终止 |
| `--purge-recycle` | 删除后额外从回收站彻底清除（危险） |
| `--state FILE` | 断点状态文件，默认 `~/.config/goquark/share_loop_state.json` |
| `--dry-run` / `--yes` | 试运行 / 跳过交互确认 |
| `-v` / `-vv` | 更详细日志 |

### 3.5 断点续跑与失败处理

- 每个文件夹成功处理后，把 `(pwd_id, 分享路径)` 记入状态文件；重跑会跳过已完成目录。
- 某轮有文件下载失败时，脚本**保留该轮转存的网盘副本**并记入错误汇总，方便人工排查后重跑。
- 登录态失效会提示先运行 `goquark login`；分享失效/提取码错误会给出 fatal 错误码并停止。

### 3.6 退出码

| 退出码 | 含义 |
| --- | --- |
| 0 | 全部成功（或直下探测成功） |
| 1 | 直下探测结论为“不可直下” |
| 2 | 用户取消 |
| 3 | 有文件下载失败 |
| 4 | 分享不可恢复（失效/提取码错误/违规） |
| 5 | 登录态失效 |
| 6 | 其它 API / 配置错误 |
| 130 | 用户中断（Ctrl+C） |

## 四、实现细节

- 配置读取：`~/.config/goquark/config.json` 的 `session.cookies` 与 `device` 字段。
- 认证参数：`pr=ucpro`、`fr=pc`、`uc_param_str=`、`sys=<platform>`、`mi=<device_name>`、
  `ve=3.24.0`、`ut=<login_ut|uc_guid>`、`guid=<wsguid>`，与 GoQuark `internal/client` 完全一致。
- 下载等待：轮询 `goquark downloads --json`，按 `fid` 匹配任务状态；兼容多种 JSON 结构。
  若文件名被 goquark 改名或落到默认下载目录，脚本会按文件名/时间查找并移动到 `--out`。
- 所有 API 调用失败会重试 3 次（登录失效和业务 fatal 错误不重试）。
- 转存分批：默认每批 100 项（与社区工具的 `save_as_top_fids` 上限一致）。

## 五、自检（未触碰真实账号/云端数据）

```bash
python3 -m py_compile quark_share_loop.py
python3 quark_share_loop.py --help
```

更完整的单元/离线自检见 `test_quark_share_loop.py`（纯函数与状态文件，不发网络请求）：

```bash
python3 -m unittest -v test_quark_share_loop.py
```

## 六、实测记录（2026-12-06，链接 `https://pan.quark.cn/s/702ab3228850`）

用真实账号对该链接做了分阶段实测（未下载任何大文件）：

| 阶段 | 结果 |
| --- | --- |
| `--direct-probe` | goquark 报 `path not found`，确认无法直下分享链接 |
| `--dry-run` | 成功列出 19 个目录、数百个条目；转存/下载计划正确 |
| API 链路 | stoken、detail、save 提交、task 轮询、capacity 查询均正常工作 |
| 实际转存 | **失败**：服务端返回 `capacity limit`（`remain_capacity=-9.36GB`，该分享约 85GB），账号已超额 18.7GB/10GB |
| 残留检查 | 失败任务 `save_as_top_fids=[]`，未产生任何网盘残留；回收站条目均为历史数据 |

**关键结论：**

- 分享是多层文件夹结构，脚本的逐文件夹队列遍历正确（dry-run 精确列出每层的条目数）。
- `--only` 必须使用**完整路径**（如 `玄学八字命理系列教程合集/楚恒~符法八字化解`）；只写末级目录名无法让脚本定位祖先路径。
- 夸克在转存文件夹时会按**整棵子树的体积**预留空间（即使只提交 1 个文件夹 fid，任务里的 `save_as_sum_num` 也是 420）。因此网盘已超额时，任何转存都会被拒绝——这不是脚本 bug，需要先清理网盘/回收站到配额以内。
- 脚本已增加前置容量检查：启动时用 `goquark whoami` 检查用量，超额时打印警告；容量不足的任务错误会给出“还差多少 GB”的明确提示。
- 已修正两处实现问题：① 下载必须使用转存后返回的**网盘新 fid**（`save_as_top_fids`），不能用分享 fid；② `goquark downloads` 任务等待改为跟踪具体 fid 的消失，避免被下载队列里其它 60+ 个任务干扰。
- 同名本地文件已存在时会跳过下载，避免重复拉取（该账号的 goquark 队列里已有这批文件的 70 个下载任务）。

**要完成完整端到端测试，需要：** 先把夸克网盘用量降到配额以内（清理根目录或回收站），然后再运行：

```bash
python3 quark_share_loop.py --yes --only '玄学八字命理系列教程合集/楚恒~符法八字化解' \
  --max-files 1 --out /tmp/qqshare-e2e 'https://pan.quark.cn/s/702ab3228850#/list/share'
```

## 七、免责声明

本脚本为独立实现，与夸克、UC、阿里巴巴及 GoQuark 项目无隶属或授权关系。
仅用于个人学习与研究；请自行评估账号、数据、版权与服务条款风险。使用前请阅读
[GoQuark 的免责声明](https://github.com/ButterFuture/GoQuark/blob/main/DISCLAIMER.md)。
