from agents import (
    RequirementAgent,
    CodeGenerateAgent,
    CodeCheckAgent,
    TestAgent,
    FixAgent
)

def main():
    print("=" * 60)
    print("🚀 多Agent驱动研发流程自动化助手 启动")
    print("=" * 60)

    # 1. 输入需求
    requirement = input("\n请输入你的开发需求：")

    # 2. 需求解析Agent
    req_agent = RequirementAgent()
    parsed_req = req_agent.analyze(requirement)
    print(f"\n✅ 需求解析完成：{parsed_req}")

    # 3. 代码生成Agent
    code_agent = CodeGenerateAgent()
    code = code_agent.generate(parsed_req)
    print("\n📝 自动生成代码：")
    print(code)

    # 4. 代码检查Agent
    check_agent = CodeCheckAgent()
    check_result = check_agent.check(code)
    print(f"\n🔍 代码检查结果：{check_result}")

    # 5. 自动修复Agent（有问题就修复）
    if check_result["has_error"]:
        fix_agent = FixAgent()
        code = fix_agent.fix(code, check_result)
        print("\n🛠️ 自动修复后代码：")
        print(code)

    # 6. 测试用例生成Agent
    test_agent = TestAgent()
    test_code = test_agent.generate_test(code)
    print("\n🧪 自动生成测试用例：")
    print(test_code)

    print("\n🎉 全流程自动化完成！")
    print("=" * 60)

if __name__ == "__main__":
    main()