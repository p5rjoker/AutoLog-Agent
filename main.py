import os
import time
from dotenv import load_dotenv
from agents.analyzer_agent import LogAnalyzerAgent

# 载入环境变量中的 API KEY
load_dotenv()

def mock_log_stream():
    """模拟从后端 (如 Spring Boot) 捕获的复杂报错日志流"""
    return """
    2026-05-21 13:45:12.123 ERROR [payment-service, traceId=abc123xyz] 
    org.springframework.dao.CannotAcquireLockException: 
    Transaction silently rolled back because it has been marked as rollback-only
    at org.springframework.transaction.interceptor.TransactionAspectSupport.commitTransactionAfterReturning
    ...
    Caused by: java.sql.SQLException: Lock wait timeout exceeded; try restarting transaction
    at com.mysql.cj.jdbc.exceptions.SQLError.createSQLException
    at com.project.service.impl.PaymentServiceImpl.updateUserBalance(PaymentServiceImpl.java:88)
    """


def main():
    print("🚀 [System] AutoLog-Agent 已启动，正在监听微服务日志流...")
    time.sleep(1)

    # 1. Monitor Agent 捕获到日志
    incoming_error_log = mock_log_stream()
    print(f"⚠️ [Monitor Agent] 捕获到异常日志! 追踪ID: abc123xyz")

    # 2. 调度 Analyzer Agent 处理 (调用 DeepSeek 模型)
    print("🧠 [Analyzer Agent] 正在进行长链推理与根因分析...")
    analyzer = LogAnalyzerAgent(api_key=os.getenv("DEEPSEEK_API_KEY"))

    analysis_result = analyzer.analyze_log(incoming_error_log)

    # 3. 输出解决方案
    print("\n" + "=" * 50)
    print("🛠️ [Solution Agent] 诊断报告生成完毕：")
    print("=" * 50)
    print(analysis_result)


if __name__ == "__main__":
    main()