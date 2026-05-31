#!/bin/bash

echo "======================================"
echo "售前方案与投标资料管理系统 - 启动脚本"
echo "======================================"

cd "$(dirname "$0")"

cd backend

if [ ! -d "venv" ]; then
    echo "创建虚拟环境..."
    python3 -m venv venv
fi

echo "激活虚拟环境..."
source venv/bin/activate

echo "安装后端依赖..."
pip install -r requirements.txt -q

echo "执行数据库迁移..."
python manage.py migrate

echo "检查并初始化测试数据..."
python manage.py init_data

echo "启动后端服务..."
python manage.py runserver 0.0.0.0:8000 &
BACKEND_PID=$!

cd ..

cd frontend

if [ ! -d "node_modules" ]; then
    echo "安装前端依赖..."
    npm install
fi

echo "启动前端服务..."
npm run dev &
FRONTEND_PID=$!

cd ..

echo ""
echo "======================================"
echo "启动完成！"
echo "======================================"
echo "前端地址: http://localhost:3000"
echo "后端API: http://localhost:8000/api/"
echo "管理后台: http://localhost:8000/admin/"
echo ""
echo "测试账号: admin / admin123"
echo "测试账号: sales / sales123"
echo "======================================"
echo ""
echo "按 Ctrl+C 停止服务..."

trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit" INT TERM

wait
