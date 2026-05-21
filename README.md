# AutoLog-Agent: Microservice Log Root-Cause Analysis Agent

基于多智能体协作与 DeepSeek 大模型的微服务日志自动化分析与诊断助手。

## 核心功能 (Core Features)
- **实时监控 (Real-time Monitoring)**: 自动化捕获 Spring Boot/Java 后端异常堆栈。
- **多 Agent 协作 (Multi-Agent Workflow)**: 采用 OpenClaw 框架编排 Monitor, Analyzer, Solution 三类智能体。
- **长链推理挖掘 (Deep Reasoning)**: 调用 DeepSeek 模型深度解析报错上下文，不仅给出报错原因，直接定位到具体代码行并提供修复建议。

## 快速开始 (Quick Start)

1. 克隆项目
```bash
git clone [https://github.com/yourusername/AutoLog-Agent.git](https://github.com/yourusername/AutoLog-Agent.git)
cd AutoLog-Agent