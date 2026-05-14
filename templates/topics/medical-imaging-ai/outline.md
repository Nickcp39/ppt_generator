# Medical Imaging AI 主题骨架

> 把这份当起点，按场合（求职面试 / 海外优青 / 答辩 / 技术分享）调侧重。

---

## 必讲点（任何场合至少各覆盖 1 页）

| 维度 | 要回答的问题 |
|---|---|
| 模态 | CT / MRI / US / PA / PET / 病理 / 多模态 |
| 数据 | 数据集规模 / 公开 vs 院内 / IRB / 多中心 / 标注成本 |
| 方法 | CNN / UNet / Transformer / Diffusion / Radiomics / 传统重建 |
| 评估 | Dice / AUC / DSC / 临床指标 / 与放射科医生对比 |
| 应用 | 重建 / 降噪 / 分割 / 配准 / 检测 / 预测 / 报告生成 |
| 落地壁垒 | 监管（NMPA / FDA SaMD）、隐私（HIPAA）、可解释性、临床工作流融合 |

## 关键词（中英对照）

| 中文 | 英文 |
|---|---|
| 光声成像 | photoacoustic imaging, PA |
| 影像组学 | radiomics |
| 图像重建 | image reconstruction |
| 无监督降噪 | unsupervised denoising, Noise2Noise |
| 分割 | segmentation, UNet |
| 配准 | registration |
| 多中心研究 | multi-center study |
| 纵向研究 | longitudinal study |
| 生存分析 | Kaplan-Meier, survival analysis |
| 风险分层 | risk stratification |
| IRB 审批 | IRB approval, ethics review |
| 多模态融合 | multimodal fusion |

## 听众可能问的方向（提前预演）

- 数据：从哪来 / 多大规模 / 多中心？/ 如何过 IRB / 标注质量
- 对比：跟商用 / 开源方法（SAM、nnUNet、TotalSegmentator…）的差异
- 泛化：换医院 / 换设备 / 换人群表现如何
- 真实世界：临床医生反馈 / 是否真实部署 / 部署后效果衰减
- 落地：审批路径（NMPA / FDA）、商业模式、医院 IT 集成成本
- 可解释性 / 错误分析 / 失败案例
- 跟 Foundation Model 的关系（SAM / DINO / MedCLIP）

## 推荐章节顺序（10 分钟求职 / 面试版）

1. 一句话定位 + 学历 + 论文/引用速览
2. 研究主线总览（一张框图：模态 → 方法 → 临床应用）
3-5. 代表论文 1-3（每篇一页：背景 / 方法 / 关键结果 / 贡献）
6. 共著代表作 / 多篇成果串讲
7. 工业实习 / 应用工程经验
8. 成果汇总（论文 / 引用 / 专利 / 合作 / 项目）
9. 技术能力 + 软实力（IRB、多中心、临床合作）
10. 总结 + 与岗位的契合点

## 必备图素材（在 sources.md 写路径）

- 研究主线总览框图（一张）
- 各代表论文的主图 / 关键结果图
- 系统 / 模型架构图
- 临床应用场景照片（设备 / 医生使用截图）
- 论文产出统计（条形图：年份 vs 论文数 / 引用数）
