<img src="docs/assets/cover.png" alt="Weixin Zhong — Computer Vision Projects" width="100%">

# 钟伟鑫的计算机视觉与多模态项目

我关注两个问题。给出方向提示后，模型能把车的横向位置预测得更准吗？让同一个视觉语言模型看一张图的不同区域，能不能替标注员减少误框？下面的两个项目分别给出了实现、对照实验和失败案例。第三个项目展示眼动算法与并发工程。

| 项目 | 独立仓库 | 主要内容 |
| --- | --- | --- |
| 文本引导自车轨迹预测 | **[qwen-vl-trajectory](https://github.com/aixiaoxin0410/qwen-vl-trajectory)** | 冻结 Qwen2.5-VL、三帧视觉特征、运动历史、可学习轨迹查询和分轴文本门控 |
| 多视图 YOLO 预标注 | **[qwen-yolo-annotation](https://github.com/aixiaoxin0410/qwen-yolo-annotation)** | 视觉语言联合 LoRA、六视图一致性筛选、候选框校验、YOLO 导出与人工复核 |
| 眼动算法与工程参考 | **[eye-tracking-reference](https://github.com/aixiaoxin0410/eye-tracking-reference)** | 瞳孔/双光斑检测演示、九点标定、C++17 双 worker 与状态隔离 |

## 两组值得复核的结果

**方向提示主要改善横向定位。** 在 nuScenes 自定义子集上，用 300 条轨迹评估并取 3 个训练种子的均值。分轴模型加入方向弱指令后，横向终点平均绝对误差从 0.742 m 降至 0.520 m，ADE 从 1.353 m 降至 1.344 m。指令由未来位姿反推，属于条件预测实验。整体 ADE 的配对区间跨零，尚不能据此推断真实导航收益。

**多视图主要减少误框。** 在 COCO 四类子集用 15,000 张图微调 Qwen2.5-VL-3B。对相同的 1,000 张评估图，固定权重，将一次标准整图推理换成六视图筛选，误框从 973 个降至 587 个，召回率均为 69.61%，微平均 F1 从 71.25% 升至 75.19%（同类 IoU ≥ 0.50）。六视图增加了推理次数，实际人工节时仍需计时验证。

## 从哪里开始

打开对应仓库的 README，先运行 CPU 演示和测试，再看训练目录与汇总表。演示使用示例数据，完整实验需要自行准备获准使用的数据与模型权重。

## 自动检查

- [轨迹项目 CI](https://github.com/aixiaoxin0410/qwen-vl-trajectory/actions)
- [候选标注工具 CI](https://github.com/aixiaoxin0410/qwen-yolo-annotation/actions)
- [眼动参考项目 CI](https://github.com/aixiaoxin0410/eye-tracking-reference/actions)

演示图的数据来源、可运行范围和真实模型实验步骤详见各仓库说明。

本仓库仅作为项目导航。拆分前的版本保留在 Git 历史中，后续代码更新在对应的独立仓库进行。
