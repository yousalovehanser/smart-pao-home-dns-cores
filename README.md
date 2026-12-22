# Smart Pao Home DNS Cores

Smart Pao Home DNS 一体化容器的 x86_64 核心二进制仓库。

## 包含的核心

| 核心 | 来源 | 更新方式 |
| --- | --- | --- |
| AdGuard Home | 本仓库维护的 **spahdns 定制版**（含 Smart Pao Home DNS 控制台、第二 DNS、网站预缓存） | 人工上传 / 定制版发布，**不会**被 AGH 官方版覆盖 |
| MosDNS | [IrineSistiana/mosdns](https://github.com/IrineSistiana/mosdns) 最新 Release 的 `mosdns-linux-amd64.zip` | 每周自动 |
| SmartDNS | [pymumu/smartdns](https://github.com/pymumu/smartdns) 最新 Release 的 `smartdns-x86_64` | 每周自动 |

## 更新源地址

清单（manifest）：

- `https://raw.githubusercontent.com/yousalovehanser/smart-pao-home-dns-cores/main/manifest.json`
- `https://github.com/yousalovehanser/smart-pao-home-dns-cores/releases/download/cores-latest/manifest.json`

二进制（Release `cores-latest`）：

- `https://github.com/yousalovehanser/smart-pao-home-dns-cores/releases/download/cores-latest/AdGuardHome`
- `https://github.com/yousalovehanser/smart-pao-home-dns-cores/releases/download/cores-latest/mosdns`
- `https://github.com/yousalovehanser/smart-pao-home-dns-cores/releases/download/cores-latest/smartdns`

## 自动更新

`.github/workflows/update-cores.yml` 每周一 03:17 UTC（北京时间 11:17）运行，也支持手动 `workflow_dispatch`：

1. 拉取 SmartDNS / MosDNS 上游最新 Release；
2. 校验 ELF、x86_64 和版本命令；
3. 更新仓库内的 `manifest.json`（记录版本、SHA256、大小、下载地址）；
4. 把最新的 `smartdns`、`mosdns`、`manifest.json` 上传到 Release `cores-latest`；
5. 保留已有的 `AdGuardHome` 定制版资产，不会被官方版替换。

## 注意

- MosDNS 当前容器内置版本为 PaoPaoDNS 配套的 `kkkgo/mosdns:240822.1`；仓库里的 MosDNS 为上游 `v5.x` x86_64 版，容器端一键更新默认应先校验/人工确认后再应用，避免配置不兼容。
- AdGuard Home 仅接受版本号包含 `spahdns` 的定制版，官方版不能用于 Smart Pao Home DNS。

<!-- BEGIN CORES CHANGELOG -->
## 核心中文更新日志

### AdGuard Home（v1.0.2-spahdns.7）

- 来源：`yousalovehanser/smart-pao-home-dns-cores custom spahdns build`
- 上游发布时间：`2026-12-22T10:10:52Z`
- 发布页面：https://github.com/yousalovehanser/smart-pao-home-dns-cores/blob/main/CHANGELOG.md
- 说明：定制版，含 Smart Pao Home DNS 控制台；周更不会覆盖此资产

**中文更新日志：**

- 新增“检查更新”和“一键更新”，可直接从项目二进制仓库下载并校验三个核心
- “核心二进制更新”卡片显示每个核心的中文更新日志、最新版本、发布时间、文件大小和可更新状态
- 在线更新前校验 SHA256、ELF x86_64 与版本号，AdGuard Home 强制要求版本号包含 spahdns 定制标识
- 保留手动上传二进制与恢复镜像内置版本功能；新核心启动失败时入口脚本会自动回滚
- 更新清单获取失败时显示中文错误提示，并保留发布页面链接和手动上传方式

### MosDNS（v5.3.4）

- 来源：`IrineSistiana/mosdns`
- 上游发布时间：`2026-01-11T11:42:56Z`
- 发布页面：https://github.com/IrineSistiana/mosdns/releases/tag/v5.3.4
- 说明：上游官方版；容器当前内置为 PaoPaoDNS 配套的 kkkgo/mosdns:240822.1。更新前请确认与当前 PaoPaoDNS 生成配置兼容，启动失败时容器会自动回滚。

**中文更新日志：**

- 更新依赖，升级到 Go 1.25
- forward：UDP 上游 1 秒无应答时会自动重发请求，避免单个 UDP 丢包导致解析报错
- forward：并发模式（concurrent > 2）下避免重复选择相同上游

### SmartDNS（Release48.5）

- 来源：`pymumu/smartdns`
- 上游发布时间：`2026-11-20T01:46:31Z`
- 发布页面：https://github.com/pymumu/smartdns/releases/tag/Release48.5

**中文更新日志：**

- 修复 HTTP/2、HTTP/3 协议相关问题
- 修复若干崩溃问题
- 修复 server-http3 使用 https:// URL 时未保留 HTTP/3 配置的问题

<!-- END CORES CHANGELOG -->
