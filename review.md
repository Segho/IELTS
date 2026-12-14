# 复现清单

> 这个文件解决一个漏洞：**做错的题如果不再出现，两周后就忘了。**
> 规则：每次开始新内容前，先做 5 道**到期**的复现题。不做完，不开新卷。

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

1. 看「待复现」表，找**到期日 ≤ 今天**的条目
2. 一次取 **5 条**
3. 按「自测方式」做，**先不展开答案**
4. 做完展开 `<details>` 自查
5. 把答错条目的「连续正确」清零，答对的 +1，重算下次日期
6. 需要我判，就把这 5 题答案发我

**每次只做 5 条，不要一次清空。** 5 条大约 8 分钟。

---

## 三、待复现

| ID | 到期日 | 连对 | 错因 | 模块 |
|---|---|---|---|---|
| R-01 | 2026-12-15 | 0 | 系动词误判为主谓宾补 | P1 |
| R-02 | 2026-12-15 | 0 | `than` 前没有比较级 | P1 |
| R-03 | 2026-12-15 | 0 | `neither…nor` 后加否定（否定叠加） | P1 |
| R-04 | 2026-12-15 | 0 | 代词格：主语位用宾格 | P1 |
| R-05 | 2026-12-15 | 0 | 词义边界：`commit` ≠ 提交 | P1 |
| R-06 | 2026-12-15 | 0 | 句首未大写、句末缺句号 | P1 |
| R-07 | 2026-12-15 | 0 | `having` 后误用动词原形 | P7 预练 |
| R-08 | 2026-12-15 | 0 | 非谓语否定写成 `doesn't` | P7 预练 |
| R-09 | 2026-12-15 | 0 | 非谓语主动/被动判断错 | P7 预练 |
| R-10 | 2026-12-15 | 0 | 一句两谓语（非谓语位置填了谓语） | P7 预练 |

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

## 五、已修复（连续答对 4 次后移入）

| ID | 错因 | 修复日期 |
|---|---|---|
| — | 暂无 | — |

---

## 六、新增规则

**每次解析报告出来后，AI 必须把其中「新出现的错因」登记到这里，并设到期日为次日。**

否则这份清单会停在 10 条，而实际错误还在增加。
