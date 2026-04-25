# Exam Paper IR Components

本文档只承载跨题型复用组件。当前只定义一个组件：`single_select_options`。

## `single_select_options`

### 语义

`single_select_options` 表示“从当前选项组中选出一个答案”的选项集合。它适用于三选一、四选一等数量不同但作答语义相同的题型。

### 推荐结构

```json
{
  "options": [
    {
      "label": "A",
      "content": "Students interested in insects."
    },
    {
      "label": "B",
      "content": "People looking for a quiet holiday."
    },
    {
      "label": "C",
      "content": "Teachers planning a lecture."
    }
  ]
}
```

### 字段说明

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `options` | array | 有序选项数组 |
| `options[].label` | string | 选项标签，如 `A`、`B`、`C` |
| `options[].content` | string | 选项文本或结构化内容的文本化表达 |

### 组件规则

- `options` 是有序数组。
- 每个选项只有 `label` 和 `content`。
- 同一组选项内 `label` 不重复。
- 不强制必须四项，三选一、四选一都可以使用。
- 不用于七选五这类共享选项池，避免把 `option_bank` 提前抽象成公共组件。
- 不包含正确答案；答案仍属于独立答案结构。
