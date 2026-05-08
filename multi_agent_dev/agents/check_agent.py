class CodeCheckAgent:
    def check(self, code: str) -> dict:
        """代码质量、语法、规范检查"""
        errors = []
        has_error = False

        # 检查异常处理
        if "try" not in code and "except" not in code:
            errors.append("缺少参数异常处理")
            has_error = True

        # 检查注释
        if '"""' not in code:
            errors.append("缺少函数文档注释")
            has_error = True

        return {
            "has_error": has_error,
            "errors": errors,
            "score": 60 if has_error else 100
        }