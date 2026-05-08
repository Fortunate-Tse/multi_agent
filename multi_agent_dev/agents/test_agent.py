class TestAgent:
    def generate_test(self, code: str) -> str:
        """自动生成单元测试用例"""
        test_code = '''
# 自动生成的单元测试
def test_user_calculator():
    assert user_calculator(1, 2) == 3
    assert user_calculator(10, 20) == 30
    print("✅ 所有测试用例通过")

if __name__ == "__main__":
    test_user_calculator()
'''
        return test_code.strip()