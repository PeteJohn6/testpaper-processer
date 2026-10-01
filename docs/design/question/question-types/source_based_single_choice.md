# 基于材料/情境的单选题组：`source_based_single_choice`

## 适用范围

`source_based_single_choice` 表示“共同材料或共同情境 + 多个单选作答点”的题目内容。阅读理解 A/B/C/D、听力长对话/独白后的多小题，以及其他共享同一段材料或情境说明的单选题组，都应使用这一结构。

典型场景：

- 阅读材料后跟多道四选一题。
- 听一段录音后回答多道三选一题。
- 一段图文、公告、对话场景后跟多道单选题。

单个作答点、没有共享材料或情境的选择题应使用 [`single_choice`](single_choice.md)。

## 结构示例

阅读题组：

```json
{
  "id": "q-reading-expedition-entomology",
  "type": "source_based_single_choice",
  "content": {
    "instruction": "阅读下面短文，从每题所给的A、B、C和D四个选项中选出最佳选项。",
    "source_material": {
      "id": "src-expedition-entomology",
      "title": "Expedition Entomology",
      "text": "Expedition Entomology is a programme designed for students..."
    },
    "items": [
      {
        "id": "q21",
        "stem": "Who is Expedition Entomology most suitable for?",
        "options": [
          { "label": "A", "content": "Students interested in insects." },
          { "label": "B", "content": "People looking for a quiet holiday." }
        ]
      }
    ]
  }
}
```

听力题组：

```json
{
  "id": "q-listening-8-10",
  "type": "source_based_single_choice",
  "content": {
    "instruction": "听第7段录音，回答第8至10题。",
    "source_material": {
      "id": "src-listening-7",
      "text": "试卷图片未提供听力原文；该题组来源为第7段录音。"
    },
    "items": [
      {
        "id": "q8",
        "stem": "What is the man doing right now?",
        "options": [
          { "label": "A", "content": "Decorating his new office." },
          { "label": "B", "content": "Hunting for office facilities." }
        ]
      }
    ]
  }
}
```

字段级结构、必需字段、选项约束和 `$ref` 关系以 `schema/ir/question/question-types/source_based_single_choice.schema.json` 为准。

## 容器挂载提示

本题型通常包含多个作答点。挂载到 `exam_paper` 时，`question_instance.numbers` 按顺序绑定 `content.items[]`，例如听力第 8、9、10 题应作为一个 `question_instance`，并写入 `"numbers": [8, 9, 10]`。

没有听力原文时，`source_material.text` 应写入明确占位说明，避免把共享录音情境拆散到多个独立 `single_choice` 题目中。
