# Smart Pao Home DNS 核心中文更新日志

> 仓库清单更新时间：`2026-12-22T15:13:57Z`  
> Release 标签：`cores-latest`  
> 二进制仓库：https://github.com/yousalovehanser/smart-pao-home-dns-cores

## AdGuard Home（v1.0.2-spahdns.10）

- 来源：`yousalovehanser/smart-pao-home-dns-cores custom spahdns build`
- 上游发布时间：`2026-12-22T15:13:57Z`
- 发布页面：https://github.com/yousalovehanser/smart-pao-home-dns-cores/blob/main/CHANGELOG.md
- 说明：定制版，含 Smart Pao Home DNS 控制台（含 PaoPao-Pref 缓存预热与 Redis 缓存状态）；周更不会覆盖此资产

**中文更新日志：**

- 新增「Redis 缓存状态」区域：显示 /data/redis_dns_v2.rdb 文件路径、大小、修改时间与 Redis 运行状态
- 显示 Redis 版本、内存占用、最近保存时间，以及 db0 / db1 / 总键数量
- 记录每次缓存预热任务前后的 Redis 键数量变化，便于判断本次预热带来的缓存增量
- 修正 RDB 路径解析，正确读取 82MB 的 redis_dns_v2.rdb 缓存文件信息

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
