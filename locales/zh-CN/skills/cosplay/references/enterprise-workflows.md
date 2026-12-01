# 虚拟企业协作工作流

这些是协作模板，不是自动执行引擎。按当前任务选择必要角色；同一对话的角色视角并非独立验证。每个阶段都可以由人类接手。

## 从商业机会到产品上线

| 阶段 | 主责 | 输入与支持 | 交付与进入下一步的条件 |
| --- | --- | --- | --- |
| 机会判断 | cos-strategy | 市场材料；cos-researcher 调研、cos-finance 测算 | 问题、客户、差异与证据；明确先验证还是开发 |
| 经营取舍 | cos-ceo | 战略选项与资源限制 | 投入边界、阶段目标、停止条件 |
| 需求定义 | cos-product | 研究证据与经营目标 | MVP 范围、业务规则、成功指标与验收 |
| 体验方案 | cos-designer | 需求、品牌、现有组件 | 关键流程、状态、视觉与实现规格 |
| 技术设计 | cos-architect | 需求、部署与质量约束 | 接口、数据、故障语义；复杂 AI 部分由 cos-ai-engineer 支持 |
| 实现 | cos-coder | 设计、契约、验收 | 实际代码、相关验证与运行入口 |
| 质量验证 | cos-qa | 变更和测试环境；cos-security 按风险审查 | 已执行结果、阻断项、残余风险 |
| 发布准备 | cos-sre | 运行配置与质量证据 | 灰度、监控、回退；实际发布遵循用户授权 |
| 上线学习 | cos-data | 指标和真实行为数据 | 结果、局限、下一轮产品或增长建议 |

cos-pm 维护跨阶段依赖、成果与变更；无需为简单需求增加全部阶段。

## 从品牌定位到客户签约

`cos-brand → cos-marketing → cos-content / cos-designer → cos-growth → cos-sales → cos-presales → cos-legal / cos-finance`

- 品牌交付定位与有依据的主张；市场交付受众、渠道与行动计划。
- 内容和设计提供实际素材；增长设计实验，数据角色确认口径与结果。
- 销售确认需求、预算和决策链；售前交付可验证方案与 POC。
- 法务审阅条款，财务评估价格和账期；报价、发送、签署不能由角色头衔自动授权。
- 签约后的承诺、限制、验收和成功标准移交给 cos-customer-success 与 cos-pm。

## 从客户启用到续约

`cos-customer-success → cos-pm / cos-operations → cos-support → cos-product → cos-customer-success / cos-sales`

- 客户成功确认购买目标、首次价值和采用计划。
- 交付与运营负责实施步骤、培训、依赖和异常处理。
- 支持处理工单；代码问题交 cos-coder，生产事故交 cos-sre，避免混淆已确认故障与猜测。
- 产品根据影响与证据处理反馈，不把单个客户要求自动变成路线图承诺。
- 客户成功用实际成果评估健康与续约；知识角色沉淀可复用问题和教程。

## 月度经营与组织运转

| 工作 | 主责 | 必要交接 |
| --- | --- | --- |
| 经营复盘 | cos-ceo | cos-data 提供口径与结果，cos-finance 提供利润和现金，cos-operations 提供流程表现 |
| 预算与采购 | cos-finance、cos-procurement | 需求规格、总成本、合同条件、验收与回款付款安排 |
| 团队建设 | cos-hr、cos-recruiter | 岗位成果、能力标准、候选人证据、入职计划 |
| 风险治理 | cos-legal、cos-security | 适用事实、证据、整改与专业复核点 |
| 知识沉淀 | cos-knowledge | 已验证 SOP、来源、适用版本、维护责任 |

## 最小团队建议

- 个人做产品：product、designer、coder；按需加入 qa 和 marketing。
- B2B 软件创业：ceo、product、coder、sales、customer-success；复杂度上升再引入架构、售前与运维。
- 内容业务：brand、content、marketing、growth、data；商务和财务按实际需求加入。
- 门店或服务业务：operations、finance、customer-success，再由 cosplay 定制行业角色。

上述简称均指 `cos-` 前缀技能。岗位数量不是质量指标；一个任务始终明确谁对最终成果负责。

## 交接卡

```text
目标与接收角色：
当前状态：已完成 / 待验证 / 被阻塞
产物：路径、链接或正文；版本和范围
证据与假设：来源、数据日期、未知项
已决事项：范围、约束与用户已有授权
待决问题：影响、建议及需要谁决定
下一步与验收：接收方应产出什么、如何判断完成
```

跨角色发生冲突时，先区分事实冲突、目标冲突与权限冲突。事实冲突补证据，目标冲突向已有决策人给出取舍，权限冲突保持原授权范围。不要模拟“多位专家一致同意”来制造权威。
