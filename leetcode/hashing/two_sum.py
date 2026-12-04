"""LeetCode 1. 两数之和。

题目：
给定一个整数数组 nums 和一个整数目标值 target，请在数组中找出两个
相加等于 target 的整数，并返回它们的数组下标。

可以假设每组输入只会有一个答案，并且同一个数组元素不能重复使用。
答案可以按任意顺序返回。

示例：
    输入：nums = [2, 7, 11, 15], target = 9
    输出：[0, 1]
    解释：nums[0] + nums[1] == 9，因此返回 [0, 1]。

练习目标：
使用多种方法解决该问题，并分别运行、比较每种解法。

运行方式：
    python leetcode/hashing/two_sum.py brute_force
    python leetcode/hashing/two_sum.py hash_map
    python leetcode/hashing/two_sum.py all
"""

import argparse
from collections.abc import Callable


SolutionFunction = Callable[[list[int], int], list[int]]


def two_sum_brute_force(nums: list[int], target: int) -> list[int]:
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            if nums[i]+nums[j]==target:
                return [i,j]
    return        


def two_sum_hash_map(nums: list[int], target: int) -> list[int]:
    seen = {}
    for i in range(len(nums)):
        need = target - nums[i]
        if need in seen:
            return [i,seen[need]]
        seen[nums[i]]=i

    return 


# 新增解法时：
# 1. 在上方添加一个解法函数；
# 2. 在这里注册它；
# 3. 它就可以通过命令行单独运行。
SOLUTIONS: dict[str, SolutionFunction] = {
    "brute_force": two_sum_brute_force,
    "hash_map": two_sum_hash_map,
}


TEST_CASES = [
    ([2, 7, 11, 15], 9, [0, 1]),
    ([3, 2, 4], 6, [1, 2]),
    ([3, 3], 6, [0, 1]),
]


def run_solution(solution_name: str) -> None:
    """使用公共测试用例运行一个指定解法。"""
    solution = SOLUTIONS[solution_name]
    print(f"\n正在运行：{solution_name}")

    for case_number, (nums, target, expected) in enumerate(TEST_CASES, start=1):
        try:
            actual = solution(nums.copy(), target)
        except NotImplementedError as error:
            print(f"尚未实现：{error}")
            return

        status = "通过" if actual == expected else "失败"
        print(
            f"用例 {case_number}：{status} | "
            f"nums={nums}, target={target}, "
            f"期望={expected}, 实际={actual}"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description="分别运行两数之和的不同解法")
    parser.add_argument(
        "solution",
        nargs="?",
        default="all",
        choices=[*SOLUTIONS, "all"],
        help="要运行的解法；默认运行全部解法",
    )
    args = parser.parse_args()

    if args.solution == "all":
        for solution_name in SOLUTIONS:
            run_solution(solution_name)
    else:
        run_solution(args.solution)


# 提交到力扣时保留这个类，并让它调用你想提交的解法。
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        return two_sum_hash_map(nums, target)


if __name__ == "__main__":
    main()
