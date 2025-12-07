'''仅本地测试mcp运行，未调用大模型'''
'''运行：uv run client_v1.py'''

import asyncio                          # 让代码支持异步操作
from mcp import ClientSession           # MCP 客户端会话管理
from contextlib import AsyncExitStack   # 资源管理（确保客户端关闭时释放资源）
 
class MCPClient:
    def __init__(self):
        """初始化 MCP 客户端"""
        self.session = None                 # 先不连接 MCP 服务器
        self.exit_stack = AsyncExitStack()  # 创建资源管理器
 
    async def connect_to_mock_server(self):
        """模拟 MCP 服务器的连接（暂不连接真实服务器）"""
        print("✅ MCP 客户端已初始化，但未连接到服务器")
 
    async def chat_loop(self):
        """运行交互式聊天循环"""
        print("\nMCP 客户端已启动！输入 'quit' 退出")
 
        while True:
            try:
                query = input("\nQuery: ").strip()
                if query.lower() == 'quit':
                    break
                print(f"\n🤖 [Mock Response] 你说的是：{query}")
            except Exception as e:
                print(f"\n⚠️ 发生错误: {str(e)}")
 
    async def cleanup(self):
        """清理资源"""
        await self.exit_stack.aclose()
 


async def main():
    client = MCPClient()
    try:
        # await 是 Python 中异步编程的核心关键字，专门用于「等待异步操作完成」，同时让程序在等待期间不阻塞、能处理其他任务
        await client.connect_to_mock_server()
        await client.chat_loop()
    finally:
        await client.cleanup()
 
if __name__ == "__main__":
    asyncio.run(main())