# IndusAgent-Bench

工控大模型与 AI Agent 的可复现评测。首版先验证 IEC 61131-3 ST 任务的逐扫描判据，后续再接工业资产只读分析和合成护栏评测。无公开模型排名，未连接设备。

## 复跑首个公开开发样例

```bash
python3 eval/run_eval.py
```

Python 3.10+，零依赖。运行的是 Python 参考模型与变异模型，由固定 JSONL 期望独立判定；**ST 草案尚未由编译器执行**。目前只是评测器自检，不是模型成绩。产线、协议端点、原生 IDE、模型调用均未测试。

- [评测规则与指标](specs/metrics.md)
- [参考资料与溯源](sources/README.md)
- [共建指南](CONTRIBUTING.md)
- [离线验证回执](evidence/first-run.txt)

此包为独立首版，不是 Gemini 的原 ZIP。论文报告值、仓库同环境复跑值、演示数据不混排。

