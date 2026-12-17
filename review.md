# 复现清单

> **读者是 AI。读完 SYNC 即可排题；第 4 节明细含答案，自测时不要展开。**
> 本文件只负责**排程**；错因归类以 `profile.md` 第四节为唯一权威。

---

## SYNC（AI 必读，勿超过 10 行）

| key | value |
|---|---|
| 待复现 / 已修复 | 44 条 / 0 条 |
| 到期统计 | **12-17（今天）5 条**（R-12、R-13、R-15、R-17、R-40）｜逾期：12-15 共 8 条、12-16 共 14 条｜12-18：12 条｜12-19：2 条（R-34、R-35）｜12-20：3 条（R-32、R-38、R-39） |
| 今日该做 | 取 **5 条**：R-12、R-13、R-15、R-17、R-40；出补丁卷 2 之前必须先清 **R-41、R-42** |
| 优先顺序 | **R-42（不规则分词）**＞ R-41（过去完成缺失）＞ R-33（被动漏 be/been）＞ R-37（完成时滥用）＞ R-44（改写纪律）＞ R-32 ＞ R-36 ＞ R-40 |
| 本案新增 | 补丁卷 1（12.5/25）→ 新增 **R-41、R-42、R-44、R-45**；**R-43 与 R-33 同根因，已并入 R-33** |
| 已变动 | 答对 +1：R-38、R-39、R-32 → 12-20｜复发清零：R-06、R-33、R-36、R-37 → 12-18 |
| 操作 | 答对 +1 并重算日期；答错清零回 1 天后。每次只做 5 条（约 8 分钟） |

---

## 一、间隔规则

| 连续答对次数 | 下次复现间隔 |
|---|---|
| 0（新错） | 1 天后 |
| 1 | 3 天后 |
| 2 | 7 天后 |
| 3 | 21 天后 |
| 4 | **移入「已修复」，不再复现** |

答错则连续正确清零，回到 1 天后。

---

## 二、怎么用

1. 从「待复现」表取**到期日 ≤ 今天**的 5 条（按 SYNC 的优先顺序）
2. 按「自测方式」做，**先不展开答案**
3. 做完展开 `<details>` 自查，答对 +1、答错清零，重算日期
4. 需要我判，就把这 5 题答案发我

---

## 三、待复现

| ID | 到期日 | 连对 | 错因 | 模块 |
|---|---|---|---|---|
| R-01 | 2026-12-15 | 0 | 系动词误判为主谓宾补 | P1 |
| R-02 | 2026-12-15 | 0 | `than` 前没有比较级 | P1 |
| R-03 | 2026-12-18 | 1 | `neither…nor` 后加否定（否定叠加）——**卷 4 已正确** | P1 |
| R-04 | 2026-12-18 | 1 | 代词格：主语位用宾格（`Neither her…`）——**卷 4 首次修复** | P1 |
| R-05 | 2026-12-15 | 0 | 词义边界：`commit` ≠ 提交 | P1 |
| R-06 | 2026-12-18 | 0 | 句首未大写、句末缺句号——**补丁卷 1 复发**：`he said`、`i arrived`；P2 卷 2 全篇小写 `i` | P1 |
| R-07 | 2026-12-15 | 0 | `having` 后误用动词原形 | P7 预练 |
| R-08 | 2026-12-15 | 0 | 非谓语否定写成 `doesn't` | P7 预练 |
| R-09 | 2026-12-15 | 0 | 非谓语主动/被动判断错 | P7 预练 |
| R-10 | 2026-12-15 | 0 | 一句两谓语（非谓语位置填了谓语） | P7 预练 |
| R-11 | 2026-12-18 | 1 | `there be` 就近原则（`There are a book`）——**卷 4 09 已正确** | P1 |
| R-12 | 2026-12-17 | 1 | `neither of + 复数` 误当复数、误改肯定 | P1 |
| R-13 | 2026-12-17 | 1 | 百分数 + `of` + 名词未看名词 | P1 |
| R-14 | 2026-12-18 | 1 | `police` 当单数——**卷 4 06 已正确** | P1 |
| R-15 | 2026-12-17 | 1 | 数词后 `hundred` 加 s | P1 |
| R-16 | 2026-12-16 | 0 | 漏谓语（整句无动词）——**综合诊断 14 复发**：`How many people in the room` | P1 |
| R-17 | 2026-12-17 | 1 | 形容词误作动词（`to responsible`） | P1 |
| R-18 | 2026-12-15 | 0 | 不及物动词误用被动（`be arrived`） | P1 |
| R-19 | 2026-12-16 | 0 | `neither…or` 搭配错（应为 `neither…nor`） | P1 |
| R-20 | 2026-12-16 | 0 | 不可数名词误加 `a` / 误加复数 `s`——**补丁卷 09 复发**：`a new equipment` | P4 |
| R-21 | 2026-12-16 | 0 | `each` 直接接复数名词（`each students`） | P4 |
| R-22 | 2026-12-16 | 0 | 比较对象不对等——**补丁卷 15 复发**：`is more than you` | P2 |
| R-23 | 2026-12-16 | 0 | `what` 作主语用复数谓语（`what have made`） | P1 |
| R-24 | 2026-12-16 | 0 | 冠词 `the` 缺失——**补丁卷 13 复发**：`in room` | P5 预练 |
| R-25 | 2026-12-16 | 0 | 宾补误判为双宾（`appointed her chairman`） | P1 |
| R-26 | 2026-12-16 | 0 | `a number of` 误套 `the number of` 的单数规则 | P4 |
| R-27 | 2026-12-16 | 0 | `a/an` 按读音判断失误——**补丁卷 02、19 复发**：`an university`（/juː/ 是辅音） | P5 预练 |
| R-28 | 2026-12-16 | 0 | `not only…but also` 语序与结构错乱 | P12 预练 |
| R-29 | 2026-12-16 | 0 | `suggest` 结构：诊断对但改后仍错（`suggested me see`） | P7 预练 |
| R-30 | 2026-12-16 | 0 | **不可数名词计数结构缺失**：`two advice`、`two furniture`、`many advice`、`How many furniture` | P4 |
| R-31 | 2026-12-16 | 0 | **指示词与不可数不匹配**：`these information` | P4 |
| R-32 | 2026-12-20 | 1 | **助动词后未用动词原形**：`would came`——P2 卷 2 复发 2 次；**补丁卷 1 段落⑤ `will opened → will open` 改对** | P2 |
| R-33 | 2026-12-18 | 0 | **被动语态漏 `be`/`been`**：`sent`、`has finished`——**补丁卷 1 复发**：`has built`（18）、`has not published`（07，应 `have not been published`）｜**原 R-43 并入本条** | P7 |
| R-34 | 2026-12-19 | 1 | **时间状语语序**：`at yesterday this time`——**P2 卷 2 两处都对**（`at 9 pm yesterday`／`at this time tomorrow`） | P3 |
| R-35 | 2026-12-19 | 1 | **条件句主将从现混搭**：`If it rains … we would`——**P2 卷 2 第 06 题主将从现干净** | P9 |
| R-36 | 2026-12-18 | 0 | **单复数细节漏写**：`five year`、`the earth move`——**补丁卷 1 复发**：`results` 配 `has`（07）；但 `studying`／`five years`／`was built` 已对 | P1/P4 |
| R-37 | 2026-12-18 | 0 | **现在完成当万能过去**：有明确过去时间仍用完成——`has left`、`have met`、改错 `have gone`；**补丁卷 1 再犯 3 次**（`was broken`、`has built in 1998`、改错①） | P2 |
| R-38 | 2026-12-20 | 1 | **时态呼应未后退**：`He promised that he will send`——**补丁卷 1 三处全对**（`would send`／`was busy`／`would give`） | P3 |
| R-39 | 2026-12-20 | 1 | **谓语只写一半**：`had already`（应为 `had already begun`）——**补丁卷 1 第 08 题 `had / left` 两空都填** | P2 |
| R-40 | 2026-12-17 | 0 | **改错把正确处改错**：`who sold tea` → `who sales tea`；改错倾向「换个更难的时态」 | P2 |
| R-41 | 2026-12-18 | 0 | **过去完成缺失**：该 `had done` 时用一般过去／现在完成——补丁卷 1 共 5 处（填空 01、改写 13、翻译 17、改错①③） | P2 |
| R-42 | 2026-12-18 | 0 | **不规则动词过去分词写错**：`see → seen`、`hold → held`、`build → built`（补丁卷 1 填空 06、09）；与 R-32 同族：分词形式没掌握 | P2 |
| R-44 | 2026-12-18 | 0 | **改写时擅自改时态**：`will → would`（11）、`has broken → was broken`（12）。只改语态，不动时态 | P3 |
| R-45 | 2026-12-18 | 0 | **改错把「明确过去」改成现在完成**：补丁卷 1 段落① `have decided → has decided`（应 `decided`） | P2 |

---

## 四、明细（自测时不要展开）

### R-01 · 系动词误判

**自测**：`Public transport has become more reliable in recent years.` 属于五类句型的哪一类？说明理由。

<details><summary>答案</summary>

**主系表。** `become` 是「变得」类系动词（get / become / turn / go / grow），后面接的 `more reliable` 是表语，不是宾语。

判断口诀：**系动词后面跟形容词 → 主系表。**
</details>

---

### R-02 · `than` 必须有比较级

**自测**：改正 `The number of students is increasing than last year.`

<details><summary>答案</summary>

**The number of students in this class increased last year.**

两处错：
1. `than` 前面必须有比较级（more / -er）。原句没有比较对象，`than` 不该出现
2. 「去年增加了」是已发生的事 → 一般过去时 `increased`，不是现在进行

补充：若要真的比较，应写成 `The number of students is larger than last year.`
</details>

---

### R-03 · `neither…nor` 否定叠加

**自测**：改正 `Neither her parents nor her doesn't like this plan.`

<details><summary>答案</summary>

**Neither he nor his parents like this plan.**

三处错：
1. 代词性别：`her` → `he`（主语位用主格）
2. 否定叠加：`neither…nor` 本身已是否定，后面用肯定谓语，去掉 `doesn't`
3. 就近原则：离谓语最近的是 `his parents`（复数）→ `like`，不是 `likes`
</details>

---

### R-04 · 代词格

**自测**：`Neither ___ (he) nor his parents…` 该用 `he` 还是 `him`？为什么？

<details><summary>答案</summary>

**`he`（主格）。**

`neither…nor` 连接的是**主语**，主语位必须用主格（I / he / she / they）。宾格（me / him / her）只用在动词或介词后。

同类错误：`Me and my friend went there` ❌ → `My friend and I went there` ✅
</details>

---

### R-05 · 词义边界：`commit`

**自测**：用英文说出「交作业」的两种说法。

<details><summary>答案</summary>

**hand in the assignment** / **submit the assignment**

`commit` 是「犯（罪）、承诺、投入」，**不能**表示「提交」。

易混对：
| 你容易混 | 正确 |
|---|---|
| commit jobs | hand in / submit |
| investigate（投资） | invest |
| efficiently（有效） | effectively |
</details>

---

### R-06 · 大小写与句末标点

**自测**：改正 `the number of students has increased since last year`（两句要求：句首大写、句末标点）

<details><summary>答案</summary>

**The number of students has increased since last year.**

规则：
- 句首第一个字母大写
- 陈述句末尾用句号 `.`，不是无标点

这是最低级但最容易被扣分的错误，因为阅卷人第一眼就看到。
</details>

---

### R-07 · `having` 后接过去分词

**自测**：填空
1. Having ___ (write) the letter, she posted it.
2. Having ___ (finish) his work, he left.
3. Having ___ (be) told the news, she cried.

<details><summary>答案</summary>

1. **written**
2. **finished**
3. **been**

**规则：`have / has / had / having` 后面永远是过去分词（V-ed）。**

`having` 不是特殊结构，它就是 `have done` 的分词形式，规则完全一样。
</details>

---

### R-08 · 非谓语的否定

**自测**：把 `Because she did not know what to say, she remained silent.` 改成非谓语形式。

<details><summary>答案</summary>

**Not knowing what to say, she remained silent.**

**非谓语的否定只有一种写法：`not` 直接放最前。**

| 形式 | 否定 |
|---|---|
| doing | not doing |
| done | not done |
| having done | not having done |
| to do | not to do |

**不能用 `doesn't / don't / didn't`**——那些是限定动词，需要主语。
</details>

---

### R-09 · 非谓语主动 / 被动

**自测**：`___ (compare) with last year, sales have doubled.` 填 `Comparing` 还是 `Compared`？为什么？

<details><summary>答案</summary>

**Compared。**

sales 是**被比较**的对象，不是自己比。补全成从句即可看出：
`When sales **are compared** with last year` → 被动 → `done` → `Compared`

**判断法：把分词补成完整从句，看主语是「做」还是「被做」。**
</details>

---

### R-10 · 一句一谓语

**自测**：`The problem ___ (discuss) at the meeting is urgent.` 能填 `was discussed` 吗？为什么？

<details><summary>答案</summary>

**不能。**

`is` 已经占了谓语位置。再填 `was discussed` 就变成两个谓语、中间没有连词 → 句子崩掉。

正确填法（三种都对，看时间）：
- `discussed`（已讨论过）
- `being discussed`（正在讨论）
- `to be discussed`（将要讨论）

**规则：句子里已经有谓语，其他地方出现的动词一律必须是非谓语。**
</details>

---

### R-11 · `there be` 就近原则

**自测**：改正 `There are a book and two pens on the desk.`

<details><summary>答案</summary>

**There is a book and two pens on the desk.**

`there be` 的谓语看<b>离它最近</b>的名词：`a book` 单数 → `is`。不是看总数「三样东西」。

规则：there be 就近原则，只认第一个名词。
</details>

---

### R-12 · `neither of` 是单数

**自测**：改正 `Neither of the two answers are correct.`（保持「两个都不对」的意思，不许改成肯定）

<details><summary>答案</summary>

**Neither of the two answers is correct.**

`neither` 本身是单数，`neither of + 复数名词` 谓语仍用单数 `is`。

纠错<b>只能改错的那一处</b>，不许把 `neither`（都不）改成 `both`（都）——那样原意就反了。
</details>

---

### R-13 · 百分数看 `of` 后的名词

**自测**：填空 `Sixty percent of the students ___ (live / lives) on campus.`

<details><summary>答案</summary>

**live。**

百分数 / 分数 + `of` + 名词 → 谓语<b>看 `of` 后面的名词</b>：`students` 复数 → `live`。

对比：`Sixty percent of the water is polluted.`（water 不可数 → is）
</details>

---

### R-14 · `police` 永远是复数

**自测**：改正 `The police is investigating the case.`

<details><summary>答案</summary>

**The police are investigating the case.**

`police` 永远是复数，谓语用 `are`。同类：`people`、`cattle` 也是复数。

（单个警察要说 `a police officer`）
</details>

---

### R-15 · 数词后 `hundred` 不加 s

**自测**：填空 `Two ___ (hundred / hundreds) kilometers is too far.`

<details><summary>答案</summary>

**hundred。**

具体数词后面的 `hundred / thousand / million` 不加 s：`two hundred`、`five thousand`。

只有 `hundreds of`（成百上千）这种不确指时才加 s。
</details>

---

### R-16 · 句子必须有谓语

**自测**：改正 `Neither he nor his sister in here.`

<details><summary>答案</summary>

**Neither he nor his sister is here.**

原句<b>没有动词</b>。`in here` 不是谓语，需要补一个系动词 `is`。

就近原则：离谓语最近的是 `his sister`（单数）→ `is`。

<b>写英文第一件事：确认这句话的谓语动词是什么。没有谓语就不是句子。</b>
</details>

---

### R-17 · 形容词不能直接当动词

**自测**：改正 `You or he needs to responsible for this.`

<details><summary>答案</summary>

**Either you or he is responsible for this.**

`responsible` 是形容词，不能跟在 `to` 后当动词。要写成 `be responsible for`。

另补 `either`：要么……要么是 `either…or`，不能只写一半。
</details>

---

### R-18 · 不及物动词没有被动

**自测**：改正 `The number of students has been arrived forty.`

<details><summary>答案</summary>

**The number of students has reached forty.**

`arrive` 是不及物动词，<b>没有被动语态</b>，不能说 `be arrived`。

改用及物动词 `reach`：`has reached`（且 `the number of` → 单数 `has`）。
</details>

---

### R-37 · 现在完成不是「已经」的同义词

**自测**：判断下面三句该用什么时态，各改一处错误。

1. I <u>have met</u> an old friend on the street last Monday.
2. My father <u>has left</u> for work at seven every morning.
3. Last summer I <u>have gone</u> to a small town in Yunnan.

<details><summary>答案</summary>

1. **met**（last Monday 是明确过去时间，现在完成不能跟）
2. **leaves**（every morning 是习惯 → 一般现在，三单 -s）
3. **went**（Last summer 同上）

**规则：现在完成只用在两种场合——① 没有明确过去时间；② 强调影响到现在。**
句子里只要出现 `yesterday / last week / in 2010 / just now` 这类**明确的过去时间点**，一律一般过去。

判断顺序：**先圈时间状语，再选时态。** 不圈就选，会一律掉进现在完成。
</details>

---

### R-38 · 时态呼应：will 要后退成 would

**自测**：改正 `He promised that he will send me the file that evening.`

<details><summary>答案</summary>

**He promised that he would send me the file that evening.**

主句是过去（`promised`），从句的将来要后退一步：`will → would`、`can → could`、`may → might`。

**`would` 后面接动词原形**（`would send`，不是 `would sent`）。

对照：`She said she was too busy` —— be 动词你会后退；will 也要。
</details>

---

### R-39 · 谓语不许只写一半

**自测**：补全这两句的谓语。

1. When I got to the cinema, the film <u>had already</u> ______ (begin).
2. I <u>will being</u> on the plane at this time tomorrow.

<details><summary>答案</summary>

1. **had already begun**　`had` 是助动词，不能收尾，必须带过去分词。
2. **will be**　`will` 后接原形；要表进行是 `will be flying` / `will be sitting`，`be` 不能丢。

**检查法：写完谓语，从后往前读一遍，看最后一个词是不是实义动词。**
`had already` / `will being` 读起来都停在助动词或 -ing 上，这就是漏了。
</details>

---

### R-40 · 改错不是「换个更难的时态」

**自测**：下面这段有 3 处时态错，找出来。注意有一处**本来就对**，不要改。

`Last summer I go to Yunnan. I met an old man who sold tea. He told me that he lives there for forty years.`

<details><summary>答案</summary>

**两处错**（原题数错了，实际只有两处需要改——这正是要点）：

1. `go` → **went**
2. `lives` → **had lived**
3. `who sold tea` **不需要改**，它是对的

**改错的两步顺序：**
1. 先判断这一句的时间锚点是什么、该用什么时态；
2. 再决定改不改。

**跳过第一步直接换时态，就会出现「sold → sales」「waited → had waited」这类把对的改错、把简单错改成更复杂错。**
</details>

---

## 五、已修复（连续答对 4 次后移入）

| ID | 错因 | 修复日期 |
|---|---|---|
| — | 暂无 | — |

---

## 六、新增规则

**每次解析报告出来后，AI 必须把其中「新出现的错因」登记到这里，并设到期日为次日。**

否则这份清单会停在 10 条，而实际错误还在增加。

### 2026-12-14 卷 3 后的两条新规则

**规则一：自查不许用勾选框，必须写出实词。**

卷 2 的「勾了查过主语单复数」在 10 道题里命中 0 次；卷 3 改成必须写出「这句话的谓语是 ___」，5/5 与实际谓语一致。
**结论：能被一键点掉的检查等于没检查。以后所有卷的自查项都必须是填写，不是勾选。**

**规则二：动笔前先确认题目内容，再确认谓语。**

卷 3 第 15 题题目是「两支笔和一本笔记本」，写成了卷 2 的「书和两支笔」——直接搬旧答案。
这类错误自查查不出来（因为自报的谓语和写出的谓语是一致错的）。
**顺序必须是：读题 → 定主语 → 定谓语 → 自查。跳过第一步，后面全废。**

---

## 2026-12-17 新增（X-补丁/谓语形式 卷 1）

| R-ID | 错因 | 证据 | 状态 |
|---|---|---|---|
| R-41 | **过去完成缺失**（该用 had done 时用一般过去/现在完成） | 填空 01、改写 13、翻译 17、段落 ①③ | 未修复 |
| R-42 | **不规则动词过去分词形式错**（see/hold/build） | 填空 06、09 | 未修复 |
| R-43 | **被动缺 be 或缺 been**（`has built`／`has not published`） | 填空 07、翻译 18 | **已并入 R-33**（同根因，不重复排程） |
| R-44 | **改写时擅自改时态**（will→would、has broken→was broken） | 改写 11、12 | 未修复 |
| R-45 | 段落改错把「明确过去」改成现在完成 | 段落 ① | 未修复 |
