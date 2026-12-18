# DNS Forge · 公共 DNS 规则

适用于 AdGuard Home 的七源聚合订阅，无需登录。每六小时检查一次，有变化才发布。已有四源订阅自动升级；请避免同时启用这些独立列表。

```text
https://github.com/qwe795138426/dns-forge-public/releases/latest/download/adguard.txt
```

## 署名与许可

<!-- credits-start -->
DNS Forge 对以下七份由 [AdGuard Team / HostlistsRegistry](https://github.com/AdguardTeam/HostlistsRegistry) 编译的 DNS 列表移除注释、按顺序合并并去除完全相同的规则行。自 2026-12-18 起修改；各版本修改日期见 Release。非原作者发布，原作者保留版权，无担保。

| 列表 | 作者和项目 | 许可 |
|---|---|---|
| AdGuard DNS Popup Hosts | [AdGuard Team、EasyList、ABPindo](https://adguardteam.github.io/AdGuardSDNSFilter/Filters/adguard_popup_filter.txt) | [GPL-3.0](https://github.com/AdguardTeam/AdguardSDNSFilter/blob/master/LICENSE) |
| AWAvenue Ads Rule | [TG-Twilight 与贡献者](https://github.com/TG-Twilight/AWAvenue-Ads-Rule) | [GPL-3.0](https://github.com/TG-Twilight/AWAvenue-Ads-Rule/blob/main/LICENSE) |
| OISD Big | [Stephan van Ruth / sjhgvr](https://oisd.nl/faq#license) | [GPL-3.0](https://github.com/sjhgvr/oisd/blob/main/LICENSE) |
| uBlock Origin Badware risks | [uBlock Origin / uAssets contributors](https://github.com/uBlockOrigin/uAssets/blob/master/filters/badware.txt) | [GPL-3.0](https://github.com/uBlockOrigin/uAssets/blob/master/LICENSE) |
| AdGuard DNS filter | [AdGuard Team、EasyList、EasyPrivacy 等](https://adguardteam.github.io/AdGuardSDNSFilter/Filters/filter.txt) | [GPL-3.0](https://github.com/AdguardTeam/AdguardSDNSFilter/blob/master/LICENSE) |
| HaGeZi Pro | [HaGeZi 及贡献者](https://github.com/hagezi/dns-blocklists) | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) |
| anti-AD | [privacy-protection-tools / gently](https://github.com/privacy-protection-tools/anti-AD) | [MIT](https://github.com/privacy-protection-tools/anti-AD/blob/master/LICENSE)，Copyright (c) 2017-2019 gently，原许可保留。 |

构建代码、聚合列表、未改写的七份输入与许可全文：https://github.com/qwe795138426/dns-forge-public/releases/latest 。每版 sources.zip 按表中顺序保留输入与上游文件头。
<!-- credits-end -->

## 独立订阅（不包含在七源文件中）

这些列表有的可以单独再分发，并非全部禁止公开。以下直接使用上游托管的适配版，避免在同一份去重文本中丢失原授权边界。按需要添加，无需 GitHub 账号。

| 作者与规则 | 单独处理原因 | AGH 订阅 |
|---|---|---|
| [AdAway / Kicelo、Dominik Schuermann](https://adaway.org/hosts.txt) | CC BY 3.0 | [AdAway](https://adguardteam.github.io/HostlistsRegistry/assets/filter_2.txt) |
| [Dan Pollock](http://someonewhocares.org/hosts/zero/) | 仅非商业、保留署名与网址 | [Pollock](https://adguardteam.github.io/HostlistsRegistry/assets/filter_4.txt) |
| [Peter Lowe](https://pgl.yoyo.org/adservers/) | 作者允许合并上网，未明确 GPL 再许可 | [Peter Lowe](https://adguardteam.github.io/HostlistsRegistry/assets/filter_3.txt) |
| [malware-filter、OpenPhish、IPThreat、PhishTank](https://gitlab.com/malware-filter/phishing-filter#license) | 产物 CC BY-SA 4.0 | [Phishing](https://adguardteam.github.io/HostlistsRegistry/assets/filter_30.txt) |
| [217heidai](https://github.com/217heidai/adblockfilters) | 含 Pollock 等多来源 | [AdBlock DNS](https://raw.githubusercontent.com/217heidai/adblockfilters/dist/adblockdns.txt) |
| [Cats-Team](https://github.com/Cats-Team/AdRules#license) | 产物继承各自许可，非脚本 0BSD | [AdRules](https://adguardteam.github.io/HostlistsRegistry/assets/filter_29.txt) |
| [Steven Black 与数据源作者](https://github.com/StevenBlack/hosts/blob/master/hosts) | 仓库 MIT，原始 hosts 含额外条款 | [Steven Black](https://adguardteam.github.io/HostlistsRegistry/assets/filter_33.txt) |
| [badmojr / 1Hosts](https://github.com/badmojr/1Hosts) | MPL-2.0 文件级许可 | [1Hosts Lite](https://adguardteam.github.io/HostlistsRegistry/assets/filter_24.txt) |

## 验证与构建

下载同一 Release 的全部四个附件，在同一目录运行 `sha256sum -c SHA256SUMS`。`manifest.json` 记录输入哈希和新增行数。构建器采用 [GPL v3](LICENSE)。使用 Python 3.10+ 和 curl，运行 `python3 -m unittest && python3 build.py` 可从上游构建。网络、列表格式或最小规模校验失败时不发布。

也可以解压 `sources.zip` 后在解压目录内离线复现订阅：

```sh
python3 - <<'PY'
from build import ROOT, build, json
sources=json.loads((ROOT/'sources.json').read_text())
inputs=[(ROOT/f'inputs/{i}.txt').read_bytes() for i in range(1,len(sources)+1)]
build(sources, inputs, ROOT/'dist')
PY
```
