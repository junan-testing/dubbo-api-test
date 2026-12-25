# dubbo-api-test

基于 **Python + dubboclient** 的 Dubbo 接口自动化测试练习项目，记录直接调用 Dubbo 服务以及封装服务对象的过程。

## 内容说明

- `script/base_server.py`：基础服务类，创建 `DubboClient` 实例
- `script/member_service.py`：`MemberService` 封装，包含按手机号查询会员、按月统计会员数量、新增会员等方法
- `script/demo01.py`：直接调用 `MemberService.findByTelephone` 的示例
- `script/demo02.py`：调用 `OrderSettingService.editNumberByDate` 修改预约数量的示例
- `data/`：Dubbo 接口测试笔记 PDF、接口文档 PDF、接口用例 Excel

## 环境要求

- Python 3.10 及以上
- 依赖：`dubboclient`（按课程或项目环境安装）

## 运行示例

1. 修改 `script/base_server.py`、`script/demo01.py`、`script/demo02.py` 中的 `YOUR_DUBBO_HOST` 为实际 Dubbo 服务地址
2. 在项目根目录执行：

```bash
python script/demo01.py
python script/demo02.py
```

3. 在代码中调用封装好的服务：

```python
from script.member_service import MemberService

ms = MemberService()
print(ms.find_by_telephone("13000000000"))
```

## 配置说明

仓库中的 Dubbo 服务地址、示例手机号均为占位符，运行前请按实际环境修改；请勿提交真实的内网地址和账号信息。

## 开发规范

- **提交规范**：采用 Conventional Commits，格式 `<type>(<scope>): <描述>`
- **分支管理**：`master` 为主分支；新功能使用 `feature/*`，修复使用 `fix/*`，文档使用 `docs/*`，通过 Pull Request 合并
- **发布**：使用语义化版本标签 `vX.Y.Z`

## 仓库地址

- Gitee: <https://gitee.com/lyh53/dubbo-api-test>
