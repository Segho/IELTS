/* 学习工作台数据 —— 每次判卷后，AI 在同一批提交里维护本文件 */
/* 维护规则见 README「十二、学习工作台」 */

window.WORKBENCH = {
  updated: "2026-12-21",
  today: "2026-12-21",

  current: "P3 句子类型（进行中）",
  todo: [
    "P3 单点专项：反义疑问 10 题 + 间接引语 8 题（连对 10 才出 P3 卷 2）",
    "每日复现 20261221（10 题）"
  ],

  modules: [
    { id: "P1",  name: "骨架&主谓一致", status: "passed" },
    { id: "P2",  name: "时态系统",      status: "failed" },
    { id: "P3",  name: "句子类型",      status: "active" },
    { id: "P4",  name: "名词与数量",    status: "todo" },
    { id: "P5",  name: "冠词(一)",      status: "todo" },
    { id: "P6",  name: "冠词(二)+代词", status: "todo" },
    { id: "P7",  name: "非谓语",        status: "todo" },
    { id: "P8",  name: "从句(一)",      status: "todo" },
    { id: "P9",  name: "从句(二)",      status: "todo" },
    { id: "P10", name: "虚拟语气",      status: "todo" },
    { id: "P11", name: "情态与推测",    status: "todo" },
    { id: "P12", name: "特殊结构与标点", status: "todo" },
    { id: "P13", name: "综合",          status: "todo" }
  ],

  timeline: [
    {
      date: "2026-12-14",
      mastered: ["主谓一致规则识别（选择全对）", "主谓一致产出通过（卷3 13/15）"],
      exposed:  ["纯产出崩盘（卷2 3/15）", "自查勾选式无效", "读题不准"],
      items: [
        { name: "骨架&主谓一致-1", score: "9.5/15", quiz: "quiz/P1-骨架&主谓一致/骨架&主谓一致-1.html", analysis: "quiz/P1-骨架&主谓一致/骨架&主谓一致-1解析.html" },
        { name: "骨架&主谓一致-2", score: "3/15",   quiz: "quiz/P1-骨架&主谓一致/骨架&主谓一致-2.html", analysis: "quiz/P1-骨架&主谓一致/骨架&主谓一致-2解析.html" },
        { name: "骨架&主谓一致-3", score: "13/15",  quiz: "quiz/P1-骨架&主谓一致/骨架&主谓一致-3.html", analysis: "quiz/P1-骨架&主谓一致/骨架&主谓一致-3解析.html" }
      ]
    },
    {
      date: "2026-12-15",
      mastered: ["主谓一致产出层结案（P1 通过）", "时态判断层", "可数性识别与谓语单数"],
      exposed:  ["冠词 the 缺失", "不可数计数结构（two advice）", "被动漏 be"],
      items: [
        { name: "骨架&主谓一致-4", score: "主谓8/10", quiz: "quiz/P1-骨架&主谓一致/骨架&主谓一致-4.html", analysis: "quiz/P1-骨架&主谓一致/骨架&主谓一致-4解析.html" },
        { name: "综合诊断-1", score: "10.5/20", quiz: "quiz/D-诊断/综合诊断-1.html", analysis: "quiz/D-诊断/综合诊断-1解析.html" },
        { name: "可数性与a-an-1", score: "14.5/23", quiz: "quiz/X-补丁/可数性与a-an/可数性与a-an-1.html", analysis: "quiz/X-补丁/可数性与a-an/可数性与a-an-1解析.html" },
        { name: "时态系统-1", score: "14/25", quiz: "quiz/P2-时态系统/时态系统-1.html", analysis: "quiz/P2-时态系统/时态系统-1解析.html" }
      ]
    },
    {
      date: "2026-12-16",
      mastered: ["时态判断层互证（两卷选择层稳定）"],
      exposed:  ["现在完成当万能过去（R-37）", "过去完成缺失", "谓语只写一半（R-39）"],
      items: [
        { name: "时态系统-2", score: "14/28", quiz: "quiz/P2-时态系统/时态系统-2.html", analysis: "quiz/P2-时态系统/时态系统-2解析.html" }
      ]
    },
    {
      date: "2026-12-17",
      mastered: ["时态呼应后退（R-38）", "谓语写一半已修（R-39）"],
      exposed:  ["不规则动词过去分词（see/hold/build）", "过去完成缺失", "改写擅自改时态（R-44）"],
      items: [
        { name: "谓语形式-1", score: "12.5/25", quiz: "quiz/X-补丁/谓语形式/谓语形式-1.html", analysis: "quiz/X-补丁/谓语形式/谓语形式-1解析.html" }
      ]
    },
    {
      date: "2026-12-19",
      mastered: ["被动漏 be（R-33）连对 +1"],
      exposed:  ["不规则分词未修", "改写纪律未修"],
      items: [
        { name: "每日复现-20261219", score: "5过1", quiz: "quiz/R-每日复现/每日复现-20261219.html", analysis: "quiz/R-每日复现/每日复现-20261219解析.html" }
      ]
    },
    {
      date: "2026-12-20",
      mastered: ["句式判断层（否定转移、Let's 尾巴、间接引语语序）"],
      exposed:  ["间接引语三件套不全（R-46）", "感叹句结构（R-47）", "祈使句缺 be（R-48）", "反义疑问不按规则（R-49）", "划线提问未换疑问词（R-50）"],
      items: [
        { name: "句子类型-1", score: "6.5/19", quiz: "quiz/P3-句子类型/句子类型-1.html", analysis: "quiz/P3-句子类型/句子类型-1解析.html" },
        { name: "每日复现-20261220", score: "未做", quiz: "quiz/R-每日复现/每日复现-20261220.html", analysis: null }
      ]
    },
    {
      date: "2026-12-21",
      mastered: ["过去完成缺失（R-41）修复", "完成时当万能过去（R-37）修复", "改语态不动时态（R-44）修复"],
      exposed:  ["祈使句缺 be（R-48）未修复", "特殊疑问句 did+原形不会（R-50）", "he/she 性别混淆"],
      items: [
        { name: "反义疑问与间接引语-1", score: "待做", quiz: "quiz/X-补丁/反义疑问与间接引语/反义疑问与间接引语-1.html", analysis: null },
        { name: "每日复现-20261221", score: "6/10", quiz: "quiz/R-每日复现/每日复现-20261221.html", analysis: "quiz/R-每日复现/每日复现-20261221解析.html" }
      ]
    }
  ]
};
