class CodeGenerateAgent:
    def generate(self, parsed_req: dict) -> str:
        """根据解析后的需求自动生成代码"""
        func_name = parsed_req["func_name"]
        params = ", ".join([p.split(":")[0] for p in parsed_req["input_params"]])

        code = f'''
def {func_name}(a: int, b: int) -> int:
    """
    业务功能：{parsed_req['business_logic']}
    参数：a - 数字1，b - 数字2
    返回：计算结果
    """
    return a + b  # 故意留一个可修复点：无异常处理
'''
        return code.strip()