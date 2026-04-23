# 每日城市文旅画生成器

根据不同城市和风格的提示词，由AI每天生成一张文旅海报。

## 项目结构

```
backend/
├── .env                    # 环境配置（API密钥等）
├── config.py               # 配置读取模块
├── main.py                 # FastMCP服务入口
├── requirements.txt        # 依赖清单
├── test_generate.py        # 快速测试脚本
└── utils/
    ├── seedream.py         # 火山引擎API调用
    ├── prompt_generator.py # 提示词生成器（城市+风格+氛围）
    └── file_storage.py     # 文件存储工具
```

## 快速开始

### 1. 安装依赖

```bash
cd E:\city painting\backend
pip install -r requirements.txt
```

## 使用方法

### 方式一：快速生成单张海报

直接运行测试脚本，自动生成一张海报并保存：

```bash
python test_generate.py
```

输出示例：
```
=== 测试生成单张城市文旅海报 ===
城市: 苏州
风格: 新海诚动漫风, 明亮光影, 治愈色彩
提示词: 新海诚动漫风, 明亮光影, 治愈色彩, 苏州全景, 平江路, 拙政园, 周庄...
图片URL: https://ark-content-generation-...
海报已保存到: data/posters/2026-04-23_215211.jpg
```

### 方式二：启动FastMCP服务（推荐）

启动服务后，可在Trae IDE中调用工具：

```bash
python main.py
```

启动后会显示：
```
FastMCP 3.2.4
Server: 每日城市文旅画, 3.2.4
```

#### 可用工具

| 工具名称 | 说明 |
|---------|------|
| `生成今日城市文旅画（批量）` | 一次生成多张海报（默认10张，最多20张） |
| `生成指定城市多风格画` | 指定城市生成多风格海报 |
| `获取今日已保存海报` | 查看今日已保存的所有海报 |
| `生成单张海报测试` | 测试生成单张海报 |

## 生成的文件

所有生成的海报和信息保存在 `data/posters/` 目录下：

- `YYYY-MM-DD_HHMMSS.jpg` - 海报图片
- `YYYY-MM-DD_HHMMSS_info.json` - 海报信息（城市、风格、提示词、图片URL等）

## 支持的城市

洛阳、西安、苏州、重庆、杭州、南京、成都、青岛、大理、厦门、武汉、长沙、广州、沈阳、乌鲁木齐

## 支持的风格

电影级摄影、国风插画、新海诚动漫风、赛博朋克、古典油画、极简治愈、宫崎骏童话风、复古港风、未来科幻、水墨山水

## 配置说明

在 `.env` 文件中可修改配置：

```env
# Seedream API配置（火山引擎）
SEEDREAM_API_KEY=your_api_key
SEEDREAM_MODEL=your_model_id
SEEDREAM_SIZE=1440x2560

# 定时任务配置（每天自动生成时间）
CRON_HOUR=8
CRON_MINUTE=0
```

## 注意事项

1. 确保网络连接正常
2. API密钥需要有效的权限
3. 生成的图片会自动下载到本地
4. 每日生成的城市和风格组合不会重复

## 常见问题

### Python 找不到错误

**问题**：运行 `python test_generate.py` 时提示 "Python was not found"

**原因**：系统 PATH 环境变量中没有 Python 路径

**解决方案**：

1. **使用完整路径运行**（推荐临时使用）：
```bash
cd E:\city painting\backend
& "C:\Users\hnlyx\AppData\Local\Python\bin\python.exe" test_generate.py
```

或者：
```bash
& "C:\Users\hnlyx\AppData\Local\Python\bin\python.exe" "E:\city painting\backend\test_generate.py"
```

2. **添加到系统 PATH**（推荐永久解决）：
   - 打开 **控制面板** → **系统** → **高级系统设置** → **环境变量**
   - 在 **系统变量** 中找到 `Path`，点击 **编辑**
   - 添加路径：`C:\Users\hnlyx\AppData\Local\Python\bin`
   - 重启终端后即可直接使用 `python` 命令