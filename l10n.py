# -*- coding: utf-8 -*-
"""Chinese (Simplified) and Arabic (MSA) strings for the GitHub profile (owner's request 2026-12-02).

Keyed by the English string used in build.py / stats.py / posts.py, so `tr(lang, en, ru)` can
pick the right one. zh/ar pages reuse the English site links and the English blog feed (the
site has no zh/ar articles). Arabic is rendered right-to-left (README.ar.md wraps the body in
<div dir="rtl">).
"""

LANGS = ("en", "ru", "zh", "ar")
FILES = {"en": "README.md", "ru": "README.ru.md", "zh": "README.zh.md", "ar": "README.ar.md"}
NAMES = {"en": "English", "ru": "Русский", "zh": "中文", "ar": "العربية"}


def switch(lang):
    return " · ".join(f"<b>{NAMES[l]}</b>" if l == lang else f'<a href="{FILES[l]}">{NAMES[l]}</a>' for l in LANGS)


def site_lang(lang):
    """Language of the ilia.ae pages a zh/ar reader is sent to."""
    return "ru" if lang == "ru" else "en"


TR = {
    "zh": {
        # section titles, notes
        "Products": "产品",
        "GitHub stats": "GitHub 统计",
        "show all ▾": "展开全部 ▾",
        "All articles": "全部文章",
        "updated daily from the site RSS": "每天根据网站 RSS 自动更新，文章为英文",
        "Badges link to my article on the topic when I have one, otherwise the project page.":
            "徽章链接到我关于该主题的文章（如有），否则链接到项目页面。",
        "GitHub stats: contributions, active days, longest streak, best week, public repos, stars":
            "GitHub 统计：年度贡献、活跃天数、最长连续天数、最佳一周、公开仓库、星标",
        "All projects on the site": "网站上的全部项目",
        # stack groups
        "Languages": "编程语言",
        "Cloud": "云平台",
        "Infrastructure as code": "基础设施即代码",
        "CI & testing": "CI 与测试",
        "Network & edge": "网络与边界",
        "Security & secrets": "信息安全",
        "Forensics & DFIR": "数字取证与 DFIR",
        "Hardware keys & smartcards": "硬件密钥与智能卡",
        "Crypto & Web3": "加密货币与 Web3",
        "VoIP": "语音通信（VoIP）",
        "Messaging & brokers": "即时通讯与消息代理",
        "Mail & groupware": "邮件与协同办公",
        "Observability & data": "监控与数据",
        "Apps & web": "应用与网页",
        "Hardware, radio & IoT": "硬件、无线电与物联网",
        "AI: what I build now": "AI：我现在在做的",
        # scoreboard
        "projects": "项目",
        "users": "用户",
        "countries": "国家",
        "bare-metal hosts": "物理服务器",
        "virtual machines": "虚拟机",
        # products
        "AI voice assistant that walks every employee through business processes in real time":
            "用语音实时引导每位员工|完成业务流程的 AI 助手",
        "Independent weekly report on your development: does it work, is it moving, how fast":
            "独立的每周研发报告：|能不能用、有没有进展、|进展多快",
        "Connection audit: IP, DNS, censorship, WebRTC and DNS leaks, fingerprint, all in the browser":
            "连接审计：IP、DNS、封锁、|WebRTC 与 DNS 泄露、|浏览器指纹，|全部在浏览器中完成",
        "Private secure cloud: isolated perimeter, virtual desktops, protected comms, panic button":
            "私有安全云：隔离边界、|虚拟桌面、加密通信、|紧急按钮",
        # open source
        "Approve Vaultwarden logins from your phone, signed end to end. iOS and Android.":
            "在手机上批准 Vaultwarden 登录，|端到端签名。支持 iOS 和 Android。",
        "A macOS app that unlocks WireGuard configs with a tap of a YubiKey.":
            "macOS 应用：轻触 YubiKey 即可解锁|WireGuard 配置。",
        "Proof of source-code authorship: cryptographic timestamps anchored in Bitcoin and Base.":
            "源代码著作权证明：|锚定在 Bitcoin 和 Base 上的加密时间戳。",
        "A single-binary Fluent Bit manager for Linux log shipping, VictoriaLogs-compatible.":
            "单文件 Fluent Bit 管理器，|用于 Linux 日志采集，兼容 VictoriaLogs。",
        "An Aliro NFC access controller on ESP32-S3 and PN532, provisioned over Matter.":
            "基于 ESP32-S3 和 PN532 的 Aliro NFC|门禁控制器，通过 Matter 配置。",
        "A Home Assistant integration for the Klipsch Flexus CORE 300 soundbar.":
            "Klipsch Flexus CORE 300 条形音箱的|Home Assistant 集成。",
    },
    "ar": {
        "Products": "المنتجات",
        "GitHub stats": "إحصاءات GitHub",
        "show all ▾": "عرض الكل ▾",
        "All articles": "كل المقالات",
        "updated daily from the site RSS": "تُحدَّث يوميًا من موجز RSS للموقع، والمقالات باللغة الإنجليزية",
        "Badges link to my article on the topic when I have one, otherwise the project page.":
            "تقود كل شارة إلى مقالي عن الموضوع إن وُجد، وإلا إلى صفحة المشروع.",
        "GitHub stats: contributions, active days, longest streak, best week, public repos, stars":
            "إحصاءات GitHub: المساهمات خلال عام، أيام النشاط، أطول سلسلة، أفضل أسبوع، المستودعات العامة، النجوم",
        "All projects on the site": "كل المشاريع على الموقع",
        "Languages": "لغات البرمجة",
        "Cloud": "الحوسبة السحابية",
        "Infrastructure as code": "البنية التحتية ككود",
        "CI & testing": "CI والاختبارات",
        "Network & edge": "الشبكات والمحيط",
        "Security & secrets": "أمن المعلومات",
        "Forensics & DFIR": "التحقيق الجنائي الرقمي وDFIR",
        "Hardware keys & smartcards": "المفاتيح العتادية والبطاقات الذكية",
        "Crypto & Web3": "العملات المشفّرة وWeb3",
        "VoIP": "الاتصالات الصوتية (VoIP)",
        "Messaging & brokers": "المراسلة ووسطاء الرسائل",
        "Mail & groupware": "البريد والعمل التعاوني",
        "Observability & data": "المراقبة والبيانات",
        "Apps & web": "التطبيقات والويب",
        "Hardware, radio & IoT": "العتاد والراديو وإنترنت الأشياء",
        "AI: what I build now": "الذكاء الاصطناعي: ما أبنيه الآن",
        "projects": "مشروع",
        "users": "مستخدم",
        "countries": "دولة",
        "bare-metal hosts": "خادم فعلي",
        "virtual machines": "جهاز افتراضي",
        "AI voice assistant that walks every employee through business processes in real time":
            "مساعد صوتي بالذكاء الاصطناعي يرشد كل موظف خلال إجراءات العمل لحظة بلحظة",
        "Independent weekly report on your development: does it work, is it moving, how fast":
            "تقرير أسبوعي مستقل عن التطوير: هل يعمل، هل يتقدّم، وبأي سرعة",
        "Connection audit: IP, DNS, censorship, WebRTC and DNS leaks, fingerprint, all in the browser":
            "تدقيق الاتصال: IP وDNS والحجب وتسريبات WebRTC وDNS والبصمة، كل ذلك في المتصفح",
        "Private secure cloud: isolated perimeter, virtual desktops, protected comms, panic button":
            "سحابة خاصة آمنة: محيط معزول، أسطح مكتب افتراضية، اتصالات محمية، زر طوارئ",
        "Approve Vaultwarden logins from your phone, signed end to end. iOS and Android.":
            "الموافقة على تسجيل الدخول إلى Vaultwarden من الهاتف، بتوقيع من طرف إلى طرف. iOS وAndroid.",
        "A macOS app that unlocks WireGuard configs with a tap of a YubiKey.":
            "تطبيق macOS يفتح إعدادات WireGuard بلمسة مفتاح YubiKey.",
        "Proof of source-code authorship: cryptographic timestamps anchored in Bitcoin and Base.":
            "إثبات تأليف الشيفرة المصدرية: طوابع زمنية تشفيرية مثبّتة على Bitcoin وBase.",
        "A single-binary Fluent Bit manager for Linux log shipping, VictoriaLogs-compatible.":
            "مدير Fluent Bit في ملف تنفيذي واحد لجمع السجلات على Linux، متوافق مع VictoriaLogs.",
        "An Aliro NFC access controller on ESP32-S3 and PN532, provisioned over Matter.":
            "وحدة تحكم في الدخول Aliro عبر NFC على ESP32-S3 وPN532، تُهيّأ عبر Matter.",
        "A Home Assistant integration for the Klipsch Flexus CORE 300 soundbar.":
            "تكامل Home Assistant لمكبّر الصوت Klipsch Flexus CORE 300.",
    },
}


def tr(lang, en, ru=None):
    if lang == "en":
        return en
    if lang == "ru":
        return ru if ru is not None else en
    return TR[lang][en]  # "|" = manual line break in a card (Chinese has no spaces to wrap on); KeyError = a string is missing a translation


T = {
    "zh": dict(sub="Fractional CTO · 基础设施、安全、AI 智能体与语音通信",
               bio="曾带领 100+ 名工程师 · 6 项专利",
               scale_alt="已交付：1000+ 个项目，5 万+ 用户，38 个国家。自建机群：50+ 台物理服务器，300+ 台虚拟机。",
               typing="Fractional CTO;基础设施 · 安全 · AI;语音通信 · 硬件 · 无线电",
               blog="博客", call="预约通话",
               what="主要工作", stack="技术栈", open="我的开源项目", repo="项目", desc="简介",
               writing="最新文章"),
    "ar": dict(sub="Fractional CTO · البنية التحتية والأمن ووكلاء الذكاء الاصطناعي والاتصالات الصوتية",
               bio="قاد فرقًا تضم أكثر من 100 مهندس · 6 براءات اختراع",
               scale_alt="المنجز: أكثر من 1000 مشروع وأكثر من 50 ألف مستخدم في 38 دولة. بنية مستضافة ذاتيًا: "
                         "أكثر من 50 خادمًا فعليًا وأكثر من 300 جهاز افتراضي.",
               typing="Fractional CTO;البنية التحتية · الأمن · الذكاء الاصطناعي;الاتصالات الصوتية · العتاد · الراديو",
               blog="المدونة", call="احجز مكالمة",
               what="مجالات عملي", stack="التقنيات", open="مشاريعي مفتوحة المصدر", repo="المشروع", desc="الوصف",
               writing="أحدث المقالات"),
}

NAV = {
    "zh": ["主要工作", "技术栈", "文章", "产品", "开源项目", "统计"],
    "ar": ["مجالات عملي", "التقنيات", "المقالات", "المنتجات", "المصدر المفتوح", "الإحصاءات"],
}

WHAT = {
    "zh": [
        ("打造了一套企业级的私有加密电话网络。", "网络内部的通话和信令全部加密，传输途中无法被窃听。它把第三方电话系统、办公室 PBX 和普通移动网络（通过 SIM 卡网关）连接在一起，需要时可以调出任意一通电话，逐步追溯它的全过程：基于 Kamailio 的 SBC 集群配合 RTPEngine，SIP over TLS 与 SRTP，与 Asterisk、3CX、Kerio 及 GSM 网关互通，用 Homer 记录 SIP 信令。"),
        ("用代码从零自动部署服务器。", "每个脚本在接触服务器之前都要经过多轮自动检查：安全性、密码泄露，以及对不同处理器的兼容性，错误在进入生产环境之前就被拦下。服务器开始工作前，会通过 TPM 芯片证明它的固件和启动链没有被篡改。每一项变更在执行前就能在屏幕上看到：Proxmox 与 ESXi 集群，在 CI 中测试的 Ansible（Molecule 幂等性重复运行、严格的代码检查、密钥扫描、arm64/amd64 镜像、TPM 2.0 证明）。"),
        ("不依赖任何一个人的安全体系。", "任何密码或访问密钥都不以明文保存，也不只存在于某个人的记忆里。访问需要实体硬件令牌，每台电脑和手机在每次请求时都必须证明自己可信（零信任），工作设备和可疑事件由我们自建的安全系统监控：密钥存放在 OpenBao 和 SOPS 中并由硬件密钥保护，mTLS，零信任访问，自建 MDM 与 SIEM。"),
        ("构建了自己的 AI 生态系统。", "智能体运行在前沿大语言模型之上，拥有长期记忆和专用 GPU 服务器。它们能安全地操作软件和数据库，并像“白帽黑客”一样自主探测我们自身系统的漏洞。AI 能做什么由代码强制约束，而不只靠模型可能绕过的指令（提示词）：自建的 Claude 智能体，配备 MCP 服务器、长期记忆和 GPU 节点；自主 AI 红队；边界写在代码里，而不是提示词里。"),
        ("加密资产托管与硬件密钥", "跨多个硬件钱包的多重签名，在 YubiKey 上用 Shamir 分片恢复，TON 合约与链上时间戳。"),
        ("数字取证", "基于注册表、NTFS 和内存痕迹对 Windows 主机进行 DFIR 分析。"),
        ("硬件与无线电", "ESP32 固件，Zigbee 与 LoRa 节点，EMQX 消息代理，NFC 与 Apple Home Key，SDR 与 DMR。"),
    ],
    "ar": [
        ("بنيتُ شبكة هاتفية خاصة ومشفّرة على مستوى المؤسسات.", "المكالمات وإشارات التحكم مشفّرة داخل الشبكة، فلا يمكن التنصّت عليها أثناء انتقالها. تربط الشبكة أنظمة الهاتف الخارجية ومقاسم المكاتب (PBX) وشبكات الهاتف المحمول العادية عبر بوابات شرائح SIM، ويمكن عند الحاجة استدعاء أي مكالمة وتتبّع مسارها خطوة بخطوة: عناقيد SBC على Kamailio مع RTPEngine، وSIP عبر TLS وSRTP، وجسور إلى Asterisk و3CX وKerio وبوابات GSM، وتسجيل إشارات SIP في Homer."),
        ("أُعِدّ الخوادم من الصفر تلقائيًا بالكود.", "يمرّ كل سكربت بفحوص آلية متكررة قبل أن يصل إلى أي خادم: الأمان، وتسرّب كلمات المرور، والتوافق مع معالجات مختلفة، فتُكتشف الأخطاء قبل أن تبلغ بيئة الإنتاج. وقبل أن يبدأ الخادم عمله، يُثبت عبر شريحة TPM أن أحدًا لم يعبث ببرنامجه الثابت أو بسلسلة الإقلاع. وكل تغيير يظهر على الشاشة قبل تطبيقه: أساطيل Proxmox وESXi، وAnsible مختبَر في CI (تشغيلات Molecule المتكررة، وفحص صارم للكود، وفحص الأسرار، وصور arm64/amd64، والتحقق عبر TPM 2.0)."),
        ("أمن لا يعتمد على شخص واحد.", "لا تُخزَّن أي كلمة مرور أو مفتاح وصول كنص مكشوف، ولا يبقى أيٌّ منها في ذاكرة شخص بعينه. الوصول محمي بمفاتيح عتادية مادية، وكل حاسوب وهاتف يُثبت أنه موثوق عند كل طلب (Zero Trust)، وتراقب أنظمتنا الأمنية الخاصة أجهزة العمل والأحداث المريبة: الأسرار في OpenBao وSOPS خلف مفاتيح عتادية، وmTLS، ووصول Zero Trust، وأنظمة MDM وSIEM مستضافة ذاتيًا."),
        ("بنيتُ منظومتي الخاصة للذكاء الاصطناعي.", "يعمل الوكلاء على أحدث النماذج اللغوية، ولديهم ذاكرة طويلة الأمد وخادم مخصص بمعالج رسوميات (GPU). يتعاملون بأمان مع البرامج وقواعد البيانات، ويفحصون أنظمتنا بحثًا عن الثغرات من تلقاء أنفسهم، كما يفعل «القراصنة الأخلاقيون». وما يُسمح للذكاء الاصطناعي بفعله مفروض في الكود، لا في التعليمات (الأوامر النصية) وحدها التي قد يتجاوزها النموذج: وكلاء Claude مستضافون ذاتيًا مع خوادم MCP وذاكرة طويلة الأمد وعقدة GPU؛ وفريق أحمر ذاتي التشغيل بالذكاء الاصطناعي؛ والحدود في الكود لا في الأمر النصي."),
        ("حفظ الأصول المشفّرة والمفاتيح العتادية", "توقيع متعدد عبر عدة محافظ عتادية، واسترداد بحصص شامير على مفاتيح YubiKey، وعقود TON وطوابع زمنية على سلسلة الكتل."),
        ("التحقيق الجنائي الرقمي", "تحليل DFIR لأجهزة Windows من آثار السجل (Registry) وNTFS والذاكرة."),
        ("العتاد والراديو", "برمجيات ثابتة لـ ESP32، وعُقد Zigbee وLoRa، ووسيط رسائل EMQX، وNFC وApple Home Key، وSDR وDMR."),
    ],
}

AI_TXT = {
    "zh": dict(cap="自建 AI 引擎", layers=[("硬件", "GPU 节点，自有服务器"), ("服务", "模型、MCP、记忆"),
                                       ("软件", "智能体与工具"), ("用户", "团队与客户")],
               cards=[("智能体", "运维我的基础设施与通信"),
                      ("自主红队", "主动攻击我们自身服务、|抢在攻击者之前发现漏洞"),
                      ("IT 部门", "借助 AI|组织部门的工作")],
               alt="自建 AI 引擎：硬件、服务、软件、用户。在其之上：运维基础设施与通信的智能体；"
                   "主动攻击我们自身服务并发现漏洞的自主红队；借助 AI 组织 IT 部门的工作。"),
    "ar": dict(cap="محرّك ذكاء اصطناعي خاص", layers=[("العتاد", "عقدة GPU وخوادم خاصة"), ("الخدمات", "نماذج وMCP وذاكرة"),
                                                    ("البرمجيات", "وكلاء وأدوات"), ("المستخدمون", "الفريق والعملاء")],
               cards=[("الوكلاء", "يديرون البنية التحتية والاتصالات"),
                      ("فريق أحمر ذاتي", "أنظمة تهاجم خدماتنا بنفسها|وتكشف الثغرات قبل المهاجمين"),
                      ("قسم تقنية المعلومات", "تنظيم عمل القسم|بالذكاء الاصطناعي")],
               alt="محرّك ذكاء اصطناعي خاص: العتاد والخدمات والبرمجيات والمستخدمون. وفوقه: وكلاء يديرون البنية التحتية "
                   "والاتصالات؛ وفريق أحمر ذاتي يهاجم خدماتنا ويكشف الثغرات؛ وتنظيم عمل قسم تقنية المعلومات بالذكاء الاصطناعي."),
}

STATS = {
    "zh": dict(c="年度贡献", a="活跃天数", k="最长连续天数", w="最佳一周", r="公开仓库", s="星标"),
    "ar": dict(c="مساهمة خلال عام", a="يوم نشاط", k="أطول سلسلة بالأيام", w="أفضل أسبوع", r="مستودع عام", s="نجمة"),
}
