class RequirementAgent:
    def analyze(self, requirement: str) -> dict:
        """解析需求，提取功能、输入输出、业务逻辑"""
        return {
            "func_name": "user_calculator",
            "description": requirement[:50],
            "input_params": ["a: int", "b: int"],
            "output": "int",
            "business_logic": "实现两个数字的加法运算"
        }