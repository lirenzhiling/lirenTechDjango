# 使用一个带有 Python 3.8.10 的官方轻量级镜像
FROM python:3.8.10-slim

# 设置工作目录
WORKDIR /app

# 复制 requirements.txt 文件到容器中
COPY requirements.txt /app/

# 安装依赖，并安装构建所需的工具
# 这条命令是关键，它安装了必要的编译工具
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/* \
    && pip install --upgrade pip \
    && pip install -r requirements.txt

# 复制项目代码到容器中
COPY . /app/

# 设置环境变量，确保 Python 能够找到所有文件
ENV PYTHONUNBUFFERED 1

# 暴露你的应用运行端口（通常是8000）
EXPOSE 8000

# 启动 Gunicorn 服务器 (假设你使用 Gunicorn，并且你的 WSGI 文件在 lirenTech/wsgi.py)
# 注意：你需要将 lirenTech.wsgi:application 替换为你的实际 WSGI 路径
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "lirenTech.wsgi:application"]