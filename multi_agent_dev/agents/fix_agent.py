class FixAgent:
    def fix(self, code: str, check_result: dict) -> str:
        """自动修复代码问题"""
        fixed_code = code

        if "缺少参数异常处理" in check_result["errors"]:
            fixed_code = fixed_code.replace(
                "return a + b",
                '''try:
        return a + b
    except TypeError:
        raise ValueError("参数必须是数字类型")'''
            )

        return fixed_code