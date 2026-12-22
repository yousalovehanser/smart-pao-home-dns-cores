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
