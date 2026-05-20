# 企业员工管理系统

基于 FastAPI + Vue 3 + MySQL 的全栈企业员工管理系统，采用前后端分离架构，覆盖人力资源管理的核心业务流程。

## 技术栈

| 层级 | 技术 |
|------|------|
| 前端 | Vue 3 + TypeScript + Vite + Element Plus + Pinia + Vue Router + Axios + ECharts |
| 后端 | FastAPI + SQLAlchemy 2.0 + Alembic + PyMySQL + Pydantic v2 |
| 数据库 | MySQL 8.0+ |
| 包管理 | uv (Python) / npm (Node) |
| 认证 | JWT (Access + Refresh Token) |

## 项目结构

```
├── backend/                      # 后端项目
│   ├── pyproject.toml            # uv 项目配置及依赖
│   ├── alembic.ini               # Alembic 迁移配置
│   ├── seed.py                   # 种子数据脚本 (建表+示例数据)
│   ├── .env.example              # 环境变量示例
│   ├── alembic/
│   │   ├── env.py                # 迁移环境 (已配置模型自动发现)
│   │   └── versions/             # 迁移版本目录
│   └── src/
│       ├── main.py               # FastAPI 应用入口
│       ├── config.py             # 配置管理 (Pydantic BaseSettings)
│       ├── database.py           # 数据库引擎、会话、基类
│       ├── models/               # SQLAlchemy ORM 模型 (8张表)
│       │   ├── user.py           # 系统用户
│       │   ├── department.py     # 部门 (支持树形结构)
│       │   ├── position.py       # 岗位
│       │   ├── employee.py       # 员工 (核心表)
│       │   ├── attendance.py     # 考勤记录
│       │   ├── leave.py          # 请假记录
│       │   ├── salary.py         # 薪资记录
│       │   └── performance.py    # 绩效考核
│       ├── schemas/              # Pydantic 请求/响应模型
│       │   ├── auth.py
│       │   ├── user.py
│       │   ├── department.py
│       │   ├── position.py
│       │   ├── employee.py
│       │   ├── attendance.py
│       │   ├── leave.py
│       │   ├── salary.py
│       │   └── performance.py
│       ├── api/                  # API 路由层
│       │   ├── deps.py           # 公共依赖 (认证、分页、权限)
│       │   └── v1/
│       │       ├── router.py     # 路由汇总
│       │       ├── auth.py       # 登录/注册/刷新Token
│       │       ├── users.py      # 用户管理
│       │       ├── departments.py # 部门管理
│       │       ├── positions.py  # 岗位管理
│       │       ├── employees.py  # 员工管理
│       │       ├── attendance.py # 考勤管理
│       │       ├── leaves.py     # 请假管理
│       │       ├── salaries.py   # 薪资管理
│       │       ├── performance.py # 绩效管理
│       │       └── dashboard.py  # 仪表盘统计
│       ├── services/             # 业务逻辑层
│       │   └── auth.py           # 认证服务
│       └── utils/                # 工具函数
│           ├── security.py       # JWT + 密码哈希
│           ├── pagination.py     # 分页工具
│           └── exceptions.py     # 自定义异常
│
└── frontend/                     # 前端项目
    ├── vite.config.ts            # Vite 配置 (API代理)
    └── src/
        ├── main.ts               # 入口 (Element Plus + Pinia)
        ├── App.vue               # 根组件
        ├── api/                  # API 请求封装 (9个模块)
        │   ├── index.ts          # Axios 实例 + 拦截器
        │   ├── auth.ts
        │   ├── employee.ts
        │   ├── department.ts
        │   ├── position.ts
        │   ├── attendance.ts
        │   ├── leave.ts
        │   ├── salary.ts
        │   ├── performance.ts
        │   └── dashboard.ts
        ├── router/               # 路由配置
        │   └── index.ts          # 路由定义 + 导航守卫
        ├── stores/               # Pinia 状态管理
        │   ├── auth.ts           # 登录状态、用户信息
        │   └── app.ts            # 全局UI状态
        ├── layouts/              # 布局组件
        │   ├── DefaultLayout.vue # 主布局框架
        │   ├── Sidebar.vue       # 侧边栏 (角色动态菜单)
        │   └── Header.vue        # 顶部导航栏
        ├── views/                # 页面组件 (11个)
        │   ├── login/            # 登录页
        │   ├── dashboard/        # 仪表盘
        │   ├── employee/         # 员工管理 (列表/表单/详情)
        │   ├── department/       # 部门管理
        │   ├── position/         # 岗位管理
        │   ├── attendance/       # 考勤管理
        │   ├── leave/            # 请假管理 (列表/申请表单)
        │   ├── salary/           # 薪资管理
        │   ├── performance/      # 绩效管理
        │   └── profile/          # 个人中心
        ├── styles/
        │   └── index.scss        # 全局样式
        └── types/
            └── index.ts          # TypeScript 类型定义
```

## 功能模块

### 认证与权限
- JWT 登录 / Refresh Token 刷新
- 四级角色权限控制：管理员(admin)、人事(hr)、经理(manager)、员工(employee)
- 侧边栏菜单根据角色动态显示
- 按钮级别权限控制

### 仪表盘
- 统计卡片：员工总数、在职人数、本月新入职、待审批请假
- 部门人员分布饼图 (ECharts)
- 考勤统计柱状图
- 最近入职员工列表、待审批请假列表

### 员工管理
- 员工列表（分页、按姓名/工号/部门/状态筛选）
- 添加/编辑员工（分步表单：基本信息/工作信息/其他信息）
- 员工详情页
- 头像上传
- 删除（标记为离职状态）

### 部门管理
- 树形结构展示（支持父子级嵌套）
- 增删改，删除时校验是否有关联员工/子部门

### 岗位管理
- 增删改，关联部门
- 岗位编码、级别管理

### 考勤管理
- 一键签到/签退
- 自动判定状态（正常/迟到/早退/缺勤）
- 工时自动计算
- 考勤记录查询（支持日期范围、状态筛选）
- 考勤统计

### 请假管理
- 申请请假（年假/病假/事假/产假/其他）
- 审批工作流（通过/驳回）
- 多标签页查看（全部/待审批/已通过/已驳回/我的请假）

### 薪资管理
- 按月批量生成薪资
- 多组件薪资结构：基本工资 + 岗位津贴 + 餐补 + 交通补贴 + 加班费 + 奖金 - 缺勤扣款 - 社保 - 个税
- 自动计算应发工资和实发工资
- 编辑薪资项、确认发放

### 绩效管理
- 四维评分：工作业绩 / 工作态度 / 专业能力 / 团队协作
- 自动计算综合得分
- 自动评定等级（S ≥ 90 / A ≥ 80 / B ≥ 70 / C ≥ 60 / D < 60）
- 滑块打分组件

### 个人中心
- 查看基本信息
- 修改密码

## 数据库设计 (8张核心表)

| 表名 | 说明 | 关键字段 |
|------|------|----------|
| users | 系统用户 | username, role(admin/hr/manager/employee), employee_id |
| departments | 部门 | name, parent_id(树形), leader, sort_order |
| positions | 岗位 | name, code, department_id, level |
| employees | 员工 | emp_no, name, department_id, position_id, hire_date, status |
| attendance | 考勤 | employee_id, date, check_in_time, check_out_time, status |
| leaves | 请假 | employee_id, leave_type, days, status, approver_id |
| salaries | 薪资 | employee_id, year_month, base_salary...net_salary |
| performance_reviews | 绩效 | employee_id, reviewer_id, period, *_score, total_score, level |

## 快速开始

### 环境要求

- Python 3.10+
- Node.js 20+
- MySQL 8.0+
- uv (Python 包管理器)

### 1. 创建数据库

```sql
CREATE DATABASE emp_management CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 2. 后端配置与启动

```bash
cd backend

# 配置环境变量 (修改数据库密码等)
cp .env.example .env
# 编辑 .env 文件，修改 DATABASE_URL 为你的 MySQL 连接信息

# 安装依赖
uv sync

# 建表 + 导入种子数据
uv run python seed.py

# 启动后端服务
uv run uvicorn src.main:app --reload --port 8000
```

后端 API 文档：http://localhost:8000/docs

### 3. 前端启动

```bash
cd frontend

# 安装依赖
npm install

# 启动前端开发服务器
npm run dev
```

前端访问地址：http://localhost:5173

### 4. 测试账号

| 角色 | 用户名 | 密码 | 说明 |
|------|--------|------|------|
| 管理员 | admin | admin123 | 拥有所有权限 |
| 人事 | hr | hr123456 | 员工/部门/岗位/薪资管理 |
| 经理 | manager | mgr123456 | 员工查看、审批请假、绩效管理 |
| 员工 | employee | emp123456 | 考勤打卡、请假申请、查看个人信息 |

## API 概览

| 模块 | 路径前缀 | 主要接口 |
|------|----------|----------|
| 认证 | /api/v1/auth | POST login, POST refresh, GET me |
| 用户 | /api/v1/users | GET /, POST /, GET /{id}, PUT /{id}, DELETE /{id} |
| 部门 | /api/v1/departments | GET /tree, GET /flat, POST /, PUT /{id}, DELETE /{id} |
| 岗位 | /api/v1/positions | GET /, POST /, PUT /{id}, DELETE /{id} |
| 员工 | /api/v1/employees | GET /, POST /, GET /{id}, PUT /{id}, DELETE /{id}, POST /{id}/avatar |
| 考勤 | /api/v1/attendance | POST /check-in, POST /check-out, GET /today, GET /records, GET /my-records |
| 请假 | /api/v1/leaves | GET /, POST /, GET /my, PUT /{id}/approve, PUT /{id}/reject |
| 薪资 | /api/v1/salaries | GET /, POST /generate, GET /my, GET /{id}, PUT /{id}, PUT /{id}/confirm |
| 绩效 | /api/v1/performance | GET /, POST /, GET /my, GET /{id}, PUT /{id} |
| 仪表盘 | /api/v1/dashboard | GET /stats, GET /department-distribution, GET /attendance-summary |

完整 API 文档请启动后端后访问 Swagger UI：http://localhost:8000/docs
