import java.util.*;

/**
 * 二叉树模板：94 中序遍历。提交到平台时类名改成 Main。
 *
 * 输入（层序，空节点写 null）：
 * 4
 * 1 null 2 3
 * 输出：1 3 2
 */
public class P94 {
    static class TreeNode {
        int val;
        TreeNode left;
        TreeNode right;
        TreeNode(int val) {
            this.val = val;
        }
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        Integer[] arr = new Integer[n];
        for (int i = 0; i < n; i++) {
            String s = sc.next();
            if (!"null".equals(s)) {
                arr[i] = Integer.parseInt(s);
            }
        }
        List<Integer> res = new ArrayList<>();
        dfs(buildTree(arr), res);
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < res.size(); i++) {
            if (i > 0) sb.append(' ');
            sb.append(res.get(i));
        }
        System.out.println(sb);
    }

    static void dfs(TreeNode root, List<Integer> res) {
        if (root == null) return;
        dfs(root.left, res);
        res.add(root.val);
        dfs(root.right, res);
    }

    static TreeNode buildTree(Integer[] arr) {
        if (arr.length == 0 || arr[0] == null) return null;
        Deque<TreeNode> q = new ArrayDeque<>();
        TreeNode root = new TreeNode(arr[0]);
        q.offer(root);
        int i = 1;
        while (i < arr.length && !q.isEmpty()) {
            TreeNode cur = q.poll();
            if (i < arr.length && arr[i] != null) {
                cur.left = new TreeNode(arr[i]);
                q.offer(cur.left);
            }
            i++;
            if (i < arr.length && arr[i] != null) {
                cur.right = new TreeNode(arr[i]);
                q.offer(cur.right);
            }
            i++;
        }
        return root;
    }
}
