#!/bin/bash

echo "启动前端服务..."

cd "$(dirname "$0")/frontend"

if [ ! -d "node_modules" ]; then
    echo "安装依赖..."
    npm install
fi

npm run dev
