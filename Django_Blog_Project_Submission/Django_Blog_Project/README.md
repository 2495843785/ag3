# Django Blog — Python 程序设计实验项目

> 对应课程作业：19-1 Blog 与 19-5 Protected Blog。本文档同时作为 GitHub 仓库首页说明和项目包内说明；`docs/README.md` 与根目录 `README.md` 保持逐字一致。

## 1. 项目简介

本项目使用 Django 构建一个公开可浏览、登录后可发布、且文章编辑权限受作者身份保护的博客网站。访客可以查看首页文章列表和文章详情；注册并登录的用户可以发布文章；只有文章作者本人可以编辑或删除该文章。管理员还可以通过 Django Admin 管理文章记录。

## 2. 作业要求与实现对应关系

| 作业要求 | 项目实现 | 关键文件 |
|---|---|---|
| 创建 Django 项目 `Blog` | Django 项目包 `blog_project`，项目目录名为 `Django_Blog_Project` | `manage.py`、`blog_project/` |
| 创建 `blogs` 应用 | 已创建并加入 `INSTALLED_APPS` | `blogs/apps.py`、`blog_project/settings.py` |
| 创建 `BlogPost` 模型 | 包含 `title`、`text`、`date_added`，并增加作者外键 `author` | `blogs/models.py` |
| 创建超级用户并使用 Admin | 使用 `createsuperuser` 创建；模型已注册到后台 | `blogs/admin.py` |
| Admin 中录入多篇文章 | 后台提供新增、搜索、筛选和列表展示 | `blogs/admin.py` |
| 首页按时间顺序展示全部文章 | 模型默认按 `date_added` 倒序排列 | `blogs/models.py`、`blogs/views.py` |
| 新建和编辑文章表单 | 使用 `ModelForm`；新建、编辑视图分开实现 | `blogs/forms.py`、`blogs/views.py` |
| 每篇文章关联特定用户 | `author` 外键关联 Django 用户模型 | `blogs/models.py` |
| 文章公开访问 | 首页与文章详情不要求登录 | `blogs/views.py` |
| 仅登录用户可以新增、编辑文章 | 写操作视图使用 `login_required` | `blogs/views.py` |
| 用户只能编辑、删除自己的文章 | 查询文章时同时限定 `pk` 和 `author=request.user` | `blogs/views.py` |

## 3. 技术栈与环境

- Python 3.10 或更高版本（建议使用受支持的 Python 版本）。
- Django 5.2 系列（依赖约束：`Django>=5.2,<6.0`）。
- SQLite：本地开发默认数据库，无需单独安装数据库服务。
- HTML、Django Templates 与 CSS：构建页面和交互。
- Django 自带认证系统、会话、中间件、CSRF 防护和 Admin 后台。

## 4. 项目结构

```text
Django_Blog_Project/
├── manage.py                  # Django 命令入口
├── requirements.txt           # Python 依赖
├── README.md                  # 项目说明（GitHub 首页）
├── docs/
│   └── README.md              # 与根目录 README 完全一致
├── blog_project/              # Django 项目配置
│   ├── settings.py            # 应用、中间件、数据库、语言及时区等
│   ├── urls.py                # Admin、认证与博客路由汇总
│   ├── asgi.py
│   └── wsgi.py
├── blogs/                     # 博客应用
│   ├── models.py              # BlogPost 数据模型
│   ├── forms.py               # 文章 ModelForm
│   ├── views.py               # 首页、详情、创建、编辑、删除、注册
│   ├── urls.py                # 应用路由
│   ├── admin.py               # Admin 注册和列表配置
│   ├── tests.py               # 自动化测试
│   └── migrations/            # 初始数据库迁移
├── templates/                 # 页面模板
│   ├── base.html
│   ├── blogs/
│   └── registration/
├── static/blogs/style.css     # 页面样式
└── report/                    # 实验报告 PDF 与 LaTeX 源文件
```

## 5. 安装与运行

在项目根目录打开终端。Windows PowerShell：

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

macOS / Linux：

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

启动后访问：

- 博客首页：`http://127.0.0.1:8000/`
- 管理后台：`http://127.0.0.1:8000/admin/`
- 注册页面：`http://127.0.0.1:8000/register/`
- 登录页面：`http://127.0.0.1:8000/accounts/login/`

首次运行时，请使用 `createsuperuser` 创建管理员账号，再登录 Admin，在 **Blog posts** 中添加至少两篇短文章，以完成题目要求的后台录入操作。不要把管理员密码提交到 GitHub。

## 6. 自动化测试

执行：

```bash
python manage.py test
```

`blogs/tests.py` 当前包含 7 个测试方法，覆盖：

1. 未登录访客可以访问首页，且文章按新到旧排列；
2. 未登录访客可以访问文章详情；
3. 未登录用户访问新建文章页面会被重定向到登录页；
4. 登录用户可以创建文章，作者自动设置为当前登录用户；
5. 文章作者可以编辑自己的文章；
6. 非作者不能编辑或删除他人的文章；
7. 用户注册成功后自动登录。

请在实际提交前于本机执行测试，并将真实的命令输出或截图作为报告证据。当前交付包不包含虚构的测试通过记录。

## 7. GitHub 提交

```bash
git init
git add .
git commit -m "完成 Django Blog 实验项目"
git branch -M main
git remote add origin <https://github.com/2495843785/ag3>
git push -u origin main
```

创建仓库后，将真实仓库地址补充到实验报告；按课程要求向助教和老师开放仓库访问权限。请确认仓库中包含 `README.md`、源码、迁移文件、测试和报告，不包含 `.venv/`、`db.sqlite3`、`.env` 或个人密码。

## 8. 实验报告与提交清单

- `report/main.pdf`：按课程提供的深圳大学 LaTeX 实验报告模板排版的报告。
- `report/main.tex`：报告 LaTeX 源文件，可继续编辑；建议使用 XeLaTeX 编译。
- 封面中的姓名、学号、专业、实验时间和提交时间需由提交者填写。
- 运行项目、完成 Admin 录入、执行自动化测试并保存真实截图后，再补齐报告中的运行证据。
- 报告正文控制在课程要求的 5 页以内；封面与教师评阅页为模板独立页面。

## 9. 安全与部署注意事项

本项目定位为课程本地实验版本。当前设置使用 `DEBUG=True`、本地开发密钥和 SQLite。正式部署前必须通过环境变量管理 `SECRET_KEY`，关闭 `DEBUG`，正确设置 `ALLOWED_HOSTS`，并配置 HTTPS、安全 Cookie、生产数据库及静态文件服务。不要将真实密钥、用户密码或本地数据库提交到公开仓库。

## 10. 已知限制

- 本项目当前为课程实验原型，不包含评论、点赞、分页、图片上传、邮件验证或密码重置等扩展功能。
- 文章删除通过 POST 请求提交，并受登录和作者权限保护；页面使用 CSRF token。
- 报告中对预期页面与测试场景的说明不等同于已在提交者电脑上完成实测；提交前应按第 5、6、8 节完成验证。
