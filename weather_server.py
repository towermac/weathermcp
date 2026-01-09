#!/usr/bin/env python3
"""
Weather MCP Server
一个提供天气查询功能的MCP服务器
使用 wttr.in API 获取天气信息（无需API密钥）
"""

import asyncio
import json
from typing import Any
import httpx
from mcp.server import Server
from mcp.types import Tool, TextContent, ImageContent, EmbeddedResource
import mcp.server.stdio

# 创建服务器实例
app = Server("weather-server")

# 支持的城市列表（可扩展）
SUPPORTED_CITIES = [
    "beijing", "shanghai", "guangzhou", "shenzhen", "hangzhou",
    "chengdu", "wuhan", "xian", "nanjing", "tianjin",
    "new york", "london", "tokyo", "paris", "singapore"
]


async def get_weather(city: str, lang: str = "zh-CN") -> dict[str, Any]:
    """
    获取指定城市的天气信息
    
    Args:
        city: 城市名称（支持中文或英文）
        lang: 语言设置，默认中文
    
    Returns:
        包含天气信息的字典
    """
    try:
        # 使用 wttr.in API（免费，无需密钥）
        url = f"https://wttr.in/{city}"
        params = {
            "format": "j1",  # JSON格式
            "lang": lang
        }
        
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            
            # 解析天气数据
            current = data["current_condition"][0]
            location = data["nearest_area"][0]
            
            weather_info = {
                "city": city,
                "location": {
                    "name": location.get("areaName", [{}])[0].get("value", city),
                    "country": location.get("country", [{}])[0].get("value", ""),
                    "region": location.get("region", [{}])[0].get("value", ""),
                },
                "current": {
                    "temperature_c": current["temp_C"],
                    "temperature_f": current["temp_F"],
                    "feels_like_c": current["FeelsLikeC"],
                    "feels_like_f": current["FeelsLikeF"],
                    "condition": current["weatherDesc"][0]["value"],
                    "humidity": current["humidity"],
                    "wind_speed_kmph": current["windspeedKmph"],
                    "wind_direction": current["winddir16Point"],
                    "precipitation_mm": current["precipMM"],
                    "pressure_mb": current["pressure"],
                    "visibility_km": current["visibility"],
                    "uv_index": current["uvIndex"],
                },
                "forecast": []
            }
            
            # 添加未来3天的天气预报
            for day in data["weather"][:3]:
                forecast = {
                    "date": day["date"],
                    "max_temp_c": day["maxtempC"],
                    "min_temp_c": day["mintempC"],
                    "avg_temp_c": day["avgtempC"],
                    "condition": day["hourly"][0]["weatherDesc"][0]["value"],
                    "sunrise": day["astronomy"][0]["sunrise"],
                    "sunset": day["astronomy"][0]["sunset"],
                }
                weather_info["forecast"].append(forecast)
            
            return weather_info
            
    except httpx.HTTPError as e:
        return {
            "error": f"无法获取天气信息: {str(e)}",
            "city": city
        }
    except Exception as e:
        return {
            "error": f"发生错误: {str(e)}",
            "city": city
        }


@app.list_tools()
async def list_tools() -> list[Tool]:
    """列出可用的工具"""
    return [
        Tool(
            name="get_weather",
            description="获取指定城市的当前天气和未来3天的天气预报。支持全球主要城市，包括中国城市（北京、上海、广州等）和国际城市。",
            inputSchema={
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "城市名称（中文或英文），例如：beijing, 北京, shanghai, new york",
                    },
                    "lang": {
                        "type": "string",
                        "description": "语言设置（可选），默认为中文(zh-CN)，可选: en, zh-CN, ja等",
                        "default": "zh-CN"
                    }
                },
                "required": ["city"]
            }
        ),
        Tool(
            name="list_cities",
            description="列出支持查询天气的热门城市列表",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        )
    ]


@app.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    """处理工具调用"""
    
    if name == "get_weather":
        city = arguments.get("city")
        lang = arguments.get("lang", "zh-CN")
        
        if not city:
            return [TextContent(
                type="text",
                text="错误：请提供城市名称"
            )]
        
        weather_data = await get_weather(city, lang)
        
        if "error" in weather_data:
            return [TextContent(
                type="text",
                text=f"❌ {weather_data['error']}"
            )]
        
        # 格式化输出
        current = weather_data["current"]
        location = weather_data["location"]
        
        result = f"""
🌍 **{location['name']}, {location['country']}**

📍 当前天气:
- 🌡️ 温度: {current['temperature_c']}°C / {current['temperature_f']}°F
- 🤚 体感温度: {current['feels_like_c']}°C / {current['feels_like_f']}°F
- ☁️ 天气状况: {current['condition']}
- 💧 湿度: {current['humidity']}%
- 🌬️ 风速: {current['wind_speed_kmph']} km/h ({current['wind_direction']})
- 🌧️ 降水量: {current['precipitation_mm']} mm
- 🔆 紫外线指数: {current['uv_index']}
- 👁️ 能见度: {current['visibility_km']} km
- 🎚️ 气压: {current['pressure_mb']} mb

📅 未来3天预报:
"""
        
        for forecast in weather_data["forecast"]:
            result += f"""
**{forecast['date']}**
- 温度: {forecast['min_temp_c']}°C ~ {forecast['max_temp_c']}°C (平均: {forecast['avg_temp_c']}°C)
- 天气: {forecast['condition']}
- 🌅 日出: {forecast['sunrise']} | 🌇 日落: {forecast['sunset']}
"""
        
        return [TextContent(
            type="text",
            text=result.strip()
        )]
    
    elif name == "list_cities":
        cities_text = "🌆 支持查询的热门城市:\n\n"
        cities_text += "**中国城市:**\n"
        cities_text += "北京(beijing), 上海(shanghai), 广州(guangzhou), 深圳(shenzhen), 杭州(hangzhou)\n"
        cities_text += "成都(chengdu), 武汉(wuhan), 西安(xian), 南京(nanjing), 天津(tianjin)\n\n"
        cities_text += "**国际城市:**\n"
        cities_text += "纽约(new york), 伦敦(london), 东京(tokyo), 巴黎(paris), 新加坡(singapore)\n\n"
        cities_text += "💡 提示: 您也可以查询其他城市，只需提供城市名称即可。"
        
        return [TextContent(
            type="text",
            text=cities_text
        )]
    
    else:
        return [TextContent(
            type="text",
            text=f"未知工具: {name}"
        )]


async def main():
    """主函数 - 启动MCP服务器"""
    # 使用标准输入输出运行服务器
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())
