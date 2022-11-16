import json

from script.base_server import BaseServer


class MemberService(BaseServer):
    def __init__(self):
        super().__init__()  # 表示调用父类的init方法,super()用于继承父类属性
        self.server_name = "MemberService"

    def find_by_telephone(self, tel):
        resp = self.dubbo_client.invoke(self.server_name, "findByTelephone", tel)
        if resp == "null":
            return None
        else:
            # json.loads(string)作用是将string类型的数据还原成字典或列表的格式
            return json.loads(resp)

    def find_member_count_by_mothons(self, months):
        resp = self.dubbo_client.invoke(self.server_name, "findMemberCountByMonths", months)
        return json.loads(resp)

    def add(self, info):
        info["class"] = "com.itheima.pojo.Member"
        resp = self.dubbo_client.invoke(self.server_name, "add", info)
        if resp == "Null":
            return False
        else:
            return True


if __name__ == '__main__':
    ms = MemberService()
    res = ms.find_by_telephone("13020210001")
    print(res)
    print("===" * 50)
    months = "[2022.7]"
    res = ms.find_member_count_by_mothons(months)
    print(res)
