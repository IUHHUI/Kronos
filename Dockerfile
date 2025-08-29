# Multi-stage Dockerfile for Kronos

# Stage 1: Base image with dependencies
# Build with: docker build --target base -t kronos-base .
FROM python:3.11-bookworm AS base

# 设置环境变量
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app \
    TZ=Asia/Shanghai

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    curl \
    && rm -rf /var/lib/apt/lists/*

# 复制requirements文件
COPY deploy_requirements.txt .

# 安装Python依赖
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r deploy_requirements.txt -i https://mirrors.aliyun.com/pypi/simple/

# Stage 2: Production image with application code
# Build with: docker build --target production -t kronos-app .
FROM base AS production

# 设置工作目录
WORKDIR /app

# 复制应用代码 (使用通配符确保目录结构正确)
COPY . .

# 暴露端口
EXPOSE 7070

# 健康检查
HEALTHCHECK --interval=30s --timeout=10s --start-period=60s --retries=3 \
    CMD curl -f http://localhost:7070/toolkit/kronos/health || exit 1

# 启动应用
CMD ["python", "webui/run.py"]