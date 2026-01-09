# Weather MCP Server 🌦️

一个基于 Model Context Protocol (MCP) 的天气查询服务器，可以查询全球主要城市的实时天气和未来3天的天气预报。

## 功能特性

- ✅ 查询全球城市的实时天气信息
- ✅ 提供未来3天的天气预报
- ✅ 支持中文和多语言显示
- ✅ 无需API密钥（使用免费的wttr.in服务）
- ✅ 包含详细的天气数据：温度、湿度、风速、降水量、紫外线指数等

## 安装

### 1. 克隆或下载项目

```bash
git clone https://github.com/towermac/weathermcp.git
cd weathermcp
```

### 2. 安装依赖

```bash
pip install mcp httpx
```

或者使用 pip 安装所有依赖：

```bash
pip install -e .
```

## 使用方法

### 运行服务器

```bash
python weather_server.py
```

### 在 Claude Desktop 中配置

编辑 Claude Desktop 配置文件：

**Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

**macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`

添加以下配置：

```json
{
  "mcpServers": {
    "weather": {
      "command": "python",
      "args": ["c:\\Users\\tozho\\vscodelearning\\weather\\weather_server.py"]
    }
  }
}
```

### 在 VS Code 中配置（使用 AI Toolkit）

如果你使用 VS Code 的 AI Toolkit 扩展，可以在设置中添加：

1. 打开 VS Code 设置
2. 搜索 "MCP Servers"
3. 添加新的 MCP 服务器配置

## API 功能

### 1. get_weather

获取指定城市的天气信息。

**参数:**
- `city` (必需): 城市名称（中文或英文）
- `lang` (可选): 语言设置，默认为 "zh-CN"

**示例:**
```
获取北京的天气
获取 shanghai 的天气
查询纽约(new york)的天气，使用英文显示
```

### 2. list_cities

列出支持查询的热门城市。

**参数:** 无

**示例:**
```
列出支持的城市
有哪些城市可以查询天气？
```

## 支持的城市

### 中国主要城市
- 北京 (beijing)
- 上海 (shanghai)
- 广州 (guangzhou)
- 深圳 (shenzhen)
- 杭州 (hangzhou)
- 成都 (chengdu)
- 武汉 (wuhan)
- 西安 (xian)
- 南京 (nanjing)
- 天津 (tianjin)

### 国际城市
- 纽约 (new york)
- 伦敦 (london)
- 东京 (tokyo)
- 巴黎 (paris)
- 新加坡 (singapore)

**注意:** 您也可以查询其他任何城市，只需提供正确的城市名称即可。

## 技术栈

- **Python 3.10+**
- **MCP SDK**: Model Context Protocol 实现
- **httpx**: 异步 HTTP 客户端
- **wttr.in API**: 免费的天气数据服务

## 天气数据说明

服务器返回的数据包括：

### 当前天气
- 温度（摄氏度和华氏度）
- 体感温度
- 天气状况描述
- 湿度百分比
- 风速和风向
- 降水量
- 气压
- 能见度
- 紫外线指数

### 天气预报
- 日期
- 最高/最低/平均温度
- 天气状况
- 日出日落时间

## 示例对话

```
用户: 北京现在的天气怎么样？

助手: [调用 get_weather 工具]
🌍 **北京, China**

📍 当前天气:
- 🌡️ 温度: 5°C / 41°F
- 🤚 体感温度: 2°C / 36°F
- ☁️ 天气状况: 晴
- 💧 湿度: 45%
- 🌬️ 风速: 15 km/h (N)
...
```

## 故障排查

### 无法获取天气信息

1. 检查网络连接
2. 确认城市名称拼写正确
3. 检查 wttr.in 服务是否可访问

### 安装依赖失败

确保 Python 版本 >= 3.10：
```bash
python --version
```

## 开发

### 运行测试

```bash
pip install -e ".[dev]"
pytest
```

### 扩展功能

可以在 `weather_server.py` 中添加更多工具，例如：
- 天气预警
- 历史天气数据
- 空气质量查询

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！

## 相关链接

- [Model Context Protocol 文档](https://modelcontextprotocol.io/)
- [wttr.in API](https://wttr.in/)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
