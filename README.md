<img src="docs/assets/cover.png" alt="Vision and VLM Portfolio — Weixin Zhong" width="100%">

# Vision & VLM Portfolio

**钟伟鑫 · 计算机视觉 / 多模态算法 / 工程实现**

围绕两个 Qwen2.5-VL 项目和一个眼动算法参考模块，展示从数据构建、模型接口到后处理与结果验证的实现过程。每个模块都有代码入口、结果图和可复现的轻量演示。

[![Demo checks](https://github.com/aixiaoxin0410/vision-vlm-portfolio/actions/workflows/ci.yml/badge.svg)](https://github.com/aixiaoxin0410/vision-vlm-portfolio/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![C++](https://img.shields.io/badge/C%2B%2B-17-00599C?logo=cplusplus&logoColor=white)
![Demos](https://img.shields.io/badge/CPU_demos-reproducible-4F9F80)

| 项目 | 核心问题 | 入口 |
| --- | --- | --- |
| 文本引导轨迹预测原型 | 如何将前视图像与驾驶指令映射为未来 3 秒的 6 个轨迹点？ | [代码与说明](projects/trajectory/) |
| 面向 YOLO 标签的批量候选标注工具 | 如何把 VLM 回复变成可校验、可复核、可导出的候选标签？ | [代码与说明](projects/annotation/) |
| 眼动算法与工程参考 | 如何组织瞳孔/光斑特征、标定映射和双眼状态隔离？ | [代码与说明](projects/eye-tracking/) |

## 01 · 文本引导轨迹预测

冻结 Qwen2.5-VL 主干，通过外置可学习轨迹 Query 和 Transformer Decoder 汇聚图文特征，回归未来轨迹。配套 nuScenes 数据构建、全局到自车坐标变换、弱监督指令生成、训练与 HTTP 推理入口。

<img src="projects/trajectory/assets/trajectory_demo.png" alt="可复现的合成轨迹与弱监督指令规则演示" width="100%">

**图示来源：合成轨迹 + 真实规则代码。** 展示坐标约定与直行/左行/右行的弱监督分类，不是 Qwen 的预测精度结果。真实训练与预测的运行步骤见 [轨迹项目说明](projects/trajectory/README.md)。

## 02 · 批量候选标注

支持 zero-shot / few-shot 图文请求、批量并发、JSON 契约校验、同类框去重、YOLO 坐标转换和复核图导出。任务配置与结果绑定，防止续跑时混用类别顺序或示例配置。

<img src="projects/annotation/assets/annotation_demo.png" alt="候选标注管线：6个模拟候选经过校验保留3个，导出YOLO标签" width="100%">

**图示来源：自绘场景 + 固定回复回放。** 同一后处理链路拒绝重复框、未知类别与倒置框，导出 3 个候选；所有结果保留 `needs_human_review`。连接本地 vLLM 后可处理自己的图片，见 [标注项目说明](projects/annotation/README.md)。

## 03 · 眼动算法参考

用独立的合成眼图演示瞳孔/双光斑检测与九点标定，并提供 C++ 双 worker、状态隔离与标定会话参考。重点是算法和工程边界的清晰表达。

<img src="projects/eye-tracking/assets/eye_tracking_demo.png" alt="合成眼图的瞳孔、双光斑检测与标定演示" width="100%">

**图示来源：合成眼图 + 独立演示算法。** 不是公司产品源码或板端性能复现。可运行部分和 MediaPipe 接入参考分别列在 [眼动项目说明](projects/eye-tracking/README.md)。

## 本地快速体验

Python 3.11，CPU 即可。以下命令在仓库根目录执行，演示不下载模型或数据集。

```bash
git clone https://github.com/aixiaoxin0410/vision-vlm-portfolio.git
cd vision-vlm-portfolio
python -m venv .venv
```

激活环境：Windows 使用 `.venv\Scripts\activate`；Linux/macOS 使用 `source .venv/bin/activate`。

```bash
python -m pip install -r requirements-demo.txt
python scripts/check_all.py
python scripts/demo_all.py
```

最后一个命令重新生成三个模块的结果图及 JSON 记录；GitHub Actions 也会运行 CPU 测试和演示。Qwen 真实推理与轨迹训练依赖 GPU、模型权重及本地数据，按各模块的独立说明安装。

## 实现重点

- **可追溯的数据接口**：图像路径、位姿坐标、类别顺序、示例来源和输出字段有明确约定。
- **保留失败信息**：候选框被拒原因、单图错误与批处理统计可检查，避免把异常回复默认为成功。
- **区分训练与演示**：无权重也能验证数据和后处理逻辑；模型效果需要独立数据和实验记录。
- **维护清晰的运行边界**：轻量演示不依赖 CUDA；C++ 集成参考不冒充已交付的产品工程。

## 复现范围

| 内容 | 当前状态 |
| --- | --- |
| 轨迹规则、坐标转换与 CPU 结果图 | 可本地复现 |
| 标注解析、过滤、导出与回复回放 | 可本地复现 |
| 合成眼图检测与标定演示 | 可本地复现 |
| Qwen 真实请求、轨迹训练与模型预测 | 提供入口；本次未运行真实权重 |
| nuScenes 全量实验、真实眼图与板端测速 | 本仓库未附数据或实测结果 |

代码来源、图片生成方式、评测要求及与简历的关系见 [项目说明与结果来源](docs/PROJECT_NOTES.md)。

<details>
<summary>Repository overview (English)</summary>

A computer-vision portfolio covering language-conditioned trajectory prediction, VLM-assisted candidate annotation, and eye-tracking engineering references. CPU demos exercise real data transformations, validation, export, detection, and calibration logic using clearly labeled synthetic inputs or replay fixtures. Model weights, nuScenes data, proprietary code, and unverified performance claims are not included. See each project for live inference and training entry points.

</details>
