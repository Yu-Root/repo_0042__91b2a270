# 售前方案与投标资料管理系统

一个功能完整的售前方案与投标资料管理系统，支持客户管理、项目管理、需求管理、方案文档、报价管理、投标管理、交付管理和赢输单统计。

## 技术栈

- **后端**: Django 4.2 + Django REST Framework + SQLite
- **前端**: Vue 3 + TypeScript + Element Plus + Vite
- **部署**: Docker + Docker Compose

## 功能模块

### 1. 客户管理
- 客户信息录入（名称、行业、规模、联系人等）
- 客户列表筛选（按行业、规模）
- 客户详情及关联项目查看

### 2. 项目管理
- 项目全生命周期管理（潜在→资格确认→方案→报价→投标→谈判→赢单/输单）
- 项目优先级设置（低/中/高/紧急）
- 预计金额与成交日期跟踪
- 销售负责人与售前工程师分配

### 3. 需求管理
- 售前需求记录（功能/技术/业务/集成/安全）
- 需求优先级（1-5级）
- 需求状态流转（草稿→待分析→分析中→已评审→已确认）
- 需求负责人分配

### 4. 方案文档
- 方案文档管理（解决方案/架构设计/技术方案/实施方案/培训方案）
- 版本控制
- 文档状态管理（草稿→评审中→已通过→终版）

### 5. 报价管理
- 多版本报价管理
- 报价明细项管理
- 折扣与最终金额计算
- 报价审批流程

### 6. 投标管理
- 投标任务管理
- 招标类型（公开招标/邀请招标/竞争性谈判/询价采购/单一来源）
- 保证金管理
- 投标截止提醒

### 7. 交付管理
- 里程碑节点管理
- 交付截止日期跟踪
- 提前提醒功能
- 完成状态标记

### 8. 赢输单统计
- 赢单/输单记录
- 竞争对手分析
- 输单原因分析
- 经验教训总结
- 数据统计与可视化

### 9. 数据概览
- 仪表盘统计
- 项目状态分布图表
- 月度趋势分析
- 近期活动日志
- 即将到期任务提醒

## 快速开始

### 方式一：Docker 部署（推荐）

```bash
# 克隆项目后，在项目根目录执行
docker-compose up -d

# 等待服务启动后访问
# 前端: http://localhost:3000
# 后端 API: http://localhost:8000/api/
# Django Admin: http://localhost:8000/admin/
```

### 方式二：本地开发环境

#### 后端启动

```bash
# 进入后端目录
cd backend

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或 venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt

# 执行迁移
python manage.py migrate

# 初始化测试数据
python manage.py init_data

# 启动开发服务器
python manage.py runserver 0.0.0.0:8000
```

#### 前端启动

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

## 测试账号

| 用户名 | 密码 | 角色 |
|--------|------|------|
| admin | admin123 | 超级管理员 |
| sales | sales123 | 销售人员 |

## 访问地址

- **前端页面**: http://localhost:3000
- **后端 API**: http://localhost:8000/api/
- **Django Admin**: http://localhost:8000/admin/

## 核心数据模型

### Customer（客户）
- `name`: 客户名称
- `industry`: 所属行业（金融/制造业/零售/医疗/教育/政府/科技/其他）
- `scale`: 企业规模（小型/中型/大型/企业级）
- `contact_name`: 联系人
- `contact_phone`: 联系电话
- `contact_email`: 联系邮箱
- `address`: 地址
- `description`: 客户描述

### Project（项目）
- `name`: 项目名称
- `customer`: 关联客户
- `status`: 项目状态（9种状态）
- `priority`: 优先级（低/中/高/紧急）
- `expected_amount`: 预计金额
- `expected_close_date`: 预计成交日期
- `actual_close_date`: 实际成交日期
- `sales_manager`: 销售负责人
- `presales_engineer`: 售前工程师

### Requirement（需求）
- `project`: 关联项目
- `title`: 需求标题
- `requirement_type`: 需求类型
- `description`: 需求描述
- `priority`: 优先级（1-5）
- `status`: 状态
- `assigned_to`: 负责人

### SolutionDocument（方案文档）
- `project`: 关联项目
- `title`: 文档标题
- `doc_type`: 文档类型
- `version`: 版本号
- `content`: 文档内容
- `status`: 状态

### QuoteVersion（报价版本）
- `project`: 关联项目
- `version_name`: 版本名称
- `version_number`: 版本号
- `total_amount`: 总金额
- `discount_amount`: 折扣金额
- `final_amount`: 最终金额（自动计算）
- `valid_until`: 有效期
- `status`: 状态

### BiddingTask（投标任务）
- `project`: 关联项目
- `task_name`: 任务名称
- `bidding_type`: 招标类型
- `bidding_number`: 招标编号
- `deadline`: 投标截止时间
- `bond_amount`: 保证金金额
- `bond_paid`: 保证金已缴纳
- `status`: 状态

### DeliveryDeadline（交付截止）
- `project`: 关联项目
- `milestone_type`: 里程碑类型
- `title`: 任务标题
- `planned_date`: 计划日期
- `actual_date`: 实际日期
- `reminder_days`: 提前提醒天数
- `status`: 状态

### WinLossRecord（赢输单记录）
- `project`: 关联项目（一对一）
- `result`: 结果（赢单/输单/取消）
- `final_amount`: 最终金额
- `competitor`: 竞争对手
- `lost_reason`: 输单原因
- `lessons_learned`: 经验教训

## API 接口

系统提供完整的 RESTful API，主要接口包括：

- `POST /api/auth/login/` - 用户登录
- `GET /api/customers/` - 客户列表
- `GET /api/projects/` - 项目列表
- `GET /api/requirements/` - 需求列表
- `GET /api/documents/` - 方案文档列表
- `GET /api/quotes/` - 报价列表
- `GET /api/biddings/` - 投标任务列表
- `GET /api/deadlines/` - 交付节点列表
- `GET /api/win-loss/` - 赢输单记录
- `GET /api/dashboard/stats/` - 仪表盘统计数据

## 项目结构

```
.
├── backend/                    # Django 后端
│   ├── presales/              # 主应用
│   │   ├── models.py          # 数据模型
│   │   ├── serializers.py     # 序列化器
│   │   ├── views.py           # 视图
│   │   ├── urls.py            # 路由
│   │   └── management/        # 管理命令
│   ├── presales_system/       # 项目配置
│   ├── manage.py
│   └── requirements.txt
├── frontend/                   # Vue3 前端
│   ├── src/
│   │   ├── api/               # API 接口
│   │   ├── components/        # 组件
│   │   ├── views/             # 页面
│   │   ├── stores/            # 状态管理
│   │   ├── types/             # TypeScript 类型
│   │   └── utils/             # 工具函数
│   ├── package.json
│   └── vite.config.ts
├── Dockerfile
├── docker-compose.yml
└── README.md
```

## 快速验证

### 1. 验证后端API

```bash
# 登录获取Token
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'

# 使用Token访问客户列表
curl http://localhost:8000/api/customers/ \
  -H "Authorization: Token YOUR_TOKEN_HERE"

# 查看仪表盘统计
curl http://localhost:8000/api/dashboard/stats/ \
  -H "Authorization: Token YOUR_TOKEN_HERE"
```

### 2. 验证前端页面

1. 访问 http://localhost:3000
2. 使用测试账号登录（admin/admin123）
3. 查看仪表盘统计数据
4. 测试客户、项目等模块的CRUD操作

### 3. 测试数据说明

系统初始化后会创建以下测试数据：
- 2个用户账号（admin, sales）
- 8个客户（覆盖多个行业）
- 8个项目（不同状态和优先级）
- 多个需求、文档、报价、投标任务、交付节点
- 赢单和输单记录

## 开发说明

### 添加新的模型字段

1. 修改 `backend/presales/models.py`
2. 执行 `python manage.py makemigrations`
3. 执行 `python manage.py migrate`

### 添加新的 API 接口

1. 在 `backend/presales/views.py` 中添加视图
2. 在 `backend/presales/urls.py` 中注册路由
3. 在 `frontend/src/api/index.ts` 中添加前端接口

## 许可证

MIT License
