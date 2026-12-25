# Chrome Extensions MV3 Security & Permission Audit (Dec 2026): Analyzing Live `manifest.json` Blast Radius Across 30 Flagship Extensions (`311.6M` Combined Installs)

- **Captured:** `2026-12-25T13:11:16Z`
- **Sample:** `30` widely installed Chrome Web Store extensions (`311,600,000` combined reported users; `30/30` live `manifest.json` payloads parsed cleanly)
- **Engine:** `r7lab/app-extension-store-scraper` (pure-Python async HTTP extractor parsing Chrome Web Store embedded `ds:0` `manifest.json` payloads, zero headless browser, `53–54 MB` peak RAM, `4.09s` total wall-clock for all 30 extensions)
- **Live Free Auditor & 30 Instant SSR Per-Extension Reports:** [https://r7ai.xyz/ext](https://r7ai.xyz/ext)
- **Raw Machine-Readable Census JSON:** [https://r7ai.xyz/ext/api/census](https://r7ai.xyz/ext/api/census)

---

## Executive Summary

Chrome's Manifest V3 (MV3) transition is effectively complete among flagship extensions: **100% (`30/30`)** of the audited cohort run `manifest_version: 3` with a `background.service_worker` and **zero (`0/30`)** remain on legacy MV2. Yet MV3's architectural shift away from persistent background pages and blocking `webRequest` did **not** meaningfully shrink the install-time permission blast radius of top browser extensions:

| Metric | Empirical Result (`2026-12-25`) | Combined Installs Covered | Notes |
| :--- | :---: | :---: | :--- |
| **Extensions Audited / Parsed** | **30 / 30 (100.0%)** | `311.6M` | Mean CWS rating `3.90` (`range 1.75–4.91`) |
| **Manifest V3 (`manifest_version: 3`)** | **30 / 30 (100.0%)** | `311.6M` (`100.0%`) | `30/30` declare `background.service_worker`; `0/30` MV2 |
| **HIGH Install-Time Risk Surface** | **26 / 30 (86.7%)** | `294.6M` (`94.5%`) | `>=1` critical flag or `>=3` high-risk flags |
| **MEDIUM Install-Time Risk Surface** | **1 / 30 (3.3%)** | `2.0M` (`0.6%`) | `OneTab` (`tabs` only; `0` install-time host permissions) |
| **LOW Install-Time Risk Surface** | **3 / 30 (10.0%)** | `15.0M` (`4.8%`) | `GoFullPage` (`11M`), `Momentum` (`2M`), `SponsorBlock` (`2M`) |
| **Broad All-Site Access (`<all_urls>` / `*://*/*` / `http(s)://*/*`)** | **23 / 30 (76.7%)** | `288.1M` (`92.5%`) | `21/30` (`249.1M`) in `host_permissions`; `19/30` in `content_scripts` |
| **Programmatic Code Injection (`scripting`)** | **24 / 30 (80.0%)** | — | Second most common permission after `storage` (`29/30`, `96.7%`) |
| **`externally_connectable` Surface** | **7 / 30 (23.3%)** | `159.8M` (`51.3%`) | AdBlock, Adblock Plus, Grammarly, MetaMask, Loom, Scribe, Rabby |
| **Optional High-Risk Permissions Declared** | **13 / 30 (43.3%)** | — | Includes `4` optional `nativeMessaging` & `3` optional `<all_urls>`/`*://*/*` |
| **Verified CWS Domain Badge** | **25 / 30 (83.3%)** | `266.6M` (`85.6%`) | `5/30` (`45.0M` users) lack CWS verified-domain badge; `30/30` list dev email |
| **High-Risk Flags per Extension** | **Mean `4.07` / Median `4`** | — | Range `0–9` flags (mean `8.03` install-time API permissions, range `2–17`) |

> **Important Nuance — Permission Blast Radius Is Not Maliciousness:**  
> A `HIGH` rating in this report does **not** mean an extension is malicious or poorly engineered. Legitimate password managers (`1Password`, `Bitwarden`, `NordPass`, `LastPass`, `Dashlane`) and userscript engines (`Tampermonkey`) inherently require broad host access and sensitive browser APIs to function across arbitrary login forms and web apps. What these flags empirically quantify is **supply-chain blast radius**: because Chrome silently auto-updates extensions without re-prompting users when permissions were already granted at install time, a compromised publisher account, hijacked CI/CD release token, or malicious ownership transfer on any of these `26` extensions immediately inherits full read/write DOM, network-observation, or cookie-access capabilities across millions of enterprise and consumer browsers.

---

## Dangerous Permission & Broad Host Prevalence (`N = 30`)

Every install-time `permissions`, `host_permissions`, and `content_scripts[].matches` token was normalized and audited across all 30 live manifests. Below is the complete prevalence breakdown of the top flagged capabilities and combined user exposure:

| Flag / Capability | Extensions (`N=30`) | Cohort % | Combined Users Exposed | Security Implication Under Compromise |
| :--- | :---: | :---: | ---: | :--- |
| **`tabs`** | **17 / 30** | `56.7%` | `207.5M` | Read URLs, page titles, and open-tab inventory across all windows |
| **`<all_urls>`** | **15 / 30** | `50.0%` | `243.8M` | Unrestricted read/write host or content-script match across all origins |
| **`webRequest`** | **15 / 30** | `50.0%` | `182.8M` | Observe live HTTP(S) request metadata, URLs, and headers across matching hosts |
| **`https://*/*`** | **14 / 30** | `46.7%` | `192.1M` | Unrestricted access across all HTTPS origins |
| **`http://*/*`** | **13 / 30** | `43.3%` | `185.1M` | Unrestricted access across all plaintext HTTP origins |
| **`cookies`** | **11 / 30** | `36.7%` | `91.0M` | Read/write session cookies (including `HttpOnly` cookies) on permitted hosts |
| **`webNavigation`** | **9 / 30** | `30.0%` | `154.5M` | Real-time navigation lifecycle tracking across top-level tabs and iframes |
| **`declarativeNetRequestWithHostAccess`** | **6 / 30** | `20.0%` | `126.5M` | Modify/redirect/strip HTTP headers (e.g., CSP, CORS, cookies) on permitted hosts |
| **`privacy`** | **3 / 30** | `10.0%` | `18.0M` | Alter browser-wide privacy, network prediction, and autofill settings |
| **`*://*/*`** | **3 / 30** | `10.0%` | `13.3M` | Scheme-wildcard match covering both HTTP and HTTPS origins |
| **`file:///*`** | **3 / 30** | `10.0%` | `8.3M` | Local filesystem URL match (`Bitwarden`, `Redux DevTools`, `JSON Viewer Pro`) |
| **`userScripts`** | **2 / 30** | `6.7%` | `33.0M` | Execute dynamic user-supplied JavaScript in isolated/page worlds (`uBlock Origin Lite`, `Tampermonkey`) |
| **`clipboardWrite`** | **2 / 30** | `6.7%` | `19.0M` | Silent clipboard overwrite (e.g., crypto-address swapping if abused) |
| **`webRequestBlocking`** | **1 / 30** | `3.3%` | `12.0M` | Synchronous request interception/modification (`Tampermonkey`; enterprise-policy gated in MV3) |
| **`ws://*/*` & `wss://*/*`** | **1 / 30** | `3.3%` | `11.0M` | Unrestricted WebSocket scheme access (`MetaMask`) |
| **`desktopCapture` & `tabCapture`** | **1 / 30** | `3.3%` | `8.0M` | Capture arbitrary OS screens, windows, and tab audio/video (`Loom`) |
| **`clipboardRead`** | **1 / 30** | `3.3%` | `7.0M` | Silent clipboard reading (`Bitwarden`; optional on `Grammarly`, `MetaMask`, `NordPass`) |
| **`management`** | **1 / 30** | `3.3%` | `7.0M` | Enumerate, disable, or uninstall other browser extensions (`1Password`; optional on `AdBlock`/`ABP`) |
| **`nativeMessaging`** | **1 / 30** | `3.3%` | `7.0M` | Bridge browser extension context to local OS native binaries (`1Password`; optional on `4` others) |
| **`ftp://*/*`** | **1 / 30** | `3.3%` | `0.3M` | Legacy FTP URL pattern match (`JSON Viewer Pro`) |

*Baseline non-flagged MV3 permissions across the 30 manifests:* `storage` (`29/30`, `96.7%`), `scripting` (`24/30`, `80.0%`), `alarms` (`17/30`, `56.7%`), `contextMenus` (`17/30`, `56.7%`), `unlimitedStorage` (`14/30`, `46.7%`), `offscreen` (`14/30`, `46.7%`), `activeTab` (`11/30`, `36.7%`), `notifications` (`10/30`, `33.3%`), `idle` (`7/30`, `23.3%`), and `sidePanel` (`6/30`, `20.0%`).

---

## Functional Cohort Breakdown

Grouping the 30 extensions by real-world product category shows that permission density is driven heavily by architectural class — not developer negligence — while still exposing sharp variance *within* the same category:

| Functional Cohort | Extensions | Combined Users | `HIGH` Risk | Mean High-Risk Flags | Cohort Members |
| :--- | :---: | ---: | :---: | :---: | :--- |
| **Password Managers** | 5 | `33.0M` | `5 / 5` | **`7.20`** | 1Password (`9`), Bitwarden (`9`), NordPass (`6`), LastPass (`6`), Dashlane (`6`) |
| **Ad Blockers** | 3 | `123.0M` | `3 / 3` | **`5.33`** | AdBlock (`7`), Adblock Plus (`7`), uBlock Origin Lite (`2`) |
| **Crypto Wallets** | 3 | `15.8M` | `3 / 3` | **`4.67`** | MetaMask (`6`), Phantom (`4`), Rabby Wallet (`4`) |
| **DevTools & Userscripts** | 6 | `25.3M` | `6 / 6` | **`4.50`** | Tampermonkey (`9`), Wappalyzer (`5`), JSON Viewer Pro (`5`), Redux DevTools (`4`), React DevTools (`2`), ColorZilla (`2`) |
| **Productivity, AI & Media** | 13 | `114.5M` | `9 / 13` | **`2.23`** | Loom (`6`), Grammarly (`5`), DeepL (`4`), Keepa (`3`), Scribe (`3`), Todoist (`3`), Dark Reader (`2`), Google Translate (`1`), Notion Clipper (`1`), OneTab (`1`, `MEDIUM`), GoFullPage (`0`, `LOW`), Momentum (`0`, `LOW`), SponsorBlock (`0`, `LOW`) |

---

## Key Empirical Findings

### 1. Why Legitimate Utilities Still Carry Massive Supply-Chain Blast Radius

Three well-known, legitimate extensions tie for the highest install-time flag count (**`9` flags each**):

- **[Tampermonkey](https://r7ai.xyz/ext/chrome/dhdgffkkebhmkfjojejmpbldmpobfkfo)** (`12M` users, `17` API permissions, `9` flags): The sole extension in the census declaring `webRequestBlocking` (which MV3 restricts to enterprise force-installed policies, though kept in the manifest for policy-managed deployments) alongside `userScripts`, `cookies`, `tabs`, `webRequest`, `webNavigation`, `clipboardWrite`, `declarativeNetRequestWithHostAccess`, and `<all_urls>`. Running arbitrary user-authored scripts on arbitrary sites is literally Tampermonkey's product — which is why Chrome gates `chrome.userScripts` behind explicit user opt-in.
- **[1Password](https://r7ai.xyz/ext/chrome/aeblfdkhhhdcdjpifhhbdiojplfjncoa)** (`7M` users, `15` permissions, `9` flags) and **[Bitwarden](https://r7ai.xyz/ext/chrome/nngceckbapebfimnlniiiahkandclblb)** (`7M` users, `16` permissions, `9` flags): Password managers legitimately require all-site host access to detect login/passkey forms, `webRequestAuthProvider` for HTTP Basic/Digest auth prompts, `nativeMessaging` for desktop-app biometric unlock (install-time on `1Password`, deferred to `optional_permissions` on `Bitwarden` and `Dashlane`), `privacy` to suppress Chrome's competing built-in password manager, and clipboard APIs for one-click TOTP/password copy.

**The defensive takeaway:** Enterprises should not blindly ban password managers or userscript engines for having `HIGH` static flags — instead, treat high-flag extensions as **Tier-0 privileged identities** requiring explicit Chrome Enterprise `ExtensionInstallAllowlist` pinning, version-change monitoring, and publisher-transfer alerts. Recent industry incidents (such as the December 2024 OAuth-phishing wave that hijacked dozens of Chrome Web Store publisher accounts) demonstrated that attackers specifically target already-installed extensions carrying `<all_urls>`, `cookies`, and `scripting` because malicious updates deploy silently with **zero new browser permission prompts**.

### 2. The Ad-Blocker Architectural Split: `uBlock Origin Lite` (`2` Flags) vs `AdBlock` / `Adblock Plus` (`7` Flags)

One of the sharpest same-category contrasts in the entire dataset sits inside the `123M`-user ad-blocker cohort:

- **[AdBlock](https://r7ai.xyz/ext/chrome/gighmmpiobklfepjocnamgkkbiglidom)** (`63M` users, `79.56 MiB`) and **[Adblock Plus](https://r7ai.xyz/ext/chrome/cfhdojbkjhnklbpkdaibdccddilifddb)** (`39M` users, `77.31 MiB`) ship near-identical eyeo-ecosystem manifests carrying **`7` install-time high-risk flags** (`declarativeNetRequestWithHostAccess`, `tabs`, `webNavigation`, `webRequest`, `<all_urls>`, `http://*/*`, `https://*/*`), **`externally_connectable: true`**, `15–16` `content_script_matches`, and `optional_permissions: ["management"]`. Together they account for `102M` installs and the two largest package footprints in the census (`79.56 MiB` and `77.31 MiB`).
- **[uBlock Origin Lite](https://r7ai.xyz/ext/chrome/ddkjiahejlhfcafbddmgiahcphecmpfh)** (`21M` users, `8.99 MiB`) declares only **`2` high-risk flags** (`userScripts`, `<all_urls>`), uses plain `declarativeNetRequest` (rather than `declarativeNetRequestWithHostAccess`), declares **`0` static `content_scripts`**, **`externally_connectable: false`**, and omits `tabs`, `webRequest`, `webNavigation`, `cookies`, and `management`. While `<all_urls>` and `userScripts` still place it in the `HIGH` bucket under strict static rules, its API surface is dramatically narrower than legacy ad blockers nearly `9×` its bundle size.

### 3. The Least-Privilege Blueprint: Optional Permission Deferral & Domain Scoping

Four extensions prove that multi-million-user utilities can keep install-time attack surface near zero by pairing `activeTab` with `optional_permissions` / `optional_host_permissions`:

- **[GoFullPage](https://r7ai.xyz/ext/chrome/fdpohaocaechififmbbbbbknoalclacl)** (`11M` users, `4.91★` — highest rating in the census, `896 KiB`, **`LOW`**, **`0` install-time flags**): Core full-page capture runs solely on `activeTab`, `scripting`, `storage`, and `unlimitedStorage`, with `0` install-time `host_permissions` and `0` static `content_scripts`. Broad privileges (`tabs`, `webNavigation`, `<all_urls>`, `file://*/*`) are deferred to optional opt-in requests.
- **[Momentum](https://r7ai.xyz/ext/chrome/laookkfknpbbblfpciffpaejjkokdgca)** (`2M` users, **`LOW`**, **`0` install-time flags**): Requests only `3` install-time permissions (`offscreen`, `unlimitedStorage`, `idle`) and `0` install-time `host_permissions`, deferring `10` optional API permissions and `file:///*` / `*://*/*` until users explicitly enable integrations.
- **[SponsorBlock for YouTube](https://r7ai.xyz/ext/chrome/mnjggcdmjocbbbhaepdhchncahnbgone)** (`2M` users, **`LOW`**, **`0` install-time flags**): Strictly scopes install-time `host_permissions` to `https://*.youtube.com/*` and `https://sponsor.ajay.app/*`, leaving `*://*/*` strictly optional (for custom Invidious/Piped instances).
- **[OneTab](https://r7ai.xyz/ext/chrome/chphlpgkkbolifaimnlloiipkdnihall)** (`2M` users, **`MEDIUM`**, **`1` flag: `tabs`**): Zero install-time `host_permissions` and zero `content_scripts` — only `https://www.one-tab.com/*` as an optional host.

Even within the `HIGH` bucket, strict domain scoping visibly reduces cross-origin exposure:
- **[Notion Web Clipper](https://r7ai.xyz/ext/chrome/knheggckgoiihginacbkhaalnibhilkk)** (`1M` users, `1` flag: `cookies`) uses `activeTab` and restricts `host_permissions` exclusively to `*.notion.so` / `*.notion.com` — proving a web clipper does not need `<all_urls>`.
- **[Keepa](https://r7ai.xyz/ext/chrome/neebplgakaahbhdphmkckjjcegoiijjo)** (`5M` users, `87.1 KiB` — smallest bundle in the census, `3` flags) restricts `host_permissions` exclusively to `15` Amazon & Keepa storefronts rather than wildcarding all origins.
- **[Todoist for Chrome](https://r7ai.xyz/ext/chrome/jldhpllghnbhlbpcmnajkpdmadaolakh)** (`500K` users, `3` flags) scopes `host_permissions` strictly to `*.todoist.com` and `mail.google.com`.

Contrast those with classic over-scoping:
- **[JSON Viewer Pro](https://r7ai.xyz/ext/chrome/eifflpmocdbdmepbjaopkkhbfmdgijcc)** (`300K` users, `477 KiB`, solo Gmail developer) requests only `2` API permissions (`contextMenus`, `storage`), yet declares **`5` wildcard URL patterns** (`*://*/*`, `http://*/*`, `https://*/*`, `ftp://*/*`, `file:///*`) across `host_permissions` and `content_scripts` — giving a passive JSON formatter persistent DOM access to every intranet, local file, and authenticated web app.
- **[Google Translate](https://r7ai.xyz/ext/chrome/aapbdbdomjkkjkaonfhkkikfgjllcleb)** (`35M` users, `1` flag) declares `0` `host_permissions` and uses `activeTab`, yet still injects a static content script into `<all_urls>` across every page load.

### 4. Secondary Surfaces Often Missed by Store Badges: `externally_connectable`, Crypto Wallets, `cookies` + Capture & Unverified Publishers

- **`externally_connectable` (`7/30`, `23.3%`, `159.8M` combined users):** `AdBlock`, `Adblock Plus`, `Grammarly`, `MetaMask`, `Loom`, `Scribe`, and `Rabby Wallet` expose message listeners reachable directly from external web origins. Any origin validation bug or XSS on a whitelisted companion domain can bridge directly into the extension's privileged background service worker.
- **Crypto Wallets (`3/30`, `15.8M` combined users):** **[MetaMask](https://r7ai.xyz/ext/chrome/nkbihfbeogaeaoehlefnkodbefgpgknn)** (`11M`, `6` flags), **[Phantom](https://r7ai.xyz/ext/chrome/bfnaelmomeimhlpmgjnjophhpkkoljpa)** (`4M`, `4` flags), and **[Rabby Wallet](https://r7ai.xyz/ext/chrome/acmacodkjbdgmoleebolmdjonilkdbch)** (`800K`, `4` flags) all inject content scripts on `http://*/*`, `https://*/*`, and `file://*/*` (to expose Web3 providers to dApps) plus `webRequest`. MetaMask additionally declares `cookies`, `ws://*/*`, `wss://*/*`, `http://localhost:8545/`, `externally_connectable`, and optional `clipboardRead`.
- **Cross-Site `cookies` + Screen/System Telemetry:** `11/30` (`91.0M` installs) request install-time `cookies` access, including AI/productivity tools with broad `<all_urls>` or `http(s)://*/*` scope (`Grammarly` `37M` with `115` explicit `content_script_matches`, `Loom` `8M` combining `desktopCapture` + `tabCapture` + `system.cpu`/`memory`/`display`, `DeepL` `4M`, `Wappalyzer` `3M`, and `Scribe` `1M`).
- **OS Sandbox Escape Path (`nativeMessaging`, `5/30` total):** Declared at install time by `1Password` (`7M`) and in `optional_permissions` by `Grammarly` (`37M`), `Bitwarden` (`7M`), `DeepL` (`4M`), and `Dashlane` (`1M`).
- **Unverified Chrome Web Store Domain Badges (`5/30`, `45.0M` users):** `uBlock Origin Lite` (`21M`), `NordPass` (`10M`), `LastPass` (`8M`), `React Developer Tools` (`5M`), and `Redux DevTools` (`1M`) do not display a verified publisher domain on their CWS listing (even though `30/30` publish a developer contact email). Enterprise allowlists should pin by **32-character extension ID**, never by display name or verified-badge presence alone.

---

## Complete 30-Extension Empirical Security Audit Table (`2026-12-25`)

Sorted by **install-time high-risk flag count (descending)**, then **reported user count (descending)**, then **name**. Every extension links directly to its live interactive SSR report at `https://r7ai.xyz/ext/chrome/<id>` (showing full permissions, optional permissions, host patterns, content-script matches, and developer metadata).

| # | Extension (Live Interactive Report) | Users | Risk | Flags | Install-Time High-Risk Flags | Optional High-Risk | Ext-Conn | Verified Domain |
| :-: | :--- | ---: | :---: | :-: | :--- | :--- | :---: | :---: |
| 1 | [Tampermonkey](https://r7ai.xyz/ext/chrome/dhdgffkkebhmkfjojejmpbldmpobfkfo) | 12M | **HIGH** | 9 | `tabs`, `webNavigation`, `webRequest`, `webRequestBlocking`, `clipboardWrite`, `cookies`, `declarativeNetRequestWithHostAccess`, `userScripts`, `<all_urls>` | — | No | Yes |
| 2 | [1Password – Password Manager](https://r7ai.xyz/ext/chrome/aeblfdkhhhdcdjpifhhbdiojplfjncoa) | 7M | **HIGH** | 9 | `management`, `nativeMessaging`, `privacy`, `tabs`, `webNavigation`, `webRequest`, `declarativeNetRequestWithHostAccess`, `<all_urls>`, `https://*/*` | — | No | Yes |
| 3 | [Bitwarden Password Manager](https://r7ai.xyz/ext/chrome/nngceckbapebfimnlniiiahkandclblb) | 7M | **HIGH** | 9 | `clipboardRead`, `clipboardWrite`, `tabs`, `webNavigation`, `webRequest`, `https://*/*`, `http://*/*`, `*://*/*`, `file:///*` | `nativeMessaging`, `privacy` | No | Yes |
| 4 | [AdBlock — block ads across the web](https://r7ai.xyz/ext/chrome/gighmmpiobklfepjocnamgkkbiglidom) | 63M | **HIGH** | 7 | `declarativeNetRequestWithHostAccess`, `tabs`, `webNavigation`, `webRequest`, `<all_urls>`, `http://*/*`, `https://*/*` | `management` | Yes | Yes |
| 5 | [Adblock Plus - free ad blocker](https://r7ai.xyz/ext/chrome/cfhdojbkjhnklbpkdaibdccddilifddb) | 39M | **HIGH** | 7 | `declarativeNetRequestWithHostAccess`, `tabs`, `webNavigation`, `webRequest`, `<all_urls>`, `http://*/*`, `https://*/*` | `management` | Yes | Yes |
| 6 | [MetaMask](https://r7ai.xyz/ext/chrome/nkbihfbeogaeaoehlefnkodbefgpgknn) | 11M | **HIGH** | 6 | `webRequest`, `cookies`, `http://*/*`, `https://*/*`, `ws://*/*`, `wss://*/*` | `clipboardRead` | Yes | Yes |
| 7 | [NordPass® Password Manager & Digital Vault](https://r7ai.xyz/ext/chrome/eiaeiblijfjekdanodkjadfinkhbfgcd) | 10M | **HIGH** | 6 | `privacy`, `tabs`, `webNavigation`, `webRequest`, `http://*/*`, `https://*/*` | `clipboardRead`, `clipboardWrite` | No | No |
| 8 | [LastPass: Free Password Manager](https://r7ai.xyz/ext/chrome/hdokiejnpimakedhajhdlcegeplioahd) | 8M | **HIGH** | 6 | `tabs`, `webNavigation`, `webRequest`, `cookies`, `http://*/*`, `https://*/*` | `privacy`, `clipboardWrite` | No | No |
| 9 | [Loom – Screen Recorder & Screen Capture](https://r7ai.xyz/ext/chrome/liecbddmkiiihnedobmlmillhodjkdmb) | 8M | **HIGH** | 6 | `cookies`, `desktopCapture`, `tabCapture`, `webNavigation`, `webRequest`, `<all_urls>` | — | Yes | Yes |
| 10 | [Dashlane — Password Manager](https://r7ai.xyz/ext/chrome/fdjamakpfbbddfjaooikfcpapjohcfmg) | 1M | **HIGH** | 6 | `cookies`, `privacy`, `tabs`, `webRequest`, `http://*/*`, `https://*/*` | `nativeMessaging` | No | Yes |
| 11 | [Grammarly: AI Writing Assistant and Grammar Checker App](https://r7ai.xyz/ext/chrome/kbfnbcaeplbcioakkpcpgfkobkghlhen) | 37M | **HIGH** | 5 | `tabs`, `cookies`, `http://*/*`, `https://*/*`, `<all_urls>` | `nativeMessaging`, `clipboardRead` | Yes | Yes |
| 12 | [Wappalyzer - Technology profiler](https://r7ai.xyz/ext/chrome/gppongmhjkpfnbhagpmjfkannfbllamg) | 3M | **HIGH** | 5 | `cookies`, `tabs`, `webRequest`, `http://*/*`, `https://*/*` | — | No | Yes |
| 13 | [JSON Viewer Pro](https://r7ai.xyz/ext/chrome/eifflpmocdbdmepbjaopkkhbfmdgijcc) | 300K | **HIGH** | 5 | `*://*/*`, `http://*/*`, `https://*/*`, `ftp://*/*`, `file:///*` | — | No | Yes |
| 14 | [DeepL: translate and write with AI](https://r7ai.xyz/ext/chrome/cofdbpoegempjloogbagkncekinflcnj) | 4M | **HIGH** | 4 | `tabs`, `webRequest`, `cookies`, `<all_urls>` | `nativeMessaging` | No | Yes |
| 15 | [Phantom](https://r7ai.xyz/ext/chrome/bfnaelmomeimhlpmgjnjophhpkkoljpa) | 4M | **HIGH** | 4 | `tabs`, `webRequest`, `http://*/*`, `https://*/*` | — | No | Yes |
| 16 | [Redux DevTools](https://r7ai.xyz/ext/chrome/lmhkpmbekcpmknklioeibfkpmmfibljd) | 1M | **HIGH** | 4 | `file:///*`, `http://*/*`, `https://*/*`, `<all_urls>` | — | No | No |
| 17 | [Rabby Wallet](https://r7ai.xyz/ext/chrome/acmacodkjbdgmoleebolmdjonilkdbch) | 800K | **HIGH** | 4 | `webRequest`, `<all_urls>`, `http://*/*`, `https://*/*` | — | Yes | Yes |
| 18 | [Keepa - Amazon Price Tracker](https://r7ai.xyz/ext/chrome/neebplgakaahbhdphmkckjjcegoiijjo) | 5M | **HIGH** | 3 | `declarativeNetRequestWithHostAccess`, `cookies`, `webRequest` | — | No | Yes |
| 19 | [Scribe: AI Documentation, SOPs & Process Intelligence](https://r7ai.xyz/ext/chrome/okfkdaglfjjjfefdcppliegebpoegaii) | 1M | **HIGH** | 3 | `cookies`, `tabs`, `<all_urls>` | — | Yes | Yes |
| 20 | [Todoist for Chrome: Planner & Calendar](https://r7ai.xyz/ext/chrome/jldhpllghnbhlbpcmnajkpdmadaolakh) | 500K | **HIGH** | 3 | `tabs`, `declarativeNetRequestWithHostAccess`, `webNavigation` | — | No | Yes |
| 21 | [uBlock Origin Lite](https://r7ai.xyz/ext/chrome/ddkjiahejlhfcafbddmgiahcphecmpfh) | 21M | **HIGH** | 2 | `userScripts`, `<all_urls>` | — | No | No |
| 22 | [Dark Reader](https://r7ai.xyz/ext/chrome/eimadpbcbfnmbkopoojfekhnkhdbieeh) | 6M | **HIGH** | 2 | `*://*/*`, `<all_urls>` | — | No | Yes |
| 23 | [React Developer Tools](https://r7ai.xyz/ext/chrome/fmkadmapgofadopljbjfkapdkoienihi) | 5M | **HIGH** | 2 | `tabs`, `<all_urls>` | `clipboardWrite` | No | No |
| 24 | [ColorZilla](https://r7ai.xyz/ext/chrome/bhlhnicpbhignbdhedgjhgdocnmhomnp) | 4M | **HIGH** | 2 | `tabs`, `<all_urls>` | — | No | Yes |
| 25 | [Google Translate](https://r7ai.xyz/ext/chrome/aapbdbdomjkkjkaonfhkkikfgjllcleb) | 35M | **HIGH** | 1 | `<all_urls>` | — | No | Yes |
| 26 | [OneTab](https://r7ai.xyz/ext/chrome/chphlpgkkbolifaimnlloiipkdnihall) | 2M | **MEDIUM** | 1 | `tabs` | — | No | Yes |
| 27 | [Notion Web Clipper](https://r7ai.xyz/ext/chrome/knheggckgoiihginacbkhaalnibhilkk) | 1M | **HIGH** | 1 | `cookies` | — | No | Yes |
| 28 | [GoFullPage - Full Page Screen Capture](https://r7ai.xyz/ext/chrome/fdpohaocaechififmbbbbbknoalclacl) | 11M | **LOW** | 0 | *(none)* | `tabs`, `webNavigation`, `<all_urls>` | No | Yes |
| 29 | [Momentum](https://r7ai.xyz/ext/chrome/laookkfknpbbblfpciffpaejjkokdgca) | 2M | **LOW** | 0 | *(none)* | `tabs`, `file:///*`, `*://*/*` | No | Yes |
| 30 | [SponsorBlock for YouTube - Skip Sponsorships](https://r7ai.xyz/ext/chrome/mnjggcdmjocbbbhaepdhchncahnbgone) | 2M | **LOW** | 0 | *(none)* | `*://*/*` | No | Yes |

---

## Methodology & Explicit Scope Limits

### Extraction Pipeline & Classification Rubric

1. **Data Collection:** For each 32-character Chrome Web Store extension ID, our pure-HTTP async engine (`r7lab/app-extension-store-scraper`) fetches the live Chrome Web Store detail page and parses the embedded `AF_initDataCallback` `ds:0` JSON payload — extracting Chrome's published `manifest.json`, version, bundle size, minimum Chrome version, update timestamp, user count, verified domain, and developer contact email in `4.09s` total across all 30 extensions (`53–54 MB` peak RAM, zero Chromium container).
2. **Tracked High-Risk Surface (`high_risk_flags`):** Union of install-time `permissions`, `host_permissions`, and `content_scripts[].matches` matched against:
   - **19 sensitive Chrome API permissions:** `cookies`, `webRequest`, `webRequestBlocking`, `debugger`, `proxy`, `tabs`, `history`, `nativeMessaging`, `clipboardRead`, `clipboardWrite`, `management`, `browsingData`, `webNavigation`, `userScripts`, `desktopCapture`, `tabCapture`, `pageCapture`, `privacy`, `declarativeNetRequestWithHostAccess`.
   - **Broad host/scheme wildcards:** `<all_urls>`, `*://*/*`, `http://*/*`, `https://*/*`, `*://*/`, `http://*/`, `https://*/`, `file:///*`, plus regex `^(?:https?|\*|wss?|ftp)://\*(?::\*)?/\*?$` (capturing `ws://*/*`, `wss://*/*`, `ftp://*/*`).
3. **Deterministic Risk Tiering:**
   - **`HIGH`:** `>=1` critical flag (`<all_urls>`, `*://*/*`, `http://*/*`, `https://*/*`, `*://*/`, broad scheme wildcard, `debugger`, `nativeMessaging`, `proxy`, `cookies`, `webRequestBlocking`, `userScripts`, `declarativeNetRequestWithHostAccess`) **OR** `>=3` distinct install-time high-risk flags.
   - **`MEDIUM`:** `1–2` non-critical install-time high-risk flags (e.g., `tabs` alone without broad host patterns).
   - **`LOW`:** `0` install-time high-risk flags (optional permissions requested on demand are reported separately in `optional_high_risk_flags`).

### Explicit Scope Limits

1. **Static manifest surface only:** This audit evaluates declared `manifest.json` capabilities and store metadata — it does not decompile extension JavaScript bundles, inspect third-party analytics endpoints, or evaluate server-side data retention.
2. **Blast radius != maliciousness:** High-flag tools such as password managers, ad blockers, wallets, and userscript engines require broad permissions by design. The risk level measures potential compromise impact, not trustworthiness.
3. **Purposive flagship sample:** The 30 extensions were selected to cover the most widely installed consumer, developer, security, and Web3 Chrome extensions (`311.6M` combined reported users), not as a uniform random sample of all Chrome Web Store listings.
4. **Point-in-time snapshot (`2026-12-25T13:11:16Z`):** Extension manifests change continuously across releases; live re-audits are available anytime via the endpoints below.

---

## Reproducibility & Programmatic Access

Every audit in this report can be reproduced live on any Chrome Web Store extension ID (or scaled across hundreds of enterprise-allowlisted extensions plus Apple App Store and Google Play apps) using the exact same `256 MB` pure-HTTP engine:

### 1. Free Live Web Auditor & 30 Per-Extension SSR Reports (No Login)
- **Web Auditor & Leaderboard:** [https://r7ai.xyz/ext](https://r7ai.xyz/ext) (paste any 32-char Chrome extension ID or full Chrome Web Store URL)
- **Per-Extension Permalink Reports:** `https://r7ai.xyz/ext/chrome/<id>` (e.g., [`https://r7ai.xyz/ext/chrome/dhdgffkkebhmkfjojejmpbldmpobfkfo`](https://r7ai.xyz/ext/chrome/dhdgffkkebhmkfjojejmpbldmpobfkfo))
- **Raw Live Census JSON:** `curl -s https://r7ai.xyz/ext/api/census | jq '.summary'`

### 2. Free Zero-Signup Hosted MCP (`https://r7ai.xyz/mcp`, `15 calls/hr` free)
Published in the Official MCP Registry as `io.github.R7lab/r7lab-mcp-actors` — exposes **`app_extension_store_intel`**:

```bash
claude mcp add --transport http r7lab https://r7ai.xyz/mcp
```

Tool call example (`app_extension_store_intel`):

```json
{
  "store": "chrome_web_store",
  "mode": "detail",
  "app_id": "gighmmpiobklfepjocnamgkkbiglidom",
  "country": "us"
}
```

### 3. Direct Pay-Per-Call x402 REST API (`$0.01` USDC on Base or Polygon, Zero Account)
For autonomous `x402-fetch` agents or CI pipelines without hourly limits (`POST https://r7ai.xyz/mcp/v1/app-store`, returning HTTP `402` with `extensions.bazaar` discovery metadata and settling `$0.01` USDC via PayAI only on successful execution):

```bash
curl -i -X POST https://r7ai.xyz/mcp/v1/app-store \
  -H "Content-Type: application/json" \
  -d '{"store":"chrome_web_store","mode":"detail","app_id":"gighmmpiobklfepjocnamgkkbiglidom"}'
```

### 4. Bulk Enterprise Allowlist Audits via Apify Actor (`53–54 MB` Peak RAM)
Audit hundreds of Chrome Web Store extensions, Apple App Store listings, or Google Play apps in parallel inside Apify's lowest `256 MB` tier (`~$0.00010` compute per batch) at [https://apify.com/r7lab/app-extension-store-scraper](https://apify.com/r7lab/app-extension-store-scraper):

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_API_TOKEN")
run = client.actor("r7lab/app-extension-store-scraper").call(
    run_input={
        "store": "chrome_web_store",
        "mode": "detail",
        "appIds": [
            "gighmmpiobklfepjocnamgkkbiglidom",
            "ddkjiahejlhfcafbddmgiahcphecmpfh",
            "dhdgffkkebhmkfjojejmpbldmpobfkfo",
            "nngceckbapebfimnlniiiahkandclblb",
        ],
        "country": "us",
        "concurrency": 5,
    },
    memory_mbytes=256,
)
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    audit = row.get("manifest_audit") or row.get("manifestAudit") or {}
    print(row["name"], row.get("user_count"), audit.get("risk_level") or audit.get("riskLevel"), audit.get("high_risk_flags") or audit.get("highRiskFlags"))
```

---

*Published by [R7Lab](https://github.com/R7lab/r7lab-mcp-actors). Companion empirical reports: [AI Search Readiness Census (Dec 2026)](ai-search-readiness-census-2026-12.md) · [Post-Quantum TLS 1.3 & SSH Wire Census](https://github.com/R7lab/pqc-radar/blob/main/docs/wire-census-2026-12.md).*
