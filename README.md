# dubbo-api-test

Dubbo 接口测试的练习记录：用 Python 的 dubboclient 直接调 Dubbo 服务，再把调用封装成服务对象。就两个示例脚本，不是框架。

## 内容

- `script/base_server.py`：基础服务类，创建 `DubboClient` 实例
- `script/member_service.py`：`MemberService` 封装，按手机号查会员、按月统计会员数、新增会员
- `script/demo01.py`：直接调 `MemberService.findByTelephone` 的示例
- `script/demo02.py`：调 `OrderSettingService.editNumberByDate` 改预约数量的示例
- `data/`：学习资料，Dubbo 接口测试笔记 PDF、传智健康 Dubbo 接口文档 PDF、接口用例 Excel

## 快速开始

Python 3.10+，依赖只有 `dubboclient`。仓库没有 `requirements.txt`，按自己课程或项目环境装。

先把 `script/base_server.py`、`script/demo01.py`、`script/demo02.py` 里的 `YOUR_DUBBO_HOST` 换成实际 Dubbo 服务地址，然后在仓库根目录执行：

```bash
python script/demo01.py
python script/demo02.py
```

也可以在自己的代码里调封装好的服务：

```python
from script.member_service import MemberService

ms = MemberService()
print(ms.find_by_telephone("13000000000"))
```

## 已知限制

- 练习项目：没有断言、没有用例组织、没有报告，就是把调用跑通并封装了一层
- 没有可用的 Dubbo 服务就跑不起来，仓库里的地址和手机号都是占位符；别把真实内网地址和账号提交进来
- `data/` 里的 PDF 和 Excel 是课程配套资料，对应传智健康那个练习项目，换项目用不上
- `dubboclient` 的安装来源和版本没在仓库里写明，环境不同可能要自己找

## 许可证

仓库暂未添加 LICENSE 文件。在补上之前，默认保留所有权利；`data/` 里的课程资料版权归原作者。

Gitee 镜像：<https://gitee.com/junan-testing/dubbo-api-test>
