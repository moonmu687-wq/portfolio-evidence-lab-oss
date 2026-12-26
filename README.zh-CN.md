# Portfolio Evidence Lab

[![Quality](https://github.com/moonmu687-wq/portfolio-evidence-lab-oss/actions/workflows/ci.yml/badge.svg)](https://github.com/moonmu687-wq/portfolio-evidence-lab-oss/actions/workflows/ci.yml)
[![Python 3.12 and 3.13](https://img.shields.io/badge/Python-3.12%20%7C%203.13-blue)](pyproject.toml)
[![MIT license](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Release](https://img.shields.io/github/v/release/moonmu687-wq/portfolio-evidence-lab-oss)](https://github.com/moonmu687-wq/portfolio-evidence-lab-oss/releases/latest)

沿着基金之间的持有关系，查清组合里有多少资金投向同一只股票，多少资产仍无法识别。这个 Python 工具也能估算组合风险，并保存每次计算用到的数据和代码，方便复核。

**[打开交互演示](https://moonmu687-wq.github.io/portfolio-evidence-lab-oss/?lang=zh)** · [English](README.md) · [下载 HTML 报告](https://github.com/moonmu687-wq/portfolio-evidence-lab-oss/releases/latest/download/Portfolio_Decision_Report.html) · [下载含 CSV 和 JSON 的完整报告包](https://github.com/moonmu687-wq/portfolio-evidence-lab-oss/releases/latest/download/synthetic-demo.zip)

## 四只基金，一只股票

买了四只基金，有多少资金投向了股票 X（`US:SYNTH_A`）？在这个虚构组合中，基金 A 和 B 直接持有 X，合计占组合净资产的 **25.75%**。联接基金 D 又把 80% 的资产投向 A。这条间接路径给组合增加了 **5.40 个百分点** 的 X 敞口。

| 持有路径 | 计算过程 | 占组合净资产 |
| --- | ---: | ---: |
| A → X | 35% × 45% | 15.75% |
| B → X | 25% × 40% | 10.00% |
| D → A → X | 15% × 80% × 45% | 5.40% |
| **可确认的 X 敞口** | | **31.15%** |

其他已识别资产占 40.75%，还有 **28.10%** 的资产缺少明细。由于示例只包含多头持仓，31.15% 是根据现有披露能确认的下限。

在[交互演示](https://moonmu687-wq.github.io/portfolio-evidence-lab-oss/?lang=zh)里，把 D 的权重从 15% 调到 0%，看看第三条路径消失后，敞口会降到多少。D 的权重可在 0–40% 之间调整，防御基金 C 反向等额变化，A 和 B 保持不变。全部产品、持仓、净值和金额均为虚构。

[查看示例数据](src/portfolio_lab/demo.py) · [查看穿透算法](src/portfolio_lab/exposure.py) · [核对原始组合](tests/test_demo.py) · [核对 41 种情景](tests/test_interactive_demo.py)

<details>
<summary>查看程序生成的报告和风险贡献图</summary>

![合成数据报告中的已识别资产与未知部分](docs/demo/report-overview.png)

在初始组合中，基金 A（990001）的资金权重为 35%，其波动率贡献占组合估计波动率的约 49%。

![虚构组合的资金权重与波动率贡献](docs/demo/report-weights.png)

单独下载 HTML 即可用浏览器阅读，无需安装 Python。如需打开报告引用的 CSV 和 JSON，请先解压[完整报告包](https://github.com/moonmu687-wq/portfolio-evidence-lab-oss/releases/latest/download/synthetic-demo.zip)。[演示说明](docs/demo/README.md)

</details>

## 离线体验

如只需交互演示，用浏览器打开源码中的 `docs/index.html` 即可。如需生成完整报告，请执行以下步骤。

先激活 Python 3.12 或 3.13 虚拟环境。如果已在仓库根目录，可跳过前两行。

```sh
git clone https://github.com/moonmu687-wq/portfolio-evidence-lab-oss.git
cd portfolio-evidence-lab-oss
python -m pip install -c requirements.lock .
portfolio-lab demo --destination demo-workspace
```

按命令输出的路径打开 HTML 报告。安装时需要下载依赖，随后可离线运行演示，无需账户或密钥。每次运行请指定一个尚不存在的目录。

## 核验与重放

把 `RUN_ID` 换成输出路径中 `runs/` 和 `Portfolio_Decision_Report.html` 之间的目录名。核验和重放需要上一步生成的本地工作区，下载的报告包只含输出文件。

```sh
portfolio-lab verify demo-workspace/private/runs/RUN_ID/manifest.json --root demo-workspace
portfolio-lab replay demo-workspace/private/runs/RUN_ID/manifest.json --root demo-workspace --destination replay-workspace
```

核验会比对输入、代码和输出文件的哈希值，原始披露的准确性仍需单独核对。重放会在新目录中执行保存的代码，要求 Python 和依赖版本与原记录一致。只重放来源可信的工作区。

## 使用自己的数据

另取一份独立的源码副本，按照[输入说明](docs/DATA.md)准备 `positions.csv`、人民币总回报净值、带日期的持仓明细和研究配置。在该副本的根目录运行以下命令。

```sh
portfolio-lab import-csv positions.csv --output private/ssot/raw.json
portfolio-lab run --root .
```

程序会检查日期和循环持有关系，核对权重合计，估算披露不完整时的持仓重合度上下界。报告还会展示波动率贡献、回撤、历史周度 CVaR，并结合费用和按时间划分的样本外表现比较受约束的候选组合。比较结果仅供研究。

## 版本与维护

[下载发行版](https://github.com/moonmu687-wq/portfolio-evidence-lab-oss/releases/latest)可获得 wheel、源码包、合成报告和 SHA-256 校验值。CI 在 Linux、Windows 上分别用 Python 3.12 和 3.13 测试安装、核验与重放。代码和文档编写使用了 AI 辅助。

[开发与测试命令](README.md#development) · [贡献指南](CONTRIBUTING.md) · [变更记录](CHANGELOG.md) · [维护说明](docs/MAINTENANCE.md)

## 数据边界

请勿把私人工作区、真实账户报告或密钥提交到代码仓库或公开问题中。公开演示和发布流程使用合成数据。第三方数据的访问和再分发权限由提供方规定，使用前请核对[数据来源登记](docs/DATA_SOURCES.md)。[MIT 许可](LICENSE)适用于本项目代码。
