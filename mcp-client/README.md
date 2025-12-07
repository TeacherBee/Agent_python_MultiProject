### 项目介绍
本项目为 csdn 中学习的 agent 入门项目
文章链接：https://blog.csdn.net/fufan_LLM/article/details/146377471?ops_request_misc=%257B%2522request%255Fid%2522%253A%2522f3c4da4f0249ca2e215ad01fcb3d5c3b%2522%252C%2522scm%2522%253A%252220140713.130102334..%2522%257D&request_id=f3c4da4f0249ca2e215ad01fcb3d5c3b&biz_id=0&utm_medium=distribute.pc_search_result.none-task-blog-2~all~top_positive~default-1-146377471-null-null.142^v102^pc_search_result_base8&utm_term=mcp&spm=1018.2226.3001.4187


### 项目结构
client_v1：仅本地测试mcp运行，未调用大模型
client_v2：接入deepseek，可以与其进行对话，但无法调用mcp tools
v3：


### 相关指令（采用uv替代pip）
##     run
    uv run weather_client.py weather_server.py

##     虚拟环境
#       ===== Windows系统 =====
#           创建虚拟环境
            uv venv

#           激活虚拟环境
            .venv\Scripts\activate

#           退出虚拟环境
            deactivate

#       ===== macOS/Linux系统 =====
#           激活虚拟环境
            source venv/bin/activate

##     下载依赖
uv pip install -r requirements.txt