# Smart Pao Home DNS 核心中文更新日志

> 仓库清单更新时间：`2026-12-22T15:13:12Z`  
> Release 标签：`cores-latest`  
> 二进制仓库：https://github.com/yousalovehanser/smart-pao-home-dns-cores

## AdGuard Home（v1.0.2-spahdns.10）

- 来源：`yousalovehanser/smart-pao-home-dns-cores custom spahdns build`
- 上游发布时间：`2026-12-22T15:13:12Z`
- 发布页面：https://github.com/yousalovehanser/smart-pao-home-dns-cores/blob/main/CHANGELOG.md
- 说明：定制版，含 Smart Pao Home DNS 控制台（含 PaoPao-Pref 缓存预热）；周更不会覆盖此资产

**中文更新日志：**

- 新增 PaoPao-Pref 风格缓存预热功能：支持内置预缓存域名、上传 txt 域名列表、下载官方前 100 万热门域名列表
- 支持设置 DNS 服务器/端口、并发数、查询间隔、超时、测试比例、起始行与逐域名日志，后台运行并显示进度、成功率、ETA 和日志
- 默认直连 127.0.0.1:1053（PaoPaoDNS MosDNS）预热 Redis 缓存，避免大量查询写入 AdGuard Home 查询日志；支持手动停止任务
- 首次启动自动初始化 43 个内置预缓存域名；运行记录、域名列表和预热配置持久化到 /data/spahdns/pref/

## MosDNS（v5.3.4）

- 来源：`IrineSistiana/mosdns`
- 上游发布时间：`2026-01-11T11:42:56Z`
- 发布页面：https://github.com/IrineSistiana/mosdns/releases/tag/v5.3.4
- 说明：上游官方版；容器当前内置为 PaoPaoDNS 配套的 kkkgo/mosdns:240822.1。更新前请确认与当前 PaoPaoDNS 生成配置兼容，启动失败时容器会自动回滚。

**中文更新日志：**

- 更新依赖, go1.25
- forward: UDP 上游如果1s后无应答，会自动重发请求。避免 UDP 丢一个包就是一个报错的情况。
- forward: 并发模式 (concurrent >2) 会避免选择相同上游。

## SmartDNS（Release48.5）

- 来源：`pymumu/smartdns`
- 上游发布时间：`2026-11-20T01:46:31Z`
- 发布页面：https://github.com/pymumu/smartdns/releases/tag/Release48.5

**中文更新日志：**

- 修复HTTP2，HTTP3协议相关的BUG
- 修改一些crash问题。
