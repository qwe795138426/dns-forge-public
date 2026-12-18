# DNS Forge · 公共 DNS 规则

适用于 AdGuard Home 的四源聚合订阅，无需登录。每六小时检查一次，有变化才发布。已使用此订阅时，不必再重复启用下面四份同源 DNS 列表。

```text
https://github.com/qwe795138426/dns-forge-public/releases/latest/download/adguard.txt
```

## 署名与许可

<!-- credits-start -->
DNS Forge 对以下四份由 [AdGuard Team / HostlistsRegistry](https://github.com/AdguardTeam/HostlistsRegistry) 编译的 DNS 列表移除注释、按顺序合并并去除完全相同的规则行。自 2026-12-18 起修改；各版本修改日期见 Release。非原作者发布，原作者保留版权，无担保。

| 列表 | 作者和项目 | 许可 |
|---|---|---|
| AWAvenue Ads Rule | [TG-Twilight 与贡献者](https://github.com/TG-Twilight/AWAvenue-Ads-Rule) | [GPL-3.0](https://github.com/TG-Twilight/AWAvenue-Ads-Rule/blob/main/LICENSE) |
| OISD Big | [Stephan van Ruth / sjhgvr](https://oisd.nl/faq#license) | [GPL-3.0](https://github.com/sjhgvr/oisd/blob/main/LICENSE) |
| uBlock Origin Badware risks | [uBlock Origin / uAssets contributors](https://github.com/uBlockOrigin/uAssets/blob/master/filters/badware.txt) | [GPL-3.0](https://github.com/uBlockOrigin/uAssets/blob/master/LICENSE) |
| HaGeZi Pro | [HaGeZi 及贡献者](https://github.com/hagezi/dns-blocklists) | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) |

构建代码、聚合列表、未改写的四份输入与许可全文：https://github.com/qwe795138426/dns-forge-public/releases/latest 。每版 sources.zip 按表中顺序保留输入与上游文件头。
<!-- credits-end -->

## 验证与构建

下载同一 Release 的全部四个附件，在同一目录运行 `sha256sum -c SHA256SUMS`。`manifest.json` 记录输入哈希和新增行数。构建器采用 [GPL v3](LICENSE)。使用 Python 3.10+ 和 curl，运行 `python3 -m unittest && python3 build.py` 可从上游构建。网络、列表格式或最小规模校验失败时不发布。

也可以解压 `sources.zip` 后在解压目录内离线复现订阅：

```sh
python3 - <<'PY'
from build import ROOT, build, json
sources=json.loads((ROOT/'sources.json').read_text())
inputs=[(ROOT/f'inputs/{i}.txt').read_bytes() for i in range(1,5)]
build(sources, inputs, ROOT/'dist')
PY
```
