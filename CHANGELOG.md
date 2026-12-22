# Smart Pao Home DNS 核心中文更新日志

> 仓库清单更新时间：`2026-12-22T15:38:18Z`  
> Release 标签：`cores-latest`  
> 二进制仓库：https://github.com/yousalovehanser/smart-pao-home-dns-cores

## AdGuard Home（v1.0.2-spahdns.11）

- 来源：`yousalovehanser/smart-pao-home-dns-cores custom spahdns build`
- 上游发布时间：`2026-12-22T15:38:18Z`
- 发布页面：https://github.com/yousalovehanser/smart-pao-home-dns-cores/blob/main/CHANGELOG.md
- 说明：定制版，含 Smart Pao Home DNS 控制台（含 PaoPao-Pref 缓存预热）；周更不会覆盖此资产

**中文更新日志：**

- 新增「立即保存缓存（BGSAVE）」按钮，可将当前内存中的 Redis 缓存立即写入 redis_dns_v2.rdb
- 显示待保存变更数量和后台保存状态（空闲 / 正在后台保存 / 上次保存失败）
- 触发 BGSAVE 后自动刷新 RDB 文件大小、修改时间和最近保存时间
- 后台保存不影响正常 DNS 查询，适合在重启容器或维护前手动落盘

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
