#!/bin/bash

echo "启动后端服务..."

cd "$(dirname "$0")/backend"

if [ ! -d "venv" ]; then
    echo "创建虚拟环境..."
    python3 -m venv venv
fi

source venv/bin/activate

echo "安装依赖..."
pip install -r requirements.txt -q

echo "执行数据库迁移..."
python manage.py migrate

echo "初始化测试数据..."
python manage.py init_data

echo "启动后端服务..."
python manage.py runserver 0.0.0.0:8000
