# UFO 通用桌面自动化工具

基于 Microsoft UFO 的通用 Windows 桌面自动化工具，用于操控任意没有 API 接口的软件。

## 快速开始

### 环境要求

- Windows 10/11
- Python 3.10+（已配置 Conda 环境 `ufo`）
- Qwen-VL API Key（已配置）

### 运行方式

```bash
# 激活环境
conda activate ufo

# 运行任务
python E:\ClaudeCode\UFO\ufo_auto.py "你的任务描述"

# 或者直接使用 Python 路径
D:\Anaconda2020\envs\ufo\python.exe -X utf8 E:\ClaudeCode\UFO\ufo_auto.py "你的任务描述"
```

### 任务示例

#### 微信相关
```bash
python ufo_auto.py "打开微信，给张三发送你好"
python ufo_auto.py "在微信里搜索李四，发送明天见"
```

#### 浏览器相关
```bash
python ufo_auto.py "打开 Edge 浏览器"
python ufo_auto.py "在浏览器搜索 Python 教程"
python ufo_auto.py "打开百度，搜索今天的新闻"
```

#### 记事本相关
```bash
python ufo_auto.py "打开记事本"
python ufo_auto.py "打开记事本，输入 Hello World"
python ufo_auto.py "在记事本里写一首诗"
```

#### 文件管理器
```bash
python ufo_auto.py "打开文件管理器"
python ufo_auto.py "打开 C 盘"
python ufo_auto.py "在桌面新建一个文件夹"
```

#### Office 相关
```bash
python ufo_auto.py "打开 Excel"
python ufo_auto.py "打开 Word，写一篇日记"
```

#### 系统工具
```bash
python ufo_auto.py "打开计算器"
python ufo_auto.py "打开画图工具"
python ufo_auto.py "打开任务管理器"
```

## 配置说明

### API 配置

**文件**: `config/ufo/agents.yaml`

使用 Qwen-VL 视觉模型：
- API Type: `qwen`
- API Model: `qwen-vl-max`
- API Key: 已配置

### 系统配置

**文件**: `config/ufo/system.yaml`

主要参数：
- `MAX_STEP: 80` - 最大执行步数
- `MAX_ROUND: 3` - 最大轮数
- `SLEEP_TIME: 0.5` - 步骤间隔时间
- `PRINT_LOG: True` - 显示日志
- `LOG_LEVEL: INFO` - 日志级别

## 文件结构

```
E:\ClaudeCode\UFO\
├── ufo_auto.py              # 通用运行脚本
├── config/ufo/
│   ├── agents.yaml          # API 配置
│   └── system.yaml          # 系统配置
├── tasks/
│   └── examples.yaml        # 任务示例
├── logs/                    # 执行日志
└── README_CN.md             # 本文档
```

## 日志查看

每次执行会在 `logs/` 目录下生成日志文件夹，包含：
- `request.log` - 请求日志
- `response.log` - 响应日志
- `action_step*.png` - 每步截图
- `action_step*_annotated.png` - 标注截图

## 已知问题

1. **MCP 工具加载警告** - 不影响功能，可忽略
2. **确认流程崩溃** - 某些敏感操作（如发送消息）可能触发确认流程导致崩溃，但操作已执行成功

## 后续扩展

- 添加更多应用的专用提示词模板
- 创建批量任务执行模式
- 集成 OmniParser 增强视觉识别
- 添加任务录制和回放功能

## 相关链接

- **UFO 仓库**: https://github.com/microsoft/UFO
- **UFO 文档**: https://microsoft.github.io/UFO/
- **Qwen API**: https://dashscope.aliyun.com/
