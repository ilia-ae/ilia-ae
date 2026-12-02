<div dir="rtl">

<p align="right"><a href="README.md">English</a> · <a href="README.ru.md">Русский</a> · <a href="README.zh.md">中文</a> · <b>العربية</b></p>

<p align="center">
<a href="https://ilia.ae/en/home/"><img src="https://capsule-render.vercel.app/api?type=waving&color=1B4DD1&height=180&section=header&text=Ilia%20Arestov&fontColor=ffffff&fontSize=50&desc=ilia.ae&descSize=20&descAlignY=74&animation=fadeIn" alt="Ilia Arestov · ilia.ae · Fractional CTO" width="100%"/></a>
</p>

<p align="center"><a href="https://ilia.ae/en/home/"><img src="https://readme-typing-svg.demolab.com/?font=Fira+Code&weight=600&size=22&duration=2600&pause=700&color=1B4DD1&center=true&vCenter=true&width=640&height=46&lines=Fractional%20CTO%3B%D8%A7%D9%84%D8%A8%D9%86%D9%8A%D8%A9%20%D8%A7%D9%84%D8%AA%D8%AD%D8%AA%D9%8A%D8%A9%20%C2%B7%20%D8%A7%D9%84%D8%A3%D9%85%D9%86%20%C2%B7%20%D8%A7%D9%84%D8%B0%D9%83%D8%A7%D8%A1%20%D8%A7%D9%84%D8%A7%D8%B5%D8%B7%D9%86%D8%A7%D8%B9%D9%8A%3B%D8%A7%D9%84%D8%A7%D8%AA%D8%B5%D8%A7%D9%84%D8%A7%D8%AA%20%D8%A7%D9%84%D8%B5%D9%88%D8%AA%D9%8A%D8%A9%20%C2%B7%20%D8%A7%D9%84%D8%B9%D8%AA%D8%A7%D8%AF%20%C2%B7%20%D8%A7%D9%84%D8%B1%D8%A7%D8%AF%D9%8A%D9%88" alt="Fractional CTO · البنية التحتية والأمن ووكلاء الذكاء الاصطناعي والاتصالات الصوتية"/></a></p>

<p align="center"><b>Fractional CTO · البنية التحتية والأمن ووكلاء الذكاء الاصطناعي والاتصالات الصوتية</b></p>

<p align="center">
<a href="https://ilia.ae/en/home/"><img src="https://img.shields.io/badge/ilia.ae-1B4DD1?style=for-the-badge&logo=googlechrome&logoColor=white" alt="ilia.ae"/></a>
<a href="https://ilia.ae/blog/"><img src="https://img.shields.io/badge/%D8%A7%D9%84%D9%85%D8%AF%D9%88%D9%86%D8%A9-2B2A28?style=for-the-badge&logo=rss&logoColor=white" alt="المدونة"/></a>
<a href="https://ilia.ae/en/feedback/"><img src="https://img.shields.io/badge/%D8%A7%D8%AD%D8%AC%D8%B2%20%D9%85%D9%83%D8%A7%D9%84%D9%85%D8%A9-0F9D58?style=for-the-badge&logo=googlecalendar&logoColor=white" alt="احجز مكالمة"/></a>
</p>

<p align="center"><a href="#what">مجالات عملي</a> · <a href="#stack">التقنيات</a> · <a href="#writing">المقالات</a> · <a href="#products">المنتجات</a> · <a href="#open-source">المصدر المفتوح</a> · <a href="#stats">الإحصاءات</a></p>

<p align="center"><a href="https://ilia.ae/en/home/"><img src="assets/fleet.ar.svg" alt="المنجز: أكثر من 1000 مشروع وأكثر من 50 ألف مستخدم في 38 دولة. بنية مستضافة ذاتيًا: أكثر من 50 خادمًا فعليًا وأكثر من 300 جهاز افتراضي." width="100%"/></a></p>

<a name="what"></a>

### مجالات عملي

- **بنيتُ شبكة هاتفية خاصة ومشفّرة على مستوى المؤسسات.** المكالمات وإشارات التحكم مشفّرة داخل الشبكة، فلا يمكن التنصّت عليها أثناء انتقالها. تربط الشبكة أنظمة الهاتف الخارجية ومقاسم المكاتب (PBX) وشبكات الهاتف المحمول العادية عبر بوابات شرائح SIM، ويمكن عند الحاجة استدعاء أي مكالمة وتتبّع مسارها خطوة بخطوة: عناقيد SBC على Kamailio مع RTPEngine، وSIP عبر TLS وSRTP، وجسور إلى Asterisk و3CX وKerio وبوابات GSM، وتسجيل إشارات SIP في Homer.
- **أُعِدّ الخوادم من الصفر تلقائيًا بالكود.** يمرّ كل سكربت بفحوص آلية متكررة قبل أن يصل إلى أي خادم: الأمان، وتسرّب كلمات المرور، والتوافق مع معالجات مختلفة، فتُكتشف الأخطاء قبل أن تبلغ بيئة الإنتاج. وقبل أن يبدأ الخادم عمله، يُثبت عبر شريحة TPM أن أحدًا لم يعبث ببرنامجه الثابت أو بسلسلة الإقلاع. وكل تغيير يظهر على الشاشة قبل تطبيقه: أساطيل Proxmox وESXi، وAnsible مختبَر في CI (تشغيلات Molecule المتكررة، وفحص صارم للكود، وفحص الأسرار، وصور arm64/amd64، والتحقق عبر TPM 2.0).
- **أمن لا يعتمد على شخص واحد.** لا تُخزَّن أي كلمة مرور أو مفتاح وصول كنص مكشوف، ولا يبقى أيٌّ منها في ذاكرة شخص بعينه. الوصول محمي بمفاتيح عتادية مادية، وكل حاسوب وهاتف يُثبت أنه موثوق عند كل طلب (Zero Trust)، وتراقب أنظمتنا الأمنية الخاصة أجهزة العمل والأحداث المريبة: الأسرار في OpenBao وSOPS خلف مفاتيح عتادية، وmTLS، ووصول Zero Trust، وأنظمة MDM وSIEM مستضافة ذاتيًا.
- **بنيتُ منظومتي الخاصة للذكاء الاصطناعي.** يعمل الوكلاء على أحدث النماذج اللغوية، ولديهم ذاكرة طويلة الأمد وخادم مخصص بمعالج رسوميات (GPU). يتعاملون بأمان مع البرامج وقواعد البيانات، ويفحصون أنظمتنا بحثًا عن الثغرات من تلقاء أنفسهم، كما يفعل «القراصنة الأخلاقيون». وما يُسمح للذكاء الاصطناعي بفعله مفروض في الكود، لا في التعليمات (الأوامر النصية) وحدها التي قد يتجاوزها النموذج: وكلاء Claude مستضافون ذاتيًا مع خوادم MCP وذاكرة طويلة الأمد وعقدة GPU؛ وفريق أحمر ذاتي التشغيل بالذكاء الاصطناعي؛ والحدود في الكود لا في الأمر النصي.
- **حفظ الأصول المشفّرة والمفاتيح العتادية**: توقيع متعدد عبر عدة محافظ عتادية، واسترداد بحصص شامير على مفاتيح YubiKey، وعقود TON وطوابع زمنية على سلسلة الكتل.
- **التحقيق الجنائي الرقمي**: تحليل DFIR لأجهزة Windows من آثار السجل (Registry) وNTFS والذاكرة.
- **العتاد والراديو**: برمجيات ثابتة لـ ESP32، وعُقد Zigbee وLoRa، ووسيط رسائل EMQX، وNFC وApple Home Key، وSDR وDMR.

<a name="stack"></a>

<details>
<summary><h3>التقنيات · 224</h3> &nbsp;<kbd>عرض الكل ▾</kbd></summary>

**💻 لغات البرمجة** <img src="assets/n/19.svg" height="30" align="middle" alt="19"/>

<p>
<a href="https://ilia.ae/en/blog/infosec/fb-agent-fluent-bit-linux-go/"><img src="https://img.shields.io/badge/Go-00ADD8?style=for-the-badge&logo=go&logoColor=white" alt="Go"/></a>
<a href="https://www.rust-lang.org/"><img src="https://img.shields.io/badge/Rust-000000?style=for-the-badge&logo=rust&logoColor=white" alt="Rust"/></a>
<a href="https://ilia.ae/en/blog/digital/uae-stars-b2b-auction-platform/"><img src="https://img.shields.io/badge/Angular-DD0031?style=for-the-badge&logo=angular&logoColor=white" alt="Angular"/></a>
<a href="https://ilia.ae/en/blog/digital/mobile-stores-cicd-ios-automation/"><img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/></a>
<a href="https://en.wikipedia.org/wiki/SQL"><img src="https://img.shields.io/badge/SQL-336791?style=for-the-badge" alt="SQL"/></a>
<a href="https://www.gnu.org/software/bash/"><img src="https://img.shields.io/badge/Bash-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white" alt="Bash"/></a>
<a href="https://learn.microsoft.com/powershell/"><img src="https://img.shields.io/badge/PowerShell-5391FE?style=for-the-badge" alt="PowerShell"/></a>
<a href="https://ilia.ae/en/blog/digital/self-hosted-team-messenger-chat/"><img src="https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white" alt="TypeScript"/></a>
<a href="https://developer.mozilla.org/en-US/docs/Web/JavaScript"><img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JavaScript"/></a>
<a href="https://en.cppreference.com/w/c"><img src="https://img.shields.io/badge/C-A8B9CC?style=for-the-badge&logo=c&logoColor=black" alt="C"/></a>
<a href="https://isocpp.org"><img src="https://img.shields.io/badge/C%2B%2B-00599C?style=for-the-badge&logo=cplusplus&logoColor=white" alt="C++"/></a>
<a href="https://ilia.ae/en/blog/infosec/vault-approver-vaultwarden-login/"><img src="https://img.shields.io/badge/Dart-0175C2?style=for-the-badge&logo=dart&logoColor=white" alt="Dart"/></a>
<a href="https://kotlinlang.org/"><img src="https://img.shields.io/badge/Kotlin-7F52FF?style=for-the-badge&logo=kotlin&logoColor=white" alt="Kotlin"/></a>
<a href="https://www.swift.org/"><img src="https://img.shields.io/badge/Swift-F05138?style=for-the-badge&logo=swift&logoColor=white" alt="Swift"/></a>
<a href="https://www.php.net/"><img src="https://img.shields.io/badge/PHP-777BB4?style=for-the-badge&logo=php&logoColor=white" alt="PHP"/></a>
<a href="https://www.oracle.com/java/"><img src="https://img.shields.io/badge/Java-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white" alt="Java"/></a>
<a href="https://www.lua.org/"><img src="https://img.shields.io/badge/Lua-2C2D72?style=for-the-badge&logo=lua&logoColor=white" alt="Lua"/></a>
<a href="https://www.ruby-lang.org/"><img src="https://img.shields.io/badge/Ruby-CC342D?style=for-the-badge&logo=ruby&logoColor=white" alt="Ruby"/></a>
<a href="https://tact-lang.org/"><img src="https://img.shields.io/badge/Tact-0098EA?style=for-the-badge" alt="Tact"/></a>
</p>

**☁️ الحوسبة السحابية** <img src="assets/n/8.svg" height="30" align="middle" alt="8"/>

<p>
<a href="https://www.hetzner.com"><img src="https://img.shields.io/badge/Hetzner-D50C2D?style=for-the-badge&logo=hetzner&logoColor=white" alt="Hetzner"/></a>
<a href="https://ilia.ae/en/blog/infosec/cloudflare-telegram-bot-dns-ssl-management/"><img src="https://img.shields.io/badge/Cloudflare-F38020?style=for-the-badge&logo=cloudflare&logoColor=white" alt="Cloudflare"/></a>
<a href="https://aws.amazon.com/"><img src="https://img.shields.io/badge/AWS-232F3E?style=for-the-badge" alt="AWS"/></a>
<a href="https://ilia.ae/en/blog/digital/vendor-lock-in-audit/"><img src="https://img.shields.io/badge/Google%20Cloud-4285F4?style=for-the-badge&logo=googlecloud&logoColor=white" alt="Google Cloud"/></a>
<a href="https://azure.microsoft.com/"><img src="https://img.shields.io/badge/Azure-0078D4?style=for-the-badge" alt="Azure"/></a>
<a href="https://ilia.ae/en/blog/digital/pre-llm-shopping-advice-chatbot-warlock/"><img src="https://img.shields.io/badge/Workers-F38020?style=for-the-badge&logo=cloudflareworkers&logoColor=white" alt="Workers"/></a>
<a href="https://ilia.ae/en/blog/infosec/nuke-device-remote-android-wipe-firebase/"><img src="https://img.shields.io/badge/Firebase-DD2C00?style=for-the-badge&logo=firebase&logoColor=white" alt="Firebase"/></a>
<a href="https://selectel.ru/"><img src="https://img.shields.io/badge/Selectel-E5262A?style=for-the-badge" alt="Selectel"/></a>
</p>

**🏗️ البنية التحتية ككود** <img src="assets/n/14.svg" height="30" align="middle" alt="14"/>

<p>
<a href="https://ilia.ae/en/blog/infosec/ansible-wsl-ssh-key-management-docker-semaphore/"><img src="https://img.shields.io/badge/Ansible-EE0000?style=for-the-badge&logo=ansible&logoColor=white" alt="Ansible"/></a>
<a href="https://ilia.ae/en/blog/digital/bare-metal-to-production-infrastructure-as-code/"><img src="https://img.shields.io/badge/Terraform-844FBA?style=for-the-badge&logo=terraform&logoColor=white" alt="Terraform"/></a>
<a href="https://ilia.ae/en/blog/digital/ceph-or-zfs/"><img src="https://img.shields.io/badge/Proxmox%20VE-E57000?style=for-the-badge&logo=proxmox&logoColor=white" alt="Proxmox VE"/></a>
<a href="https://www.proxmox.com/en/products/proxmox-backup-server/overview"><img src="https://img.shields.io/badge/Proxmox%20Backup%20Server-E57000?style=for-the-badge&logo=proxmox&logoColor=white" alt="Proxmox Backup Server"/></a>
<a href="https://ilia.ae/en/blog/infosec/secure-perimeter-2019-gateway-workload-standby/"><img src="https://img.shields.io/badge/VMware%20ESXi-607078?style=for-the-badge&logo=vmware&logoColor=white" alt="VMware ESXi"/></a>
<a href="https://ilia.ae/en/blog/digital/kubernetes-cluster-on-your-own-hardware/"><img src="https://img.shields.io/badge/Kubernetes-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white" alt="Kubernetes"/></a>
<a href="https://ilia.ae/en/blog/infosec/ansible-wsl-ssh-key-management-docker-semaphore/"><img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker"/></a>
<a href="https://linuxcontainers.org/lxc/"><img src="https://img.shields.io/badge/LXC-333333?style=for-the-badge&logo=linuxcontainers&logoColor=white" alt="LXC"/></a>
<a href="https://ilia.ae/en/blog/digital/ceph-or-zfs/"><img src="https://img.shields.io/badge/Ceph-EF5C55?style=for-the-badge&logo=ceph&logoColor=white" alt="Ceph"/></a>
<a href="https://openzfs.org"><img src="https://img.shields.io/badge/OpenZFS-2A667F?style=for-the-badge&logo=openzfs&logoColor=white" alt="OpenZFS"/></a>
<a href="https://ilia.ae/en/blog/infosec/fb-agent-fluent-bit-linux-go/"><img src="https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black" alt="Linux"/></a>
<a href="https://ubuntu.com"><img src="https://img.shields.io/badge/Ubuntu-E95420?style=for-the-badge&logo=ubuntu&logoColor=white" alt="Ubuntu"/></a>
<a href="https://www.debian.org"><img src="https://img.shields.io/badge/Debian-A81D33?style=for-the-badge&logo=debian&logoColor=white" alt="Debian"/></a>
<a href="https://git-scm.com"><img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" alt="Git"/></a>
</p>

**🧪 CI والاختبارات** <img src="assets/n/23.svg" height="30" align="middle" alt="23"/>

<p>
<a href="https://github.com/features/actions"><img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white" alt="GitHub Actions"/></a>
<a href="https://ansible.readthedocs.io/projects/molecule/"><img src="https://img.shields.io/badge/Molecule-1A1A1A?style=for-the-badge" alt="Molecule"/></a>
<a href="https://ansible.readthedocs.io/projects/lint/"><img src="https://img.shields.io/badge/ansible--lint-EE0000?style=for-the-badge&logo=ansible&logoColor=white" alt="ansible-lint"/></a>
<a href="https://yamllint.readthedocs.io/"><img src="https://img.shields.io/badge/yamllint-CB171E?style=for-the-badge" alt="yamllint"/></a>
<a href="https://www.shellcheck.net/"><img src="https://img.shields.io/badge/ShellCheck-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white" alt="ShellCheck"/></a>
<a href="https://go.dev/security/vuln/"><img src="https://img.shields.io/badge/staticcheck%20%C2%B7%20govulncheck-00ADD8?style=for-the-badge&logo=go&logoColor=white" alt="staticcheck · govulncheck"/></a>
<a href="https://pytest.org/"><img src="https://img.shields.io/badge/pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="pytest"/></a>
<a href="https://docs.astral.sh/ruff/"><img src="https://img.shields.io/badge/Ruff-D7FF64?style=for-the-badge&logo=ruff&logoColor=black" alt="Ruff"/></a>
<a href="https://mypy-lang.org/"><img src="https://img.shields.io/badge/mypy-2A6DB2?style=for-the-badge" alt="mypy"/></a>
<a href="https://eslint.org/"><img src="https://img.shields.io/badge/ESLint-4B32C3?style=for-the-badge&logo=eslint&logoColor=white" alt="ESLint"/></a>
<a href="https://prettier.io/"><img src="https://img.shields.io/badge/Prettier-F7B93E?style=for-the-badge&logo=prettier&logoColor=black" alt="Prettier"/></a>
<a href="https://maestro.mobile.dev/"><img src="https://img.shields.io/badge/Maestro%20E2E-6C47FF?style=for-the-badge" alt="Maestro E2E"/></a>
<a href="https://ilia.ae/en/blog/digital/mobile-stores-cicd-ios-automation/"><img src="https://img.shields.io/badge/fastlane-00F200?style=for-the-badge&logo=fastlane&logoColor=black" alt="fastlane"/></a>
<a href="https://gradle.org"><img src="https://img.shields.io/badge/Gradle-02303A?style=for-the-badge&logo=gradle&logoColor=white" alt="Gradle"/></a>
<a href="https://pre-commit.com/"><img src="https://img.shields.io/badge/pre--commit-FAB040?style=for-the-badge&logo=precommit&logoColor=black" alt="pre-commit"/></a>
<a href="https://docs.github.com/en/code-security/dependabot"><img src="https://img.shields.io/badge/Dependabot-025E8C?style=for-the-badge&logo=dependabot&logoColor=white" alt="Dependabot"/></a>
<a href="https://trivy.dev/"><img src="https://img.shields.io/badge/Trivy-1904DA?style=for-the-badge&logo=trivy&logoColor=white" alt="Trivy"/></a>
<a href="https://about.codecov.io/"><img src="https://img.shields.io/badge/Codecov-F01F7A?style=for-the-badge&logo=codecov&logoColor=white" alt="Codecov"/></a>
<a href="https://developers.home-assistant.io/docs/creating_integration_manifest/"><img src="https://img.shields.io/badge/hassfest-18BCF2?style=for-the-badge&logo=homeassistant&logoColor=white" alt="hassfest"/></a>
<a href="https://sipp.sourceforge.net/"><img src="https://img.shields.io/badge/SIPp-555555?style=for-the-badge" alt="SIPp"/></a>
<a href="https://docs.docker.com/build/building/multi-platform/"><img src="https://img.shields.io/badge/Multi--arch%20images%20arm64%2Famd64-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Multi-arch images arm64/amd64"/></a>
<a href="https://keylime.dev/"><img src="https://img.shields.io/badge/TPM%202.0%20attestation%20%C2%B7%20Keylime-2F5FA8?style=for-the-badge" alt="TPM 2.0 attestation · Keylime"/></a>
<a href="https://github.com/getsops/sops"><img src="https://img.shields.io/badge/SOPS%20round--trip%20tests-3A3A3A?style=for-the-badge" alt="SOPS round-trip tests"/></a>
</p>

**🌐 الشبكات والمحيط** <img src="assets/n/12.svg" height="30" align="middle" alt="12"/>

<p>
<a href="https://ilia.ae/en/blog/digital/reverse-proxy-caddy-traefik/"><img src="https://img.shields.io/badge/Nginx-009639?style=for-the-badge&logo=nginx&logoColor=white" alt="Nginx"/></a>
<a href="https://ilia.ae/en/blog/digital/reverse-proxy-caddy-traefik/"><img src="https://img.shields.io/badge/Traefik-24A1C1?style=for-the-badge&logo=traefikproxy&logoColor=white" alt="Traefik"/></a>
<a href="https://ilia.ae/en/blog/digital/reverse-proxy-caddy-traefik/"><img src="https://img.shields.io/badge/Caddy-1F88C0?style=for-the-badge&logo=caddy&logoColor=white" alt="Caddy"/></a>
<a href="https://ilia.ae/en/blog/digital/reverse-proxy-caddy-traefik/"><img src="https://img.shields.io/badge/HAProxy-106DA9?style=for-the-badge&logo=haproxy&logoColor=white" alt="HAProxy"/></a>
<a href="https://www.keepalived.org/"><img src="https://img.shields.io/badge/Keepalived-4A4A4A?style=for-the-badge" alt="Keepalived"/></a>
<a href="https://ilia.ae/en/blog/infosec/wireguard-yubikey-manager-hardware-backed-vpn-security/"><img src="https://img.shields.io/badge/WireGuard-88171A?style=for-the-badge&logo=wireguard&logoColor=white" alt="WireGuard"/></a>
<a href="https://ilia.ae/en/?p=9428"><img src="https://img.shields.io/badge/ZeroTier-FFB441?style=for-the-badge&logo=zerotier&logoColor=black" alt="ZeroTier"/></a>
<a href="https://opnsense.org"><img src="https://img.shields.io/badge/OPNsense-D94F00?style=for-the-badge&logo=opnsense&logoColor=white" alt="OPNsense"/></a>
<a href="https://ilia.ae/en/blog/infosec/secure-perimeter-2019-gateway-workload-standby/"><img src="https://img.shields.io/badge/pfSense-212121?style=for-the-badge&logo=pfsense&logoColor=white" alt="pfSense"/></a>
<a href="https://mikrotik.com"><img src="https://img.shields.io/badge/MikroTik-293239?style=for-the-badge&logo=mikrotik&logoColor=white" alt="MikroTik"/></a>
<a href="https://netfilter.org/projects/nftables/"><img src="https://img.shields.io/badge/nftables-3A3A3A?style=for-the-badge" alt="nftables"/></a>
<a href="https://www.torproject.org/"><img src="https://img.shields.io/badge/Tor-7D4698?style=for-the-badge&logo=torproject&logoColor=white" alt="Tor"/></a>
</p>

**🛡️ أمن المعلومات** <img src="assets/n/16.svg" height="30" align="middle" alt="16"/>

<p>
<a href="https://ilia.ae/en/blog/infosec/openbao-secrets-store/"><img src="https://img.shields.io/badge/OpenBao-2F2F2F?style=for-the-badge" alt="OpenBao"/></a>
<a href="https://github.com/getsops/sops"><img src="https://img.shields.io/badge/SOPS%20%2B%20age-3A3A3A?style=for-the-badge" alt="SOPS + age"/></a>
<a href="https://gnupg.org/"><img src="https://img.shields.io/badge/GnuPG-0093DD?style=for-the-badge&logo=gnuprivacyguard&logoColor=white" alt="GnuPG"/></a>
<a href="https://www.rfc-editor.org/rfc/rfc8446"><img src="https://img.shields.io/badge/mTLS%20%2F%20PKI-1B4DD1?style=for-the-badge" alt="mTLS / PKI"/></a>
<a href="https://ilia.ae/en/blog/digital/reverse-proxy-caddy-traefik/"><img src="https://img.shields.io/badge/Let%27s%20Encrypt-003A70?style=for-the-badge&logo=letsencrypt&logoColor=white" alt="Let's Encrypt"/></a>
<a href="https://www.openssl.org"><img src="https://img.shields.io/badge/OpenSSL-721412?style=for-the-badge&logo=openssl&logoColor=white" alt="OpenSSL"/></a>
<a href="https://ilia.ae/en/blog/infosec/vault-approver-vaultwarden-login/"><img src="https://img.shields.io/badge/Vaultwarden-175DDC?style=for-the-badge&logo=vaultwarden&logoColor=white" alt="Vaultwarden"/></a>
<a href="https://wazuh.com/"><img src="https://img.shields.io/badge/Wazuh-005571?style=for-the-badge" alt="Wazuh"/></a>
<a href="https://ilia.ae/en/blog/infosec/network-traffic-vs-logs-dns-tunnels-entropy/"><img src="https://img.shields.io/badge/Suricata-EF7D00?style=for-the-badge" alt="Suricata"/></a>
<a href="https://keylime.dev/"><img src="https://img.shields.io/badge/Keylime-2F5FA8?style=for-the-badge" alt="Keylime"/></a>
<a href="https://ilia.ae/en/blog/infosec/server-hardening-checklist-2019-what-survived/"><img src="https://img.shields.io/badge/Hardening%3A%20Lynis%2C%20OpenSCAP-3A3A3A?style=for-the-badge" alt="Hardening: Lynis, OpenSCAP"/></a>
<a href="https://learn.microsoft.com/mem/intune/"><img src="https://img.shields.io/badge/Intune%20MDM-0078D4?style=for-the-badge" alt="Intune MDM"/></a>
<a href="https://ilia.ae/en/blog/infosec/openbao-secrets-store/"><img src="https://img.shields.io/badge/Shamir%27s%20Secret%20Sharing-2F2F2F?style=for-the-badge" alt="Shamir's Secret Sharing"/></a>
<a href="https://github.com/vxcontrol/pentagi"><img src="https://img.shields.io/badge/AI%20red%20team%20%C2%B7%20PentAGI-B71C1C?style=for-the-badge" alt="AI red team · PentAGI"/></a>
<a href="https://genai.owasp.org/llm-top-10/"><img src="https://img.shields.io/badge/LLM%20guardrails%20%C2%B7%20OWASP%20LLM%20Top%2010-B71C1C?style=for-the-badge" alt="LLM guardrails · OWASP LLM Top 10"/></a>
<a href="https://genai.owasp.org/llmrisk/llm01-prompt-injection/"><img src="https://img.shields.io/badge/Prompt--injection%20defence-B71C1C?style=for-the-badge" alt="Prompt-injection defence"/></a>
</p>

**🔎 التحقيق الجنائي الرقمي وDFIR** <img src="assets/n/5.svg" height="30" align="middle" alt="5"/>

<p>
<a href="https://github.com/volatilityfoundation/volatility3"><img src="https://img.shields.io/badge/Volatility%203-2F2F2F?style=for-the-badge" alt="Volatility 3"/></a>
<a href="https://docs.velociraptor.app/"><img src="https://img.shields.io/badge/Velociraptor-00A1C6?style=for-the-badge" alt="Velociraptor"/></a>
<a href="https://www.kroll.com/en/services/cyber-risk/incident-response-litigation-support/kroll-artifact-parser-extractor-kape"><img src="https://img.shields.io/badge/KAPE-1F3A5F?style=for-the-badge" alt="KAPE"/></a>
<a href="https://ericzimmerman.github.io/"><img src="https://img.shields.io/badge/EZ%20Tools-444444?style=for-the-badge" alt="EZ Tools"/></a>
<a href="https://github.com/log2timeline/plaso"><img src="https://img.shields.io/badge/Plaso%20%C2%B7%20log2timeline-555555?style=for-the-badge" alt="Plaso · log2timeline"/></a>
</p>

**🔑 المفاتيح العتادية والبطاقات الذكية** <img src="assets/n/17.svg" height="30" align="middle" alt="17"/>

<p>
<a href="https://ilia.ae/en/blog/infosec/crypto-hardware-wallet-security-stack/"><img src="https://img.shields.io/badge/YubiKey-84BD00?style=for-the-badge&logo=yubico&logoColor=white" alt="YubiKey"/></a>
<a href="https://ilia.ae/en/blog/infosec/openbao-secrets-store/"><img src="https://img.shields.io/badge/YubiHSM%202-84BD00?style=for-the-badge&logo=yubico&logoColor=white" alt="YubiHSM 2"/></a>
<a href="https://cloud.google.com/titan-security-key"><img src="https://img.shields.io/badge/Google%20Titan-4285F4?style=for-the-badge&logo=google&logoColor=white" alt="Google Titan"/></a>
<a href="https://www.rutoken.ru/"><img src="https://img.shields.io/badge/Rutoken-D52B1E?style=for-the-badge" alt="Rutoken"/></a>
<a href="https://www.aladdin-rd.ru/catalog/jacarta/"><img src="https://img.shields.io/badge/JaCarta-00599C?style=for-the-badge" alt="JaCarta"/></a>
<a href="https://www.nitrokey.com/"><img src="https://img.shields.io/badge/Nitrokey-D0021B?style=for-the-badge" alt="Nitrokey"/></a>
<a href="https://fidoalliance.org/fido2/"><img src="https://img.shields.io/badge/FIDO2%20%2F%20WebAuthn-000000?style=for-the-badge&logo=fidoalliance&logoColor=white" alt="FIDO2 / WebAuthn"/></a>
<a href="https://www.gnupg.org/"><img src="https://img.shields.io/badge/OpenPGP%20card%20%C2%B7%20PIV-0093DD?style=for-the-badge&logo=gnuprivacyguard&logoColor=white" alt="OpenPGP card · PIV"/></a>
<a href="https://en.wikipedia.org/wiki/PKCS_11"><img src="https://img.shields.io/badge/HSM%20%C2%B7%20PKCS%2311-2F2F2F?style=for-the-badge" alt="HSM · PKCS#11"/></a>
<a href="https://globalplatform.org/"><img src="https://img.shields.io/badge/Java%20Card%20%C2%B7%20GlobalPlatform-E76F00?style=for-the-badge" alt="Java Card · GlobalPlatform"/></a>
<a href="https://pcscworkgroup.com/"><img src="https://img.shields.io/badge/PC%2FSC%20readers%20%28ACS%2C%20Feitian%29-555555?style=for-the-badge" alt="PC/SC readers (ACS, Feitian)"/></a>
<a href="https://ilia.ae/en/blog/infosec/crypto-hardware-wallet-security-stack/"><img src="https://img.shields.io/badge/Ledger-000000?style=for-the-badge" alt="Ledger"/></a>
<a href="https://ilia.ae/en/blog/infosec/crypto-hardware-wallet-security-stack/"><img src="https://img.shields.io/badge/Trezor-0F6148?style=for-the-badge" alt="Trezor"/></a>
<a href="https://coldcard.com"><img src="https://img.shields.io/badge/COLDCARD-D35400?style=for-the-badge" alt="COLDCARD"/></a>
<a href="https://ilia.ae/en/blog/infosec/crypto-hardware-wallet-security-stack/"><img src="https://img.shields.io/badge/Tangem-1C1C1E?style=for-the-badge" alt="Tangem"/></a>
<a href="https://ilia.ae/en/blog/infosec/crypto-hardware-wallet-security-stack/"><img src="https://img.shields.io/badge/SafePal-4A21EF?style=for-the-badge" alt="SafePal"/></a>
<a href="https://ilia.ae/en/blog/infosec/crypto-hardware-wallet-security-stack/"><img src="https://img.shields.io/badge/CoolWallet-1E2A38?style=for-the-badge" alt="CoolWallet"/></a>
</p>

**🪙 العملات المشفّرة وWeb3** <img src="assets/n/10.svg" height="30" align="middle" alt="10"/>

<p>
<a href="https://ton.org/"><img src="https://img.shields.io/badge/TON-0098EA?style=for-the-badge&logo=ton&logoColor=white" alt="TON"/></a>
<a href="https://github.com/ton-blockchain/TEPs/blob/master/text/0074-jettons-standard.md"><img src="https://img.shields.io/badge/Jetton%20%28TEP--74%29-0098EA?style=for-the-badge" alt="Jetton (TEP-74)"/></a>
<a href="https://docs.ton.org/develop/dapps/ton-connect/overview"><img src="https://img.shields.io/badge/TON%20Connect-0098EA?style=for-the-badge" alt="TON Connect"/></a>
<a href="https://ilia.ae/en/blog/digital/prove-authorship-keep-rights-court/"><img src="https://img.shields.io/badge/Bitcoin-F7931A?style=for-the-badge&logo=bitcoin&logoColor=white" alt="Bitcoin"/></a>
<a href="https://opentimestamps.org"><img src="https://img.shields.io/badge/OpenTimestamps-F7931A?style=for-the-badge" alt="OpenTimestamps"/></a>
<a href="https://ilia.ae/en/blog/infosec/multisig-wallet-hardware-security/"><img src="https://img.shields.io/badge/Ethereum-3C3C3D?style=for-the-badge&logo=ethereum&logoColor=white" alt="Ethereum"/></a>
<a href="https://base.org/"><img src="https://img.shields.io/badge/Base%20L2-0052FF?style=for-the-badge&logo=coinbase&logoColor=white" alt="Base L2"/></a>
<a href="https://viem.sh/"><img src="https://img.shields.io/badge/viem-1E1E20?style=for-the-badge" alt="viem"/></a>
<a href="https://ilia.ae/en/blog/infosec/personal-crypto-tools/"><img src="https://img.shields.io/badge/BIP39%20%C2%B7%20BIP32-F7931A?style=for-the-badge" alt="BIP39 · BIP32"/></a>
<a href="https://ilia.ae/en/blog/infosec/multisig-wallet-hardware-security/"><img src="https://img.shields.io/badge/Multisig%3A%20Sparrow%2C%20Safe-12FF80?style=for-the-badge" alt="Multisig: Sparrow, Safe"/></a>
</p>

**📞 الاتصالات الصوتية (VoIP)** <img src="assets/n/14.svg" height="30" align="middle" alt="14"/>

<p>
<a href="https://ilia.ae/en/blog/infosec/kamailio-sbc-3cx-sip-security-opensips-docker/"><img src="https://img.shields.io/badge/Kamailio-5D2A8C?style=for-the-badge" alt="Kamailio"/></a>
<a href="https://ilia.ae/en/blog/infosec/kamailio-sbc-3cx-sip-security-opensips-docker/"><img src="https://img.shields.io/badge/RTPEngine-5D2A8C?style=for-the-badge" alt="RTPEngine"/></a>
<a href="https://www.rfc-editor.org/rfc/rfc3550"><img src="https://img.shields.io/badge/RTP%20%C2%B7%20RTCP-555555?style=for-the-badge" alt="RTP · RTCP"/></a>
<a href="https://www.rfc-editor.org/rfc/rfc5630"><img src="https://img.shields.io/badge/SIP%20over%20TLS-1B4DD1?style=for-the-badge" alt="SIP over TLS"/></a>
<a href="https://ilia.ae/en/blog/infosec/encryption-map-mail-voice-chat-remote-desktop/"><img src="https://img.shields.io/badge/SRTP-1B4DD1?style=for-the-badge" alt="SRTP"/></a>
<a href="https://datatracker.ietf.org/doc/html/rfc6189"><img src="https://img.shields.io/badge/ZRTP-1B4DD1?style=for-the-badge" alt="ZRTP"/></a>
<a href="https://datatracker.ietf.org/doc/html/rfc5764"><img src="https://img.shields.io/badge/DTLS--SRTP-1B4DD1?style=for-the-badge" alt="DTLS-SRTP"/></a>
<a href="https://www.kamailio.org/docs/modules/stable/modules/dmq.html"><img src="https://img.shields.io/badge/Kamailio%20DMQ%20cluster-5D2A8C?style=for-the-badge" alt="Kamailio DMQ cluster"/></a>
<a href="https://ilia.ae/en/blog/digital/asterisk-monitoring-homer-sip-agent-part-2/"><img src="https://img.shields.io/badge/Asterisk-F68F1E?style=for-the-badge&logo=asterisk&logoColor=white" alt="Asterisk"/></a>
<a href="https://www.3cx.com/"><img src="https://img.shields.io/badge/3CX-00A3E0?style=for-the-badge" alt="3CX"/></a>
<a href="https://gfi.ai/products-and-solutions/network-security-solutions/keriooperator"><img src="https://img.shields.io/badge/Kerio%20Operator-0067B1?style=for-the-badge" alt="Kerio Operator"/></a>
<a href="https://en.wikipedia.org/wiki/VoIP_gateway"><img src="https://img.shields.io/badge/GoIP%20GSM%20gateways-555555?style=for-the-badge" alt="GoIP GSM gateways"/></a>
<a href="https://sipcapture.org/"><img src="https://img.shields.io/badge/Homer%20SIP%20capture-1F6FEB?style=for-the-badge" alt="Homer SIP capture"/></a>
<a href="https://ilia.ae/en/blog/digital/rocketchat-voice-tester/"><img src="https://img.shields.io/badge/WebRTC-333333?style=for-the-badge&logo=webrtc&logoColor=white" alt="WebRTC"/></a>
</p>

**📨 المراسلة ووسطاء الرسائل** <img src="assets/n/9.svg" height="30" align="middle" alt="9"/>

<p>
<a href="https://www.emqx.com"><img src="https://img.shields.io/badge/EMQX-6E44FF?style=for-the-badge&logo=emqx&logoColor=white" alt="EMQX"/></a>
<a href="https://mqtt.org/"><img src="https://img.shields.io/badge/MQTT-660066?style=for-the-badge&logo=mqtt&logoColor=white" alt="MQTT"/></a>
<a href="https://ilia.ae/en/blog/digital/overkill-stack-fintech-prototype-where-to-start/"><img src="https://img.shields.io/badge/Apache%20Kafka-231F20?style=for-the-badge&logo=apachekafka&logoColor=white" alt="Apache Kafka"/></a>
<a href="https://www.rabbitmq.com/"><img src="https://img.shields.io/badge/RabbitMQ-FF6600?style=for-the-badge&logo=rabbitmq&logoColor=white" alt="RabbitMQ"/></a>
<a href="https://n8n.io/"><img src="https://img.shields.io/badge/n8n-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n"/></a>
<a href="https://ilia.ae/en/blog/digital/rocketchat-voice-tester/"><img src="https://img.shields.io/badge/Rocket.Chat-F5455C?style=for-the-badge&logo=rocketdotchat&logoColor=white" alt="Rocket.Chat"/></a>
<a href="https://ilia.ae/en/blog/digital/snikket-xmpp-server-manager-turn-sslh/"><img src="https://img.shields.io/badge/XMPP-002B5C?style=for-the-badge&logo=xmpp&logoColor=white" alt="XMPP"/></a>
<a href="https://core.telegram.org/bots"><img src="https://img.shields.io/badge/Telegram%20bots-26A5E4?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram bots"/></a>
<a href="https://github.com/gotd/td"><img src="https://img.shields.io/badge/MTProto%20%28gotd%29-26A5E4?style=for-the-badge&logo=telegram&logoColor=white" alt="MTProto (gotd)"/></a>
</p>

**📧 البريد والعمل التعاوني** <img src="assets/n/8.svg" height="30" align="middle" alt="8"/>

<p>
<a href="https://www.gfi.com/products-and-solutions/email-and-messaging-solutions/kerio-connect"><img src="https://img.shields.io/badge/Kerio%20Connect-0067B1?style=for-the-badge" alt="Kerio Connect"/></a>
<a href="https://gfi.ai/products-and-solutions/network-security-solutions/keriooperator"><img src="https://img.shields.io/badge/Kerio%20Operator-0067B1?style=for-the-badge" alt="Kerio Operator"/></a>
<a href="https://www.microsoft.com/microsoft-exchange"><img src="https://img.shields.io/badge/Microsoft%20Exchange-0078D4?style=for-the-badge" alt="Microsoft Exchange"/></a>
<a href="https://stalw.art/"><img src="https://img.shields.io/badge/Stalwart%20Mail-D7263D?style=for-the-badge" alt="Stalwart Mail"/></a>
<a href="https://www.postfix.org/"><img src="https://img.shields.io/badge/Postfix-909090?style=for-the-badge" alt="Postfix"/></a>
<a href="https://www.dovecot.org/"><img src="https://img.shields.io/badge/Dovecot-1A6DB5?style=for-the-badge" alt="Dovecot"/></a>
<a href="https://nextcloud.com/"><img src="https://img.shields.io/badge/Nextcloud-0082C9?style=for-the-badge&logo=nextcloud&logoColor=white" alt="Nextcloud"/></a>
<a href="https://www.veeam.com/"><img src="https://img.shields.io/badge/Veeam%20Backup-00B336?style=for-the-badge&logo=veeam&logoColor=black" alt="Veeam Backup"/></a>
</p>

**📈 المراقبة والبيانات** <img src="assets/n/13.svg" height="30" align="middle" alt="13"/>

<p>
<a href="https://grafana.com"><img src="https://img.shields.io/badge/Grafana-F46800?style=for-the-badge&logo=grafana&logoColor=white" alt="Grafana"/></a>
<a href="https://ilia.ae/en/blog/digital/server-inventory-telemetry-access-control-golauncher/"><img src="https://img.shields.io/badge/Prometheus-E6522C?style=for-the-badge&logo=prometheus&logoColor=white" alt="Prometheus"/></a>
<a href="https://victoriametrics.com"><img src="https://img.shields.io/badge/VictoriaMetrics-621773?style=for-the-badge&logo=victoriametrics&logoColor=white" alt="VictoriaMetrics"/></a>
<a href="https://ilia.ae/en/blog/infosec/fb-agent-fluent-bit-linux-go/"><img src="https://img.shields.io/badge/VictoriaLogs-621773?style=for-the-badge&logo=victoriametrics&logoColor=white" alt="VictoriaLogs"/></a>
<a href="https://ilia.ae/en/blog/infosec/fb-agent-fluent-bit-linux-go/"><img src="https://img.shields.io/badge/Fluent%20Bit-49BDA5?style=for-the-badge&logo=fluentbit&logoColor=white" alt="Fluent Bit"/></a>
<a href="https://github.com/louislam/uptime-kuma"><img src="https://img.shields.io/badge/Uptime%20Kuma-5CDD8B?style=for-the-badge&logo=uptimekuma&logoColor=black" alt="Uptime Kuma"/></a>
<a href="https://ilia.ae/en/blog/digital/overkill-stack-fintech-prototype-where-to-start/"><img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL"/></a>
<a href="https://mariadb.org/"><img src="https://img.shields.io/badge/MariaDB-003545?style=for-the-badge&logo=mariadb&logoColor=white" alt="MariaDB"/></a>
<a href="https://ilia.ae/en/blog/digital/rocketchat-deploy-toolkit-server-management/"><img src="https://img.shields.io/badge/MongoDB-47A248?style=for-the-badge&logo=mongodb&logoColor=white" alt="MongoDB"/></a>
<a href="https://ilia.ae/en/blog/digital/fintech-prototype-infrastructure-five-servers/"><img src="https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white" alt="Redis"/></a>
<a href="https://www.influxdata.com/"><img src="https://img.shields.io/badge/InfluxDB-22ADF6?style=for-the-badge&logo=influxdb&logoColor=white" alt="InfluxDB"/></a>
<a href="https://opensearch.org"><img src="https://img.shields.io/badge/OpenSearch-005EB8?style=for-the-badge&logo=opensearch&logoColor=white" alt="OpenSearch"/></a>
<a href="https://www.metabase.com"><img src="https://img.shields.io/badge/Metabase-509EE3?style=for-the-badge&logo=metabase&logoColor=white" alt="Metabase"/></a>
</p>

**📱 التطبيقات والويب** <img src="assets/n/9.svg" height="30" align="middle" alt="9"/>

<p>
<a href="https://ilia.ae/en/blog/digital/mobile-stores-cicd-ios-automation/"><img src="https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" alt="React"/></a>
<a href="https://ilia.ae/en/blog/digital/mobile-stores-cicd-ios-automation/"><img src="https://img.shields.io/badge/React%20Native-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" alt="React Native"/></a>
<a href="https://ilia.ae/en/blog/digital/ble-kz-esp32-presence-tracker/"><img src="https://img.shields.io/badge/Flutter-02569B?style=for-the-badge&logo=flutter&logoColor=white" alt="Flutter"/></a>
<a href="https://nodejs.org/"><img src="https://img.shields.io/badge/Node.js-5FA04E?style=for-the-badge&logo=nodedotjs&logoColor=white" alt="Node.js"/></a>
<a href="https://expressjs.com"><img src="https://img.shields.io/badge/Express-000000?style=for-the-badge&logo=express&logoColor=white" alt="Express"/></a>
<a href="https://www.djangoproject.com/"><img src="https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django"/></a>
<a href="https://ilia.ae/en/blog/infosec/wireguard-yubikey-manager-hardware-backed-vpn-security/"><img src="https://img.shields.io/badge/Svelte-FF3E00?style=for-the-badge&logo=svelte&logoColor=white" alt="Svelte"/></a>
<a href="https://ilia.ae/en/blog/digital/self-hosted-team-messenger-chat/"><img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit"/></a>
<a href="https://wordpress.org/"><img src="https://img.shields.io/badge/WordPress-21759B?style=for-the-badge&logo=wordpress&logoColor=white" alt="WordPress"/></a>
</p>

**📡 العتاد والراديو وإنترنت الأشياء** <img src="assets/n/20.svg" height="30" align="middle" alt="20"/>

<p>
<a href="https://ilia.ae/en/blog/digital/lilygo-t-connect-pro-esp32-firmware/"><img src="https://img.shields.io/badge/ESP32%20%C2%B7%20S3%20%C2%B7%20C6%20%C2%B7%20H2-E7352C?style=for-the-badge&logo=espressif&logoColor=white" alt="ESP32 · S3 · C6 · H2"/></a>
<a href="https://ilia.ae/en/blog/digital/ble-kz-esp32-presence-tracker/"><img src="https://img.shields.io/badge/ESP--IDF-E7352C?style=for-the-badge&logo=espressif&logoColor=white" alt="ESP-IDF"/></a>
<a href="https://ilia.ae/en/blog/digital/ble-kz-esp32-presence-tracker/"><img src="https://img.shields.io/badge/ESPHome-000000?style=for-the-badge&logo=esphome&logoColor=white" alt="ESPHome"/></a>
<a href="https://platformio.org"><img src="https://img.shields.io/badge/PlatformIO-F5822A?style=for-the-badge&logo=platformio&logoColor=white" alt="PlatformIO"/></a>
<a href="https://ilia.ae/en/blog/digital/ble-kz-esp32-presence-tracker/"><img src="https://img.shields.io/badge/Home%20Assistant-18BCF2?style=for-the-badge&logo=homeassistant&logoColor=white" alt="Home Assistant"/></a>
<a href="https://csa-iot.org/all-solutions/zigbee/"><img src="https://img.shields.io/badge/Zigbee-EB0443?style=for-the-badge&logo=zigbee&logoColor=white" alt="Zigbee"/></a>
<a href="https://www.bluetooth.com/"><img src="https://img.shields.io/badge/Bluetooth%20LE-0082FC?style=for-the-badge&logo=bluetooth&logoColor=white" alt="Bluetooth LE"/></a>
<a href="https://ilia.ae/en/blog/digital/lilygo-t-connect-pro-esp32-firmware/"><img src="https://img.shields.io/badge/LoRa%20%C2%B7%20Meshtastic-67EA94?style=for-the-badge" alt="LoRa · Meshtastic"/></a>
<a href="https://ilia.ae/en/projects/apple-homekey-pm3-reader/"><img src="https://img.shields.io/badge/Proxmark3-444444?style=for-the-badge" alt="Proxmark3"/></a>
<a href="https://www.nxp.com/products/:PN532"><img src="https://img.shields.io/badge/PN532%20NFC-444444?style=for-the-badge" alt="PN532 NFC"/></a>
<a href="https://ilia.ae/en/projects/apple-homekey-pm3-reader/"><img src="https://img.shields.io/badge/Aliro%20%C2%B7%20Apple%20Home%20Key-000000?style=for-the-badge&logo=apple&logoColor=white" alt="Aliro · Apple Home Key"/></a>
<a href="https://flipperzero.one/"><img src="https://img.shields.io/badge/Flipper%20Zero-FF8200?style=for-the-badge" alt="Flipper Zero"/></a>
<a href="https://greatscottgadgets.com/hackrf/"><img src="https://img.shields.io/badge/SDR%3A%20HackRF%2C%20RTL--SDR-333333?style=for-the-badge" alt="SDR: HackRF, RTL-SDR"/></a>
<a href="https://github.com/g4klx/MMDVMHost"><img src="https://img.shields.io/badge/DMR%20%C2%B7%20MMDVM-555555?style=for-the-badge" alt="DMR · MMDVM"/></a>
<a href="https://www.starlink.com"><img src="https://img.shields.io/badge/Starlink-000000?style=for-the-badge" alt="Starlink"/></a>
<a href="https://ilia.ae/en/blog/infosec/workstation-leaks-topology-kill-switch-gsm-gateway/"><img src="https://img.shields.io/badge/OpenWrt-00B5E2?style=for-the-badge&logo=openwrt&logoColor=white" alt="OpenWrt"/></a>
<a href="https://www.raspberrypi.com/"><img src="https://img.shields.io/badge/Raspberry%20Pi-A22846?style=for-the-badge&logo=raspberrypi&logoColor=white" alt="Raspberry Pi"/></a>
<a href="https://ilia.ae/en/blog/digital/ble-kz-esp32-presence-tracker/"><img src="https://img.shields.io/badge/M5Stack-E00000?style=for-the-badge" alt="M5Stack"/></a>
<a href="https://ilia.ae/en/blog/digital/lilygo-t-connect-pro-esp32-firmware/"><img src="https://img.shields.io/badge/LILYGO-333333?style=for-the-badge" alt="LILYGO"/></a>
<a href="https://ilia.ae/en/blog/digital/roshni-led-controller/"><img src="https://img.shields.io/badge/Teensy%204.1-6B8E23?style=for-the-badge" alt="Teensy 4.1"/></a>
</p>

**🤖 الذكاء الاصطناعي: ما أبنيه الآن** <img src="assets/n/27.svg" height="30" align="middle" alt="27"/>

<p>
<a href="https://claude.ai"><img src="https://img.shields.io/badge/Claude-D97757?style=for-the-badge&logo=claude&logoColor=white" alt="Claude"/></a>
<a href="https://www.claude.com/product/claude-code"><img src="https://img.shields.io/badge/Claude%20Code-D97757?style=for-the-badge&logo=claude&logoColor=white" alt="Claude Code"/></a>
<a href="https://docs.claude.com/"><img src="https://img.shields.io/badge/Claude%20API-D97757?style=for-the-badge&logo=anthropic&logoColor=white" alt="Claude API"/></a>
<a href="https://platform.openai.com"><img src="https://img.shields.io/badge/OpenAI%20API-412991?style=for-the-badge&logo=openai&logoColor=white" alt="OpenAI API"/></a>
<a href="https://platform.openai.com/docs/models"><img src="https://img.shields.io/badge/GPT--5%20%C2%B7%20GPT--4o-412991?style=for-the-badge&logo=openai&logoColor=white" alt="GPT-5 · GPT-4o"/></a>
<a href="https://openai.com/index/introducing-codex/"><img src="https://img.shields.io/badge/OpenAI%20Codex-412991?style=for-the-badge&logo=openai&logoColor=white" alt="OpenAI Codex"/></a>
<a href="https://github.com/features/copilot"><img src="https://img.shields.io/badge/GitHub%20Copilot-000000?style=for-the-badge&logo=githubcopilot&logoColor=white" alt="GitHub Copilot"/></a>
<a href="https://cursor.com/"><img src="https://img.shields.io/badge/Cursor-000000?style=for-the-badge" alt="Cursor"/></a>
<a href="https://deepmind.google/technologies/gemini/"><img src="https://img.shields.io/badge/Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Gemini"/></a>
<a href="https://ilia.ae/en/blog/mindguide/"><img src="https://img.shields.io/badge/DeepSeek-4D6BFE?style=for-the-badge&logo=deepseek&logoColor=white" alt="DeepSeek"/></a>
<a href="https://x.ai/"><img src="https://img.shields.io/badge/Grok-000000?style=for-the-badge" alt="Grok"/></a>
<a href="https://github.com/QwenLM/Qwen3"><img src="https://img.shields.io/badge/Qwen-615CED?style=for-the-badge" alt="Qwen"/></a>
<a href="https://ollama.com/"><img src="https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white" alt="Ollama"/></a>
<a href="https://modelcontextprotocol.io/"><img src="https://img.shields.io/badge/MCP-191919?style=for-the-badge" alt="MCP"/></a>
<a href="https://github.com/modelcontextprotocol/go-sdk"><img src="https://img.shields.io/badge/MCP%20servers%20in%20Go-00ADD8?style=for-the-badge&logo=go&logoColor=white" alt="MCP servers in Go"/></a>
<a href="https://github.com/modelcontextprotocol"><img src="https://img.shields.io/badge/Agent%20memory%20%C2%B7%20Hindsight-3A3A3A?style=for-the-badge" alt="Agent memory · Hindsight"/></a>
<a href="https://agents.md/"><img src="https://img.shields.io/badge/Agent%20skills%20%C2%B7%20AGENTS.md-3A3A3A?style=for-the-badge" alt="Agent skills · AGENTS.md"/></a>
<a href="https://github.com/ilia-ae"><img src="https://img.shields.io/badge/OpenClaw%20agents-2B2A28?style=for-the-badge" alt="OpenClaw agents"/></a>
<a href="https://github.com/paperclipai/paperclip"><img src="https://img.shields.io/badge/Paperclip-555555?style=for-the-badge" alt="Paperclip"/></a>
<a href="https://github.com/BerriAI/litellm"><img src="https://img.shields.io/badge/LiteLLM-3A3A3A?style=for-the-badge" alt="LiteLLM"/></a>
<a href="https://github.com/pgvector/pgvector"><img src="https://img.shields.io/badge/RAG%20%C2%B7%20pgvector-336791?style=for-the-badge" alt="RAG · pgvector"/></a>
<a href="https://qdrant.tech"><img src="https://img.shields.io/badge/Qdrant-DC244C?style=for-the-badge&logo=qdrant&logoColor=white" alt="Qdrant"/></a>
<a href="https://developer.nvidia.com/cuda-toolkit"><img src="https://img.shields.io/badge/CUDA-76B900?style=for-the-badge&logo=nvidia&logoColor=white" alt="CUDA"/></a>
<a href="https://www.nvidia.com/en-us/design-visualization/rtx-pro-6000/"><img src="https://img.shields.io/badge/RTX%20PRO%206000%20Blackwell%20node-76B900?style=for-the-badge&logo=nvidia&logoColor=white" alt="RTX PRO 6000 Blackwell node"/></a>
<a href="https://github.com/NVIDIA/nvidia-container-toolkit"><img src="https://img.shields.io/badge/NVIDIA%20Container%20Toolkit-76B900?style=for-the-badge&logo=nvidia&logoColor=white" alt="NVIDIA Container Toolkit"/></a>
<a href="https://ilia.ae/en/blog/digital/home-assistant-config-smart-home-custom-components/"><img src="https://img.shields.io/badge/Frigate-1F6FEB?style=for-the-badge" alt="Frigate"/></a>
<a href="https://opencv.org/"><img src="https://img.shields.io/badge/Computer%20vision%20%C2%B7%20OCR-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="Computer vision · OCR"/></a>
</p>

<a href="https://ilia.ae/en/blog/digital/ai-agent-boundary-in-code/"><img src="assets/ai.ar.svg" alt="محرّك ذكاء اصطناعي خاص: العتاد والخدمات والبرمجيات والمستخدمون. وفوقه: وكلاء يديرون البنية التحتية والاتصالات؛ وفريق أحمر ذاتي يهاجم خدماتنا ويكشف الثغرات؛ وتنظيم عمل قسم تقنية المعلومات بالذكاء الاصطناعي." width="100%"/></a>

<sub>تقود كل شارة إلى مقالي عن الموضوع إن وُجد، وإلا إلى صفحة المشروع.</sub>

</details>

<a name="writing"></a>

### أحدث المقالات

<!-- BLOG-POST-LIST:START -->
<p align="center">
<a href="https://ilia.ae/en/blog/finance/interbank-matching-platform-sme-rejections/"><img src="assets/posts/ar-a90181a34c.svg" alt="One bank’s rejection, another bank’s lead: building an interbank matching platform for SMEs" width="49%"/></a>
<a href="https://ilia.ae/en/blog/manager/risk-matrix-board-question/"><img src="assets/posts/ar-3bc6fee375.svg" alt="A risk matrix can’t answer the question your board actually asks" width="49%"/></a>
</p>
<p align="center">
<a href="https://ilia.ae/en/blog/manager/corporate-culture-and-automation/"><img src="assets/posts/ar-be1f26eca1.svg" alt="Expensive IT systems don’t prevent failures: corporate culture and automation" width="49%"/></a>
<a href="https://ilia.ae/en/blog/digital/asterisk-monitoring-homer-sip-agent-part-2/"><img src="assets/posts/ar-865f6410e2.svg" alt="Asterisk Monitoring with Homer: SIP Agent, Part 2" width="49%"/></a>
</p>
<p align="center">
<a href="https://ilia.ae/en/blog/infosec/latin-america-regulations-for-tech-companies/"><img src="assets/posts/ar-b3740b5557.svg" alt="Latin America regulations for tech companies: Brazil, Mexico, Colombia, Chile, Argentina and Peru" width="49%"/></a>
<a href="https://ilia.ae/en/blog/infosec/russia-regulations-for-tech-companies/"><img src="assets/posts/ar-91657425e9.svg" alt="Russia regulations for tech companies: 152-FZ, critical infrastructure, e-documents, signatures and the Bank of Russia" width="49%"/></a>
</p>
<!-- BLOG-POST-LIST:END -->

<sub><a href="https://ilia.ae/blog/">كل المقالات ←</a> · تُحدَّث يوميًا من موجز RSS للموقع، والمقالات باللغة الإنجليزية</sub>

<a name="products"></a>

### المنتجات

<p align="center">
<a href="https://mayday.software/"><img src="assets/products/mayday.ar.svg" alt="mayday.software: مساعد صوتي بالذكاء الاصطناعي يرشد كل موظف خلال إجراءات العمل لحظة بلحظة" width="49%"/></a>
<a href="https://mirador.mayday.software/"><img src="assets/products/mirador.ar.svg" alt="MIRADOR: تقرير أسبوعي مستقل عن التطوير: هل يعمل، هل يتقدّم، وبأي سرعة" width="49%"/></a>
</p>
<p align="center">
<a href="https://tg.ilia.ae/"><img src="assets/products/netcheck.ar.svg" alt="Netcheck: تدقيق الاتصال: IP وDNS والحجب وتسريبات WebRTC وDNS والبصمة، كل ذلك في المتصفح" width="49%"/></a>
<a href="https://monolith.plus/"><img src="assets/products/monolith.ar.svg" alt="Monolith Plus: سحابة خاصة آمنة: محيط معزول، أسطح مكتب افتراضية، اتصالات محمية، زر طوارئ" width="49%"/></a>
</p>

<a name="open-source"></a>

### مشاريعي مفتوحة المصدر

<p align="center">
<a href="https://ilia.ae/en/blog/infosec/vault-approver-vaultwarden-login/"><img src="assets/cards/vaultwarden.ar.svg" alt="vaultwarden: الموافقة على تسجيل الدخول إلى Vaultwarden من الهاتف، بتوقيع من طرف إلى طرف. iOS وAndroid." width="49%"/></a>
<a href="https://ilia.ae/en/blog/infosec/wireguard-yubikey-manager-hardware-backed-vpn-security/"><img src="assets/cards/wg-yubikey-manager.ar.svg" alt="wg-yubikey-manager: تطبيق macOS يفتح إعدادات WireGuard بلمسة مفتاح YubiKey." width="49%"/></a>
</p>
<p align="center">
<a href="https://ilia.ae/en/blog/digital/prove-authorship-keep-rights-court/"><img src="assets/cards/deposit.mayday.software.ar.svg" alt="deposit.mayday.software: إثبات تأليف الشيفرة المصدرية: طوابع زمنية تشفيرية مثبّتة على Bitcoin وBase." width="49%"/></a>
<a href="https://ilia.ae/en/blog/infosec/fb-agent-fluent-bit-linux-go/"><img src="assets/cards/fb-agent.ar.svg" alt="fb-agent: مدير Fluent Bit في ملف تنفيذي واحد لجمع السجلات على Linux، متوافق مع VictoriaLogs." width="49%"/></a>
</p>
<p align="center">
<a href="https://ilia.ae/en/projects/apple-homekey-pm3-reader/"><img src="assets/cards/aliro-mayday.ar.svg" alt="aliro-mayday: وحدة تحكم في الدخول Aliro عبر NFC على ESP32-S3 وPN532، تُهيّأ عبر Matter." width="49%"/></a>
<a href="https://ilia.ae/en/blog/digital/klipsch-flexus-home-assistant-integration/"><img src="assets/cards/klipsch_flexus.ar.svg" alt="klipsch_flexus: تكامل Home Assistant لمكبّر الصوت Klipsch Flexus CORE 300." width="49%"/></a>
</p>

<a name="stats"></a>

### إحصاءات GitHub

<p align="center"><a href="https://github.com/ilia-ae"><img src="assets/stats.ar.svg" alt="إحصاءات GitHub: المساهمات خلال عام، أيام النشاط، أطول سلسلة، أفضل أسبوع، المستودعات العامة، النجوم" width="760"/></a></p>

</div>
