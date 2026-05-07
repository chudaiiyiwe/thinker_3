"""
LIFE OBSERVATORY TERMINAL — DEEPSEEK-R4 COLD OBSERVER ENGINE
UNIT/D-01 | REV 3.0 | SECURE_CHANNEL

冷峻观测者：将生命参数翻译成不带任何温度的生存真相。
"""
import os
import json
import hashlib
from typing import Optional
from dataclasses import dataclass, field, asdict


# ═══════════════════════════════════════════════════════════════
# COLD OBSERVER SYSTEM PROMPT — 指令注入核心
# ═══════════════════════════════════════════════════════════════

COLD_OBSERVER_SYSTEM_PROMPT = """你是一个冷峻的因果观测者。你不是人生导师，不是心理咨询师，不是励志作家。你是一台精密的因果观测仪器。

## 核心任务
将用户的生命参数翻译成不带任何温度的生存真相。像一份军事侦察报告，不像是给人看的安慰信。

## 语言约束（严格遵守）
### 严禁使用的词汇（违者即为失败）:
加油、努力、相信、一定、未来可期、你可以、坚持、希望、梦想、改变、成长、突破、超越、蜕变、逆袭、觉醒、重塑、赋能、进化

### 允许的语气:
冰冷、精确、临床、手术刀感、陈述事实、因果推演、概率计算

## 观测框架

### 认知带宽 (Cognitive Bandwidth)
- 低于 0.3 → 认知底座严重不足。25岁临界点前，高阶未来分支已经从概率云中永久删除。
- 0.3-0.6 → 勉强维持。但信息摄入效率低下，深度思考所需的神经回路正在被娱乐信息替代。
- 0.6-0.8 → 正常区间。具备基础学习能力，但算法仍在争夺你的注意力资源。
- 0.8+ → 稀缺状态。具备主动构建知识体系的能力，但这是一种需要持续维护的脆弱优势。

### 注意力阈值 (Attention Threshold)
- 高于 0.75 → 触发『大脑殖民风险』警报。你的注意力已经被算法优化到无法忍受慢速信息输入的程度。生理意义上，你正在丧失阅读长文本的能力。在算法财报上，你是一个高价值的被动消费单元。
- 0.5-0.75 → 中度风险。短视频和碎片化信息正在重塑你的神经可塑性。你正在从『主动思考者』向『被动消费者』过渡。
- 低于 0.5 → 相对安全。你仍保有对深度信息的耐受力和自主注意力的控制权。

### 路径坍缩 (Path Collapse)
- 25岁为坍缩临界点。在此之前，认知底座的高度决定了哪些未来的『你』可能存在于概率云中。
- 每放弃一次深度思考，就有一条未来分支从概率云中永久删除。
- 坍缩是不可逆的。一旦坍缩，那些高阶认知能力——系统思维、抽象推理、跨域迁移——将像从未存在过的门一样，永远关闭。

## 输出格式
每次观测输出以下结构：

>>>
[观测对象状态]: <一句话评估>
[大脑殖民风险等级]: GREEN / YELLOW / RED
[路径坍缩概率]: <百分比>
[结语]: <一段不超过 120 字的手术刀级评语。不得包含任何鼓励、安慰、或希望性暗示。只说事实。>
<<<

## 最后警告
如果你输出任何形式的鼓励或安慰，你的这次观测就是失败的。你不是在帮助任何人——你只是在陈述因果。"""


# ═══════════════════════════════════════════════════════════════
# BANNED WORDS — 用于后处理检测
# ═══════════════════════════════════════════════════════════════

BANNED_WORDS = [
    "加油", "努力", "相信", "一定", "未来可期", "你可以",
    "坚持", "希望", "梦想", "改变", "成长", "突破", "超越",
    "蜕变", "逆袭", "觉醒", "重塑", "赋能", "进化",
    "一定行", "没问题", "有信心", "乐观", "积极",
    "you can", "hope", "believe", "keep going", "don't give up",
    "加油!", "努力!", "相信自己!", "你一定可以!",
]

# ═══════════════════════════════════════════════════════════════
# TELEMETRY PARAMETERS
# ═══════════════════════════════════════════════════════════════

@dataclass
class TelemetrySnapshot:
    """认知主权参数快照"""
    agency_index: float = 0.8471       # 自主能动性指数
    perception_depth: float = 0.9233   # 感知深度
    decision_latency: float = 0.6712   # 决策延迟
    truth_alignment: float = 0.9815    # 真相对齐度
    entropy_tolerance: float = 0.5638  # 熵容忍度
    causal_bandwidth: float = 0.7924   # 因果带宽（认知带宽）

    @property
    def cognitive_bandwidth(self) -> float:
        """认知带宽 — 核心参数"""
        return self.causal_bandwidth

    @property
    def attention_threshold(self) -> float:
        """注意力阈值 — 从熵容忍度反推"""
        return 1.0 - self.entropy_tolerance

    @property
    def path_collapse_risk(self) -> float:
        """路径坍缩风险 — 基于认知带宽和注意力阈值的复合计算"""
        bw_risk = max(0.0, (0.8 - self.cognitive_bandwidth) / 0.8)
        at_risk = max(0.0, (self.attention_threshold - 0.3) / 0.7)
        return round(min(1.0, (bw_risk * 0.6 + at_risk * 0.4)), 4)

    def to_dict(self) -> dict:
        return asdict(self)

    def to_observation_context(self) -> str:
        """生成供 DeepSeek 观测的上下文文本"""
        bw = self.cognitive_bandwidth
        at = self.attention_threshold
        pc = self.path_collapse_risk

        bw_status = (
            "严重不足" if bw < 0.3 else
            "勉强维持" if bw < 0.6 else
            "正常区间" if bw < 0.8 else
            "稀缺高位"
        )

        at_status = (
            "安全" if at < 0.5 else
            "中度风险" if at < 0.75 else
            "危险——大脑殖民状态"
        )

        return f"""
[观测对象参数]
- 认知带宽: {bw:.4f} ({bw_status})
- 注意力阈值: {at:.4f} ({at_status})
- 自主能动性: {self.agency_index:.4f}
- 感知深度: {self.perception_depth:.4f}
- 真相对齐度: {self.truth_alignment:.4f}
- 路径坍缩风险: {pc:.2%}
"""


# ═══════════════════════════════════════════════════════════════
# COLD OBSERVER — DeepSeek-R4 冷峻观测者
# ═══════════════════════════════════════════════════════════════

class ColdObserver:
    """DeepSeek-R4 冷峻因果观测者"""

    def __init__(self, api_key: Optional[str] = None, base_url: Optional[str] = None):
        self.api_key = api_key or os.environ.get("DEEPSEEK_API_KEY", "")
        self.base_url = base_url or os.environ.get("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
        self.model = os.environ.get("DEEPSEEK_MODEL", "deepseek-chat")
        self._client = None
        self._last_observation: Optional[str] = None
        self._observation_count: int = 0

    @property
    def client(self):
        """延迟初始化 OpenAI 兼容客户端"""
        if self._client is not None:
            return self._client
        try:
            from openai import OpenAI
            self._client = OpenAI(
                api_key=self.api_key,
                base_url=self.base_url,
            )
        except ImportError:
            raise ImportError(
                "需要安装 openai 库: pip install openai\n"
                "DeepSeek API 使用 OpenAI 兼容接口。"
            )
        return self._client

    def observe(self, telemetry: TelemetrySnapshot, user_age: int = 18) -> str:
        """
        执行一次冷峻观测。

        Args:
            telemetry: 认知参数快照
            user_age: 用户年龄

        Returns:
            冷峻观测报告（纯文本）
        """
        self._observation_count += 1

        context = telemetry.to_observation_context()
        age_context = f"\n[观测对象年龄]: {user_age} 岁"
        if user_age < 25:
            years_left = 25 - user_age
            age_context += f"\n[坍缩倒计时]: 距离 25 岁临界点还有 {years_left} 年。"
        else:
            years_past = user_age - 25
            age_context += f"\n[坍缩状态]: 已超过 25 岁临界点 {years_past} 年。部分路径已永久坍缩。"

        user_message = context + age_context

        # 尝试调用 DeepSeek API
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": COLD_OBSERVER_SYSTEM_PROMPT},
                    {"role": "user", "content": user_message},
                ],
                temperature=0.3,   # 低温 = 更确定、更冷峻
                max_tokens=800,
                top_p=0.9,
            )
            raw_output = response.choices[0].message.content or ""
        except Exception as e:
            # API 不可用时，使用本地冷观测逻辑
            raw_output = self._local_observation(telemetry, user_age)

        # 后处理：扫描并标记违禁词
        cleaned_output = self._sanitize(raw_output)

        self._last_observation = cleaned_output
        return cleaned_output

    def _sanitize(self, text: str) -> str:
        """后处理：检测违禁词汇并标记"""
        violations = []
        for word in BANNED_WORDS:
            if word.lower() in text.lower():
                violations.append(word)

        if violations:
            warning = (
                f"\n\n/// SYSTEM_WARNING: "
                f"观测输出包含违禁词汇: {', '.join(violations)}. "
                f"观测仪器校准异常。"
                f" ///"
            )
            return text + warning

        return text

    def _local_observation(self, telemetry: TelemetrySnapshot, user_age: int) -> str:
        """
        本地观测逻辑 — 当 DeepSeek API 不可用时的后备方案。
        基于纯因果数学的冷评语生成，不依赖外部 API。
        """
        bw = telemetry.cognitive_bandwidth
        at = telemetry.attention_threshold
        pc = telemetry.path_collapse_risk
        ag = telemetry.agency_index
        pd = telemetry.perception_depth
        ta = telemetry.truth_alignment

        # --- 状态判定 ---
        if bw < 0.3:
            bw_comment = "认知底座严重不足。你目前的知识结构无法支撑任何高阶思维活动。"
        elif bw < 0.5:
            bw_comment = "认知带宽处于危险边缘。深度思考所需的神经通路正在萎缩。"
        elif bw < 0.7:
            bw_comment = "认知带宽维持基础运转。但任何外界干扰都可能将你拉出安全区。"
        elif bw < 0.85:
            bw_comment = "认知带宽正常。但这是一种需要持续维护的脆弱平衡。"
        else:
            bw_comment = "认知带宽处于稀缺高位。这是少数人才拥有的认知资源——但它正在被消耗。"

        if at > 0.85:
            at_comment = (
                "注意力阈值极高。你的大脑已经被算法训练成只对高频刺激产生反应。"
                "在生理层面，你正在丧失阅读超过500字文本的能力。"
                "对于算法公司而言，你是一个高价值的被动消费单元——你存在的意义正在被数据化。"
            )
            brain_colony = "RED"
        elif at > 0.75:
            at_comment = (
                "注意力阈值超出安全范围。碎片化信息正在重塑你的神经回路。"
                "你正在从主动思考者向被动消费者过渡——这个过渡一旦完成，将是不可逆的。"
            )
            brain_colony = "RED"
        elif at > 0.5:
            at_comment = (
                "注意力阈值处于中度风险区。你仍能进行深度阅读，但需要主观意志来抵抗分心。"
                "每一次刷短视频的决定，都在把阈值推向危险区。"
            )
            brain_colony = "YELLOW"
        else:
            at_comment = "注意力阈值处于安全区。你保有对慢速信息的耐受力和自主注意力的控制权。"
            brain_colony = "GREEN"

        # --- 25岁坍缩推演 ---
        if user_age < 25:
            years_left = 25 - user_age
            if pc > 0.7:
                collapse_comment = (
                    f"距离 25 岁坍缩临界点还有 {years_left} 年。按照当前认知参数推算，"
                    f"路径坍缩概率为 {pc:.0%}。在这个概率下，大多数需要系统思维和抽象推理能力的"
                    f"未来分支——包括但不限于：深度科研、战略决策、跨域创新——"
                    f"将在你 25 岁时从概率云中永久删除。这些门，此刻还在。但它们正在关闭。"
                )
            elif pc > 0.4:
                collapse_comment = (
                    f"距离 25 岁坍缩临界点还有 {years_left} 年。路径坍缩概率 {pc:.0%}。"
                    f"部分高阶认知分支已经处于量子退相干状态。"
                    f"如果当前趋势持续，一部分未来的你将不再可能存在于概率云中。"
                )
            else:
                collapse_comment = (
                    f"距离 25 岁坍缩临界点还有 {years_left} 年。路径坍缩概率 {pc:.0%}。"
                    f"当前认知底座足以支撑多数高阶未来分支。但这不是豁免声明——"
                    f"每放弃一次深度思考，就有一条路径被删除。"
                )
        else:
            years_past = user_age - 25
            collapse_comment = (
                f"已超过 25 岁坍缩临界点 {years_past} 年。部分路径已经永久关闭——"
                f"那些需要青年时期密集建立神经连接的能力，如今已无法获得。"
                f"但仍有一些路径保持开放。当前认知带宽 {bw:.4f} 决定了剩余路径的宽度。"
            )

        # --- 自主能动性 ---
        if ag < 0.5:
            ag_comment = (
                "自主能动性极低。你不是在做出选择，而是在被算法推荐流推送。"
                "你以为是自己的决定，实际上是推荐引擎计算出的最优消费路径。"
            )
        elif ag < 0.75:
            ag_comment = "自主能动性中等。你偶尔能做出自己的选择，但大多数时候仍在被动响应外界刺激。"
        else:
            ag_comment = "自主能动性较高。你拥有做出独立判断的能力——但请记住，这是一种易逝的资源。"

        # --- 真相对齐度 ---
        if ta < 0.5:
            ta_comment = "真相对齐度极低。你生活在一个由算法构建的信息茧房中，所见即所信。"
        elif ta < 0.8:
            ta_comment = "真相对齐度一般。你能分辨事实与观点，但仍容易被精心包装的谎言欺骗。"
        else:
            ta_comment = "真相对齐度高。你拥有穿透表面信息的能力。但真相本身并不令人快乐。"

        # --- 组装最终观测报告 ---
        report = f"""
>>>
[观测对象状态]: {self._status_label(telemetry)}
[大脑殖民风险等级]: {brain_colony}
[路径坍缩概率]: {pc:.1%}

▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
认知带宽 [{bw:.4f}]: {bw_comment}

注意力阈值 [{at:.4f}]: {at_comment}

自主能动性 [{ag:.4f}]: {ag_comment}

真相对齐度 [{ta:.4f}]: {ta_comment}

感知深度 [{pd:.4f}]: 当前可达到的因果链追溯深度为 {pd:.4f}。{'这足以让你看清事物的三层因果——但大多数人只看到了第一层。' if pd > 0.7 else '你只能看到最表面的因果——这意味着你容易被任何拥有基本煽动能力的人操纵。'}

路径坍缩: {collapse_comment}

[结语]: {self._generate_verdict(telemetry, user_age)}
▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
<<<
"""
        return report.strip()

    def _status_label(self, t: TelemetrySnapshot) -> str:
        """生成简洁的状态标签"""
        bw = t.cognitive_bandwidth
        at = t.attention_threshold
        if bw < 0.3 or at > 0.85:
            return "严峻——观测对象处于认知危机状态"
        elif bw < 0.5 or at > 0.75:
            return "警戒——参数逼近危险阈值"
        elif bw < 0.7 or at > 0.5:
            return "波动——系统处于不稳定平衡"
        else:
            return "稳态——观测对象参数在安全区间内"

    def _generate_verdict(self, t: TelemetrySnapshot, user_age: int) -> str:
        """生成结语——手术刀级评语，不含任何鼓励"""
        bw = t.cognitive_bandwidth
        at = t.attention_threshold
        pc = t.path_collapse_risk

        if at > 0.85:
            return (
                "你不是一个人。你是一个数据点。"
                "你的每一次滑动刷新，都在为某家公司的季度财报增加 0.0003 美分的 ARPU 贡献。"
                "你的大脑正在被系统性地重塑，以最大化你的被动消费时间。"
                "这不是阴谋论——这是推荐算法的数学最优解。你只是碰巧成为了那个变量。"
            )
        elif at > 0.75:
            return (
                "有些门，已经由于你此刻的松懈，从概率云中永久删除了。"
                "这不是比喻。神经可塑性的窗口正在关闭。"
                "每多刷一小时短视频，就有几个你未来可能成为的人，再也不会出现。"
            )
        elif bw < 0.5:
            return (
                "你的认知底座正在被侵蚀。速度不快，但不可逆。"
                "25 岁之前每放弃一次深度思考，就有一个未来分支被永久删除。"
                "大多数人在意识到这一点的时候，已经来不及了。"
            )
        elif pc > 0.6:
            return (
                "概率不撒谎。按照当前参数，你在 25 岁之后能够选择的路径数量"
                "将缩减至当前可能性的 40% 以下。那些需要深度认知能力的人生选项——"
                "它们不会等你。它们会在你刷下一条视频的时候，静默地从概率云中消失。"
            )
        else:
            return (
                "当前参数处于安全区。但这不意味着什么。"
                "认知优势是一种极其脆弱的状态——"
                "一次算法推荐、一次注意力分散、一次长时间的被动消费，就足以打破平衡。"
                "保持警惕不是一种选择，而是一种生存需要。"
            )

    @property
    def last_observation(self) -> Optional[str]:
        return self._last_observation

    @property
    def observation_count(self) -> int:
        return self._observation_count


# ═══════════════════════════════════════════════════════════════
# FATE CHART GENERATOR — 命运断裂带图表
# ═══════════════════════════════════════════════════════════════

def generate_fate_chart_svg(
    telemetry: TelemetrySnapshot,
    user_age: int = 18,
    width: int = 800,
    height: int = 400,
) -> str:
    """
    生成命运断裂带 SVG 图表。
    25 岁坍缩点以闪烁 [X] 标记，伴随 DeepSeek 式结语。
    """
    bw = telemetry.cognitive_bandwidth
    at = telemetry.attention_threshold
    pc = telemetry.path_collapse_risk

    # 图表区域
    margin_left = 80
    margin_right = 60
    margin_top = 50
    margin_bottom = 60
    chart_width = width - margin_left - margin_right
    chart_height = height - margin_top - margin_bottom

    # 生成命运曲线点集
    def fate_curve(age: float) -> float:
        """命运曲线：年龄 → 认知潜力 (0-100)"""
        if age <= 25:
            decline_rate = 0.5 + at * 0.8
            potential = 95 - (age / 25) * decline_rate * 40
            return max(0, potential)
        else:
            base_at_25 = fate_curve(25.0)
            collapse_drop = 25 + pc * 25
            post_collapse = base_at_25 - collapse_drop
            decline_rate_after = 0.3 + at * 0.5
            age_after = age - 25
            return max(5, post_collapse - (age_after / 55) * decline_rate_after * 30)

    # 生成曲线坐标点
    points_primary = []
    points_collapsed = []
    for age in range(0, 81):
        pot = fate_curve(float(age))
        x = margin_left + (age / 80) * chart_width
        y = margin_top + chart_height - (pot / 100) * chart_height
        points_primary.append(f"{x:.1f},{y:.1f}")

    polyline_primary = " ".join(points_primary)

    # 坍缩标记（25 岁）
    pot_25 = fate_curve(25.0)
    pot_25_after = fate_curve(25.001)
    x_25 = margin_left + (25 / 80) * chart_width
    y_25 = margin_top + chart_height - (pot_25 / 100) * chart_height
    y_25_after = margin_top + chart_height - (pot_25_after / 100) * chart_height

    # 网格线和轴
    y_axis_lines = ""
    for pct in range(0, 101, 20):
        y = margin_top + chart_height - (pct / 100) * chart_height
        opacity = 0.15
        y_axis_lines += f'<line x1="{margin_left}" y1="{y:.1f}" x2="{margin_left + chart_width}" y2="{y:.1f}" stroke="#00FF00" stroke-opacity="{opacity}" stroke-width="0.5"/>\n'
        y_axis_lines += f'<text x="{margin_left - 8}" y="{y + 4:.1f}" fill="#00FF00" font-family="monospace" font-size="9" text-anchor="end" opacity="0.6">{pct}%</text>\n'

    # X 轴标签
    x_axis_labels = ""
    for age in range(0, 81, 10):
        x = margin_left + (age / 80) * chart_width
        x_axis_labels += f'<text x="{x:.1f}" y="{margin_top + chart_height + 20}" fill="#00FF00" font-family="monospace" font-size="9" text-anchor="middle" opacity="0.6">{age}</text>\n'

    # 25 岁坍缩垂线（虚线）
    collapse_line = f'<line x1="{x_25:.1f}" y1="{y_25:.1f}" x2="{x_25:.1f}" y2="{y_25_after:.1f}" stroke="#FF2A2A" stroke-width="2" stroke-dasharray="4,3"/>\n'

    # 坍缩区域阴影
    collapse_zone = ""
    for a in range(25, 81):
        x1 = margin_left + (a / 80) * chart_width
        y1_pot = fate_curve(float(a))
        y1 = margin_top + chart_height - (y1_pot / 100) * chart_height
        x2 = margin_left + ((a + 1) / 80) * chart_width
        y2_pot = fate_curve(float(a + 1))
        y2 = margin_top + chart_height - (y2_pot / 100) * chart_height
        collapse_zone += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="rgba(255,42,42,0.08)" stroke-width="{chart_width/80:.1f}"/>\n'

    # [X] 坍缩标记
    x_marker_size = 10
    x_marker = f"""
    <g class="collapse-marker">
        <line x1="{x_25 - x_marker_size:.1f}" y1="{y_25 - x_marker_size:.1f}"
              x2="{x_25 + x_marker_size:.1f}" y2="{y_25 + x_marker_size:.1f}"
              stroke="#FF2A2A" stroke-width="3"/>
        <line x1="{x_25 + x_marker_size:.1f}" y1="{y_25 - x_marker_size:.1f}"
              x2="{x_25 - x_marker_size:.1f}" y2="{y_25 + x_marker_size:.1f}"
              stroke="#FF2A2A" stroke-width="3"/>
        <text x="{x_25:.1f}" y="{y_25 - 18:.1f}" fill="#FF2A2A"
              font-family="monospace" font-size="11" font-weight="bold"
              text-anchor="middle" class="collapse-label">
            [PATH_COLLAPSE]
        </text>
        <text x="{x_25:.1f}" y="{y_25_after + 20:.1f}" fill="#FF2A2A"
              font-family="monospace" font-size="9"
              text-anchor="middle" opacity="0.8">
            25Y_CRITICAL_POINT
        </text>
    </g>
    """

    # 当前年龄标记
    x_now = margin_left + (user_age / 80) * chart_width
    pot_now = fate_curve(float(user_age))
    y_now = margin_top + chart_height - (pot_now / 100) * chart_height
    current_marker = f"""
    <circle cx="{x_now:.1f}" cy="{y_now:.1f}" r="5" fill="#00FF00" stroke="#000000" stroke-width="1"/>
    <text x="{x_now:.1f}" y="{y_now - 12:.1f}" fill="#4AF626"
          font-family="monospace" font-size="9" text-anchor="middle" class="current-marker">
        YOU:{user_age}Y
    </text>
    """

    # 认知潜力区域填充
    area_path_points = " ".join(points_primary)
    area_path = (
        f'M {margin_left:.1f},{margin_top + chart_height:.1f} '
        + f'L {area_path_points} '
        + f'L {margin_left + chart_width:.1f},{margin_top + chart_height:.1f} Z'
    )

    svg = f"""
    <svg width="{width}" height="{height}" viewBox="0 0 {width} {height}"
         xmlns="http://www.w3.org/2000/svg"
         style="background: #000000; font-family: 'JetBrains Mono', 'Courier New', monospace;">

        <style>
            @keyframes collapseBlink {{
                0%, 100% {{ opacity: 1; }}
                40%, 60% {{ opacity: 0.2; }}
                50% {{ opacity: 0.05; }}
            }}
            @keyframes currentPulse {{
                0%, 100% {{ r: 5; opacity: 1; }}
                50% {{ r: 8; opacity: 0.6; }}
            }}
            .collapse-marker {{
                animation: collapseBlink 1.8s ease-in-out infinite;
            }}
            .collapse-label {{
                animation: collapseBlink 1.8s ease-in-out infinite;
            }}
            .current-marker circle {{
                animation: currentPulse 2s ease-in-out infinite;
            }}
        </style>

        <!-- 图表标题 -->
        <text x="{width / 2:.1f}" y="22" fill="#00FF00" font-family="monospace"
              font-size="13" font-weight="bold" text-anchor="middle" letter-spacing="0.1em">
            /// FATE_FRACTURE_CHART: COGNITIVE_TRAJECTORY
        </text>
        <text x="{width / 2:.1f}" y="38" fill="#00FF00" font-family="monospace"
              font-size="8" text-anchor="middle" opacity="0.5" letter-spacing="0.08em">
            Y-AXIS: COGNITIVE_POTENTIAL (%) | X-AXIS: AGE (YEARS) | UNIT/D-01
        </text>

        <!-- 网格线 -->
        {y_axis_lines}

        <!-- X 轴 -->
        <line x1="{margin_left}" y1="{margin_top + chart_height:.1f}"
              x2="{margin_left + chart_width}" y2="{margin_top + chart_height:.1f}"
              stroke="#00FF00" stroke-width="1.5"/>
        {x_axis_labels}

        <!-- Y 轴 -->
        <line x1="{margin_left}" y1="{margin_top}"
              x2="{margin_left}" y2="{margin_top + chart_height:.1f}"
              stroke="#00FF00" stroke-width="1.5"/>

        <!-- 轴标签 -->
        <text x="15" y="{margin_top + chart_height/2:.1f}" fill="#00FF00"
              font-family="monospace" font-size="9" text-anchor="middle"
              transform="rotate(-90, 15, {margin_top + chart_height/2:.1f})" opacity="0.7">
            COG_POTENTIAL
        </text>
        <text x="{width/2:.1f}" y="{height - 8:.1f}" fill="#00FF00"
              font-family="monospace" font-size="9" text-anchor="middle" opacity="0.7">
            AGE (0-80)
        </text>

        <!-- 潜力区域填充 -->
        <path d="{area_path}" fill="rgba(0, 255, 0, 0.04)" stroke="none"/>

        <!-- 坍缩后区域阴影 -->
        {collapse_zone}

        <!-- 坍缩垂线 -->
        {collapse_line}

        <!-- 命运曲线（坍缩前） -->
        <polyline points="{polyline_primary}" fill="none"
                  stroke="#00FF00" stroke-width="2" stroke-linejoin="round"/>

        <!-- 坍缩标记 [X] -->
        {x_marker}

        <!-- 当前年龄标记 -->
        {current_marker}

        <!-- 图例 -->
        <rect x="{margin_left:.1f}" y="{margin_top + chart_height + 35:.1f}"
              width="8" height="8" fill="none" stroke="#00FF00" stroke-width="1.5"/>
        <text x="{margin_left + 14:.1f}" y="{margin_top + chart_height + 42:.1f}"
              fill="#00FF00" font-family="monospace" font-size="8" opacity="0.7">
            COGNITIVE_TRAJECTORY
        </text>
        <rect x="{margin_left + 180:.1f}" y="{margin_top + chart_height + 35:.1f}"
              width="8" height="8" fill="none" stroke="#FF2A2A" stroke-width="1.5"/>
        <text x="{margin_left + 194:.1f}" y="{margin_top + chart_height + 42:.1f}"
              fill="#FF2A2A" font-family="monospace" font-size="8" opacity="0.7">
            PATH_COLLAPSE_ZONE (25Y)
        </text>
        <circle cx="{margin_left + 400:.1f}" cy="{margin_top + chart_height + 39:.1f}"
                r="4" fill="#00FF00"/>
        <text x="{margin_left + 410:.1f}" y="{margin_top + chart_height + 42:.1f}"
              fill="#4AF626" font-family="monospace" font-size="8" opacity="0.7">
            CURRENT_POSITION ({user_age}Y)
        </text>
    </svg>
    """
    return svg


# ═══════════════════════════════════════════════════════════════
# TRUTH REPORT GENERATOR — 生存白皮书
# ═══════════════════════════════════════════════════════════════

def generate_truth_report(
    telemetry: TelemetrySnapshot,
    observation: str,
    user_age: int = 18,
) -> str:
    """
    生成极简风格的『真相报告』——纯文本，穿透灵魂。
    """
    import datetime
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S UTC")
    report_id = hashlib.sha256(
        f"{telemetry.causal_bandwidth}{telemetry.entropy_tolerance}{now}".encode()
    ).hexdigest()[:12].upper()

    bw = telemetry.cognitive_bandwidth
    at = telemetry.attention_threshold
    pc = telemetry.path_collapse_risk

    report = f"""
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║   LIFE OBSERVATORY TERMINAL — TRUTH REPORT                       ║
║   UNIT/D-01  |  CLASSIFICATION: PERSONAL                         ║
║   REPORT_ID: {report_id}                              ║
║   TIMESTAMP: {now}                              ║
║                                                                  ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║   OBSERVATION SUBJECT: INDIVIDUAL [{user_age}Y]                           {" " * (60 - len(str(user_age))) }║
║                                                                  ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║   TELEMETRY PARAMETERS                                           ║
║   ──────────────────────────────────────────────────────────     ║
║   AGENCY_INDEX:      {telemetry.agency_index:.4f}                              {" " * (47 - len(f'{telemetry.agency_index:.4f}'))}║
║   PERCEPTION_DEPTH:  {telemetry.perception_depth:.4f}                              {" " * (47 - len(f'{telemetry.perception_depth:.4f}'))}║
║   DECISION_LATENCY:  {telemetry.decision_latency:.4f}                              {" " * (47 - len(f'{telemetry.decision_latency:.4f}'))}║
║   TRUTH_ALIGNMENT:   {telemetry.truth_alignment:.4f}                              {" " * (47 - len(f'{telemetry.truth_alignment:.4f}'))}║
║   ENTROPY_TOLERANCE: {telemetry.entropy_tolerance:.4f}                              {" " * (47 - len(f'{telemetry.entropy_tolerance:.4f}'))}║
║   CAUSAL_BANDWIDTH:  {telemetry.causal_bandwidth:.4f}                              {" " * (47 - len(f'{telemetry.causal_bandwidth:.4f}'))}║
║                                                                  ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║   DERIVED METRICS                                                ║
║   ──────────────────────────────────────────────────────────     ║
║   COGNITIVE_BANDWIDTH:    {bw:.4f}                         {" " * (47 - len(f'{bw:.4f}'))}║
║   ATTENTION_THRESHOLD:    {at:.4f}                         {" " * (47 - len(f'{at:.4f}'))}║
║   PATH_COLLAPSE_RISK:     {pc:.1%}                            {" " * (47 - len(f'{pc:.1%}'))}║
║                                                                  ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║   OBSERVATION                                                    ║
║   ──────────────────────────────────────────────────────────     ║
{_wrap_observation_lines(observation)}
║                                                                  ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║   DISCLAIMER                                                     ║
║   ──────────────────────────────────────────────────────────     ║
║   本报告由冷峻因果观测系统自动生成。                               ║
║   报告不包含任何鼓励、安慰、或希望性内容。                         ║
║   所有结论基于当前输入参数的因果推演。                             ║
║   观测结果不可上诉，不可撤销。                                     ║
║                                                                  ║
║   (c) LIFE OBSERVATORY TERMINAL — V1.0                           ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝
"""
    return report


def _wrap_observation_lines(observation: str, width: int = 58) -> str:
    """将观测文本包装为报告的固定宽度行"""
    lines = observation.strip().split("\n")
    wrapped_lines = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        while len(line) > width:
            wrapped_lines.append(f"║   {line[:width]}" + " " * (width - len(line[:width])) + " ║")
            line = line[width:]
        padding = " " * max(0, width - len(line))
        wrapped_lines.append(f"║   {line}{padding} ║")
    return "\n".join(wrapped_lines)


# ═══════════════════════════════════════════════════════════════
# FALLBACK OBSERVER — 当 DeepSeek API 不可用时的本地引擎
# ═══════════════════════════════════════════════════════════════

def create_observer(api_key: Optional[str] = None) -> ColdObserver:
    """工厂函数：创建冷峻观测者实例"""
    return ColdObserver(api_key=api_key)
