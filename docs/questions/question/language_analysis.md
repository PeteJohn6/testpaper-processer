# 题目级语言分析

## 状态与关联

语言分析是独立 `question` 的配套对象，由 `language_analysis.question_id` 关联题目。条目的 `target.text_path` 定位题目内的文本字段，`tokenizer` 指定分词实现，`index` 保存零起点、左闭右开的 token 区间。

[语言分析案例](../../../examples/questions/language_analysis.json)引用 [完整阅读题组](../../../examples/questions/source_based_single_choice.json)，定位正文中的 `designed for`。它是根据保留正文编写的学习内容，不是原试卷附带的解析。

题目可能包含多个作答点，但共享材料的语言分析只保存一份，不随试卷位置或每个作答点重复保存。分析归属于题目，不必对应标准答案或解题步骤。材料只保留正文及可选标题，不另设材料身份或片段副本。

具体定位规则见 [题目文本标记与定位](text_marking.md)。

## 复用试卷容器

整卷语言学习材料可以沿用 `exam_paper` 的章节结构。消费者遍历 `sections → subsections → questions`，按题目 ID 加载正文及关联分析，以章节和题目顺序组织展示。当前容器不提供卷面题号和独立标签。

分析不复制章节树；同一题目被不同试卷引用时仍复用同一分析。找不到分析表示暂未提供学习内容；分析引用错误或定位无效则需要修复数据。

## 检查与正文变更

`schema/ir/question/question_language_analysis.schema.json` 检查题目 ID、条目类型、JSON Pointer 形状、分词标识和区间结构。跨字段及正文相关规则由语义检查处理：

- 被引用的题目存在，路径解析结果是该题目的文本。
- 分词实现可识别，被分词文本满足不含中文的前提。
- 每个区间非空且在实际 token 范围内，按顺序排列，不重叠、不相邻。
- 已核对案例的选中文本与预期一致；整句分析的句子与选中原文一致。

正文、分词实现或预处理发生变化，需要重新核对定位，不能自动截断索引或静默使用旧位置。Schema 本身不检查正文内容或 token 范围。

当前仅实现 `tests.regex-english-v1` 测试分词器。其他实现可以使用不同标识，但在提供对应实现前不能通过运行时定位检查。

## 旧数据处理

材料的 `id` 和 `fragments` 已删除，旧 `source_id + fragment_id` 引用不再支持，Schema 和语义实现也不再保留旧入口。

历史分析不能只改字段名。需要找到所属 question 和实际正文，确认旧片段位置后重新建立 token 定位。正文缺失、重复片段或文本不一致时需要人工核对，不能猜测位置或恢复片段副本。
