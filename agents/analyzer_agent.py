from openai import OpenAI

class LogAnalyzerAgent:
    def __init__(self, api_key: str):
        # 兼容 DeepSeek 的 OpenAI SDK 调用方式
        self.client = OpenAI(
            api_key=api_key,
            base_url="https://api.deepseek.com/v1"
        )
        self.system_prompt = """
        你是一个资深的后端架构师和日志分析 Agent。
        请根据用户提供的异常堆栈日志，执行以下长链推理：
        1. 识别核心的 Exception 类型。
        2. 推理导致该 Exception 的底层业务或环境根因。
        3. 定位到具体的业务代码层面（如果日志中包含）。
        4. 给出修复该问题的具体代码级或配置级建议。
        """

    def analyze_log(self, log_content: str) -> str:
        try:
            response = self.client.chat.completions.create(
                model="deepseek-chat",
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": f"请分析以下微服务报错日志并给出诊断报告：\n{log_content}"}
                ],
                temperature=0.3,
                max_tokens=1024
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Agent 调用大模型失败，请检查 API Key 或网络状态。错误信息: {str(e)}"