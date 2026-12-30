# 力扣

状态：✅ 会　⚠️ 细节出错，需要重做

| 题目 | 状态 | 关键点 |
|---|---|---|
| [15 三数之和](https://leetcode.cn/problems/3sum/) | ⚠️ | 相向双指针，先排序 |
| [20 有效的括号](https://leetcode.cn/problems/valid-parentheses/) | ⚠️ | 反例立刻返回，最后看栈是否为空 |
| [34 查找首尾位置](https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/) | ✅ | 两次 lower_bound |
| [35 搜索插入位置](https://leetcode.cn/problems/search-insert-position/) | ✅ | 左闭右开二分 |
| [46 全排列](https://leetcode.cn/problems/permutations/) | ✅ | used 数组，存 path 的拷贝 |
| [48 旋转图像](https://leetcode.cn/problems/rotate-image/) | ✅ | 转置，再翻转每一行 |
| [49 字母异位词分组](https://leetcode.cn/problems/group-anagrams/) | ⚠️ | 排序后的字符串当 key |
| [56 合并区间](https://leetcode.cn/problems/merge-intervals/) | ⚠️ | 按左端点排序，右端点取 max |
| [94 二叉树的中序遍历](https://leetcode.cn/problems/binary-tree-inorder-traversal/) | ⚠️ | 递归会，迭代要用 cur 边走边压 |
| [102 二叉树的层序遍历](https://leetcode.cn/problems/binary-tree-level-order-traversal/) | ✅ | 先存下 queue.size() |
| [146 LRU 缓存](https://leetcode.cn/problems/lru-cache/) | ✅ | 哈希表定位，双向链表排序 |
| [148 排序链表](https://leetcode.cn/problems/sort-list/) | ⚠️ | 归并，接住递归的返回值 |
| [189 轮转数组](https://leetcode.cn/problems/rotate-array/) | ✅ | 三次翻转，先 k %= n |
| [200 岛屿数量](https://leetcode.cn/problems/number-of-islands/) | ⚠️ | 先判越界，再标记，再递归 |
| [206 反转链表](https://leetcode.cn/problems/reverse-linked-list/) | ✅ | 先存 next 再改指向 |
| [215 第 K 个最大元素](https://leetcode.cn/problems/kth-largest-element-in-an-array/) | ✅ | 大小为 K 的小顶堆 |

- [踩过的坑](坑.md)
- [单题笔记模板](_模板.md)
