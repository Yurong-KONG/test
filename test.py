"""简单的冒泡排序示例

运行后将打印原始列表和排序后的结果。
"""

from typing import List


def bubble_sort(arr: List[int]) -> List[int]:
	"""就地冒泡排序，返回排序后的列表引用。"""
	n = len(arr)
	for i in range(n):
		swapped = False
		for j in range(0, n - i - 1):
			if arr[j] > arr[j + 1]:
				arr[j], arr[j + 1] = arr[j + 1], arr[j]
				swapped = True
		if not swapped:
			break
	return arr


if __name__ == "__main__":
	data = [64, 34, 25, 12, 22, 11, 90]
	print("原始列表：", data)
	sorted_data = bubble_sort(data.copy())
	print("排序后：", sorted_data)

