# -*- coding: utf-8 -*-
"""zh-CN display translations for the in-game F9 overlay and F10 settings menu.

Terminology is taken from launcher/src/locales/zh-CN.ts wherever a key matches,
so the launcher and the in-game menus never disagree. Keys are the canonical
English strings; values are display-only and never feed settings.ini parsing.
"""

# --- F10: setting labels (mostly reused verbatim from the launcher) ---
LABELS = {
    "Resolution": "分辨率",
    "Window mode": "窗口模式",
    "HDR10": "HDR10",
    "Frame-rate cap": "帧率上限",
    "Upscaler": "超分辨率",
    "Upscaler mode": "超分辨率模式",
    "Upscaler sharpening": "超分辨率锐化",
    "DLSS sharpener": "DLSS 锐化滤镜",
    "Ray Reconstruction": "光线重建",
    "Frame generation": "帧生成",
    "Frame generator": "帧生成技术",
    "NVIDIA Reflex": "NVIDIA Reflex",
    "Reflex 2 Frame Warp (Experimental)": "Reflex 2 帧变换（实验性）",
    "Texture detail": "纹理细节",
    "Depth of field": "景深",
    "First-person view": "第一人称视角",
    "First-person FOV": "第一人称视野",
    "Vignette": "暗角",
    "Aim and speed vignette": "瞄准与高速移动暗角",
    "Dark screen edges": "屏幕边缘暗化",
    "Heat haze": "热浪",
    "Draw distance scale": "绘制距离比例",
    "Crowd density": "行人密度",
    "Traffic density": "车流密度",
    "Render scale (title's)": "游戏渲染比例",
    "Temporal anti-aliasing": "时域抗锯齿",
    "Motion blur": "动态模糊",
    "Motion blur limit": "动态模糊上限",
    "Motion blur scale": "动态模糊强度",
    "Gamma": "伽马",
    "Sync interval": "垂直同步间隔",
    "Performance overlay size": "性能监控面板大小",
}

# --- F10: setting descriptions ---
ABOUTS = {
    "Output size the title renders at: its window, its back buffers and the targets sized from the output (the render size is a part of it).":
        "游戏渲染的输出尺寸：窗口、后台缓冲，以及按输出尺寸确定的渲染目标（渲染尺寸是其中一部分）。",
    "Borderless: fills the whole monitor with Direct Flip and instant Alt+Tab (default). Windowed: standard movable window with a frame. Alt+Enter toggles while playing.":
        "无边框：以 Direct Flip 铺满整个显示器，Alt+Tab 即时切换（默认）。窗口化：带边框、可移动的标准窗口。游戏中按 Alt+Enter 切换。",
    "HDR10 output (BT.2020 PQ). Requires Windows HDR turned on for your display; falls back cleanly to SDR otherwise.":
        "HDR10 输出（BT.2020 PQ）。需要为该显示器开启 Windows HDR；否则干净地回退到 SDR。",
    "Frames a second the title aims for: the frame interval it asks for and the least step of its game clock.":
        "游戏的目标帧率：它请求的帧间隔，也是游戏时钟的最小步进。",
    "Game Default (TAAU) uses the game's upscaler. At 1920x1080 it renders at 1280x720. Select DLSS, FSR or XeSS to change the render scale.":
        "游戏默认（TAAU）使用游戏自带的超分辨率。1920x1080 下按 1280x720 渲染。选择 DLSS、FSR 或 XeSS 可改变渲染比例。",
    "Native uses DLAA with DLSS. Series S supports up to 2560x1440 (experimental). At 1920x1080, Quality renders at 1280x720.":
        "原生在 DLSS 下使用 DLAA。Series S 最高支持 2560x1440（实验性）。1920x1080 下，质量模式按 1280x720 渲染。",
    "Sharpening strength for the upscaled picture (off to 1.0): runs AMD RCAS or CAS under DLSS, FSR's own RCAS under FSR, none with the title's own upscaler.":
        "超分辨率后画面的锐化强度（关闭到 1.0）：DLSS 下用 AMD RCAS 或 CAS，FSR 下用 FSR 自带 RCAS，游戏自带超分辨率不锐化。",
    "Sharpening filter used with DLSS: AMD RCAS (anti-ringing + denoise, default) or AMD CAS (contrast-adaptive micro-contrast). Switches live.":
        "DLSS 使用的锐化滤镜：AMD RCAS（抗振铃 + 降噪，默认）或 AMD CAS（对比度自适应微对比）。即时切换。",
    "Use DLSS to denoise ray-traced reflections and shadows. Requires nvngx_dlssd.dll. The title's spatial filters are configured at startup.":
        "用 DLSS 为光追反射与阴影降噪。需要 nvngx_dlssd.dll。游戏的空间滤波器在启动时配置。",
    "Pictures generated between the title's frames: one, two or three to each (2x to 4x; FSR is 2x; XeSS is 2x on NVIDIA/AMD and up to 4x on Intel Arc). Needs DLSS, FSR or XeSS upscaling.":
        "在游戏帧之间生成的画面：每帧 1、2 或 3 张（2x 到 4x；FSR 为 2x；XeSS 在 NVIDIA/AMD 上为 2x，Intel Arc 上最高 4x）。需要 DLSS、FSR 或 XeSS 超分辨率。",
    "What generates the pictures between the title's frames: NVIDIA DLSS frame generation (Streamline; RTX 40/50 or MFG-Unlocker), AMD FSR (2x on any card), or Intel XeSS (2x on NVIDIA/AMD, 2x-4x on Intel Arc; libxess_fg.dll + libxell.dll in xess\\ beside vodka.exe; takes effect on restart).":
        "由谁在游戏帧之间生成画面：NVIDIA DLSS 帧生成（Streamline；RTX 40/50 或 MFG-Unlocker）、AMD FSR（任意显卡 2x），或 Intel XeSS（NVIDIA/AMD 上 2x，Intel Arc 上 2x-4x；需把 libxess_fg.dll 与 libxell.dll 放在 vodka.exe 旁的 xess\\ 内；重启生效）。",
    "The driver starts each frame's game tick as late as the card can take the frame, so what the pad does shows sooner. Boost also holds the card at its highest clock. NVIDIA cards.":
        "驱动把每帧的游戏 tick 推迟到显卡刚好能接收该帧的时刻，让手柄操作更快显示。增强还会把显卡维持在最高频率。仅限 NVIDIA 显卡。",
    "Experimental NVIDIA Reflex 2 Frame Warp (requires nvngx_latewarp.dll in dlss/ or streamline/). Warps each HUDless 3D frame to your latest camera aim right before display while keeping the HUD unwarped. Best in 1st-person at high FPS without Frame Gen. Off by default.":
        "实验性 NVIDIA Reflex 2 帧变换（需把 nvngx_latewarp.dll 放在 dlss/ 或 streamline/ 内）。在显示前把每个不含 HUD 的 3D 帧变换到你最新的镜头朝向，HUD 保持不变。最适合第一人称、高帧率且不开帧生成。默认关闭。",
    "Streamed textures one or two levels coarser than the title asks for, at every distance: each level down takes about three quarters off the nearest textures' memory on the card. For a card whose memory fills (the VRAM row of the panel, F9).":
        "在所有距离上，把流式纹理降到比游戏要求粗 1 或 2 级：每降一级约减少最近纹理在显卡上四分之三的显存。适用于显存吃紧的显卡（见 F9 面板的 VRAM 行）。",
    "Experimental. Off: no depth-of-field blur, everything stays in focus.":
        "实验性。关闭：不做景深模糊，所有景物保持清晰。",
    "Switches to the character's view on foot and while driving. F7 also toggles it. Game build 1.0.2.1 only.":
        "步行与驾驶时切换到角色视角。F7 也可切换。仅支持游戏版本 1.0.2.1。",
    "Base horizontal field of view at 16:9. Zoom still works.":
        "16:9 下的基础水平视野。缩放仍然有效。",
    "Experimental. Off: the corners of the picture are not darkened (the final pass runs a little slower).":
        "实验性。关闭：画面四角不再压暗（最终 pass 会略慢一些）。",
    "Experimental, game build 1.0.2.1 only. Off: no dark vignette when aiming or moving fast; the exposure then stays as it is too.":
        "实验性，仅支持游戏版本 1.0.2.1。关闭：瞄准或高速移动时不再出现暗角；曝光也保持不变。",
    "Experimental, partial: if square blocks show, turn it back on. Off: the top, bottom and sides are not darkened.":
        "实验性，部分生效：若出现方块，请重新开启。关闭：上下与两侧不再压暗。",
    "Experimental. Off: skips heat shimmer distortion while keeping sky and atmosphere intact.":
        "实验性。关闭：跳过热浪扭曲，同时保留天空与大气效果。",
    "Scales object and grass detail distances and raises small-object culling below 100% to cut CPU draw calls live.":
        "按比例调整物体与草地的细节距离，低于 100% 时提高小物体剔除，即时减少 CPU 绘制调用。",
    "Scales ambient pedestrian and scenario spawn density live (0% to 150%) to cut CPU AI and draw load (1.0.2.1).":
        "即时按比例调整环境行人与场景生成密度（0% 到 150%），降低 CPU 的 AI 与绘制负载（1.0.2.1）。",
    "Scales road and parked vehicle spawn density live (0% to 150%) to cut CPU simulation and draw load (1.0.2.1).":
        "即时按比例调整道路与停放车辆的生成密度（0% 到 150%），降低 CPU 模拟与绘制负载（1.0.2.1）。",
    "The title's own render size as a part of the output size; while DLSS or FSR upscales its size is used instead.":
        "游戏自身渲染尺寸占输出尺寸的比例；DLSS 或 FSR 超分辨率时改用其尺寸。",
    "The title's temporal anti-aliasing: 0 turns it off, above 0 on (1 is the title's default).":
        "游戏的时域抗锯齿：0 为关闭，大于 0 为开启（1 是游戏默认值）。",
    "The title's motion blur.": "游戏的动态模糊。",
    "Longest blur, the limit of the motion blur's length (the title's default is 16).":
        "最长模糊，即动态模糊长度的上限（游戏默认值为 16）。",
    "Strength of the motion blur, a factor on its length (the title's default is 1).":
        "动态模糊强度，作用于其长度的系数（游戏默认值为 1）。",
    "The picture's gamma, 2.4 at the title's default of 15 (gamma x 0.0533 + 1.6).":
        "画面伽马，游戏默认值 15 对应 2.4（伽马 x 0.0533 + 1.6）。",
    "Display refreshes a frame; it sets the frame rate only while the frame-rate cap is 0.":
        "每多少次显示刷新输出一帧；仅当帧率上限为 0 时由它决定帧率。",
    "Resize the F9 performance overlay and its text. Large sizes shrink to fit the screen.":
        "调整 F9 性能监控面板及其文字大小。过大时会自动缩小以适应屏幕。",
}

# --- choices: only the word-like ones; numbers and resolutions stay as they are ---
CHOICES = {
    "off": "关闭", "on": "开启",
    "low": "低", "medium": "中", "high": "高", "ultra": "极高",
    "quality": "质量", "balanced": "平衡", "performance": "性能",
    "ultra quality": "超质量", "ultra performance": "超性能",
    "native": "原生", "borderless": "无边框", "windowed": "窗口化",
    "boost": "增强", "full": "完整",
    "1 level down": "降 1 级", "2 levels down": "降 2 级",
}

# --- When::Start reasons and the effect lines ---
WHEN = {
    "the title makes its window and back buffers at this size once, at start":
        "游戏在启动时按此尺寸创建窗口与后台缓冲，仅一次",
    "the title queries HDR capability once at startup":
        "游戏在启动时查询一次 HDR 能力",
    "the title's code is patched for it once, before it runs":
        "游戏代码在运行前为此打一次补丁",
    "the title's shaders are translated with it once, at start":
        "游戏着色器在启动时按此翻译一次",
    "Takes effect at once.": "立即生效。",
    "Takes effect at once: the title makes its renderer's resources again.":
        "立即生效：游戏会重新创建渲染器资源。",
    "Takes effect at the next start ({why}).": "下次启动生效（{why}）。",
}

# --- F10 chrome ---
CHROME = {
    "Settings": "设置",
    "Picture": "画面",
    "Untested": "未验证",
    "Controls": "操作设置",
    "Read in the title's code.": "从游戏代码中读取。",
    "Read by the title; their effect on this host is not known.":
        "由游戏读取；其在本机的效果未知。",
    "environment": "环境变量",
    "now": "立即",
    "now, resets": "立即，重置",
    "next start": "下次启动",
    "at once": "立即",
    "at once, by the layer": "立即，由兼容层",
    "at once, by the title's frame reset": "立即，由游戏帧重置",
    "at the next start ({why})": "下次启动（{why}）",
    "at the title's frame reset, which the layer asks for": "在游戏帧重置时，由兼容层请求",
    "rebind": "改键",
    "listening": "等待按键",
    "press Enter": "按 Enter",
    "default": "默认",
    "Game default": "游戏默认",
    "Game Default (TAAU)": "游戏默认（TAAU）",
    "default ({ours})": "默认（{ours}）",
    "title ({value})": "游戏（{value}）",
    "{deg} deg": "{deg} 度",
    "This run: {value}.": "本次运行：{value}。",
    "Fixed by {var} in the environment: not changed here.":
        "由环境变量 {var} 固定：此处不修改。",
    "Fixed by {var}={text} in the environment; the file's value is not used.":
        "由环境变量 {var}={text} 固定；不使用文件中的值。",
    "No hooks for this build: the title's settings are not changed.":
        "此版本无钩子：不会修改游戏设置。",
    "Could not save settings.ini. Check file access and try again.":
        "无法保存 settings.ini。请检查文件访问权限后重试。",
    "Up/Down move   Left/Right page   A/Enter change   B/Esc close   F10 hide":
        "上下移动   左右翻页   A/Enter 修改   B/Esc 关闭   F10 隐藏",
    "Left/Right choose   A/Enter set   B/Esc cancel":
        "左右选择   A/Enter 确定   B/Esc 取消",
    "Left/Right adjust   Down reset   A/Enter save   B/Esc cancel":
        "左右调整   下键重置   A/Enter 保存   B/Esc 取消",
    "Up/Down move  Left/Right tab  Enter edit/rebind  Esc close  F10 hide":
        "上下移动  左右切换标签  Enter 编辑/改键  Esc 关闭  F10 隐藏",
    "Live Mouse & Keyboard (set in-game Controls preset to Classic).":
        "实时鼠标与键盘（请把游戏内操作预设设为经典）。",
    "Mouse & Keyboard inactive (check Enabled=1 or bindings.ini syntax).":
        "鼠标与键盘未启用（检查 Enabled=1 或 bindings.ini 语法）。",
    "Inactive: Mouse & Keyboard disabled (LARP_MNK=0, Enabled=0, or invalid bindings.ini).":
        "未启用：鼠标与键盘已禁用（LARP_MNK=0、Enabled=0，或 bindings.ini 无效）。",
    "Press any keyboard key or Mouse1..Mouse5 to bind. Esc cancels; Delete clears.":
        "按任意键盘键或 Mouse1..Mouse5 绑定。Esc 取消；Delete 清除。",
    "Press key or Mouse1-5   Esc cancel   Delete clear":
        "按键或 Mouse1-5   Esc 取消   Delete 清除",
    "[ Press key... ]": "[ 请按键... ]",
    "Rebind cancelled.": "已取消改键。",
    "Bound {control} -> {name} ({path}).": "已绑定 {control} -> {name}（{path}）。",
    "Cleared {control} (saved {path}).": "已清除 {control}（已保存 {path}）。",
    "Cleared {control}, could not save ({e}).": "已清除 {control}，但无法保存（{e}）。",
    "Could not bind {control} -> {name} ({e}).": "无法绑定 {control} -> {name}（{e}）。",
    "Could not save bindings.ini ({e}).": "无法保存 bindings.ini（{e}）。",
    "Could not reset bindings.ini ({e}).": "无法重置 bindings.ini（{e}）。",
    "Default: {binding}. Applies immediately and saves to bindings.ini.":
        "默认：{binding}。立即生效并保存到 bindings.ini。",
    "Applies immediately and saves to bindings.ini. Hotkeys: F5 on-foot, F6 cursor, F8 auto-center, [/] sens.":
        "立即生效并保存到 bindings.ini。热键：F5 步行，F6 光标，F8 自动回正，[/] 灵敏度。",
    "File: {path}": "文件：{path}",
    "written to {path}": "已写入 {path}",
    "[Reset]": "[重置]",
    "Could not save": "无法保存",
    "[untested]": "[未验证]",
}

# --- F10 controls page rows ---
CONTROL_ROWS = {
    "Aim sensitivity": "瞄准灵敏度",
    "Stick sensitivity": "摇杆灵敏度",
    "Invert Y": "反转 Y 轴",
    "Sprint mode": "冲刺模式",
    "Keyboard driving": "键盘驾驶",
    "Vehicle auto-center": "载具自动回正",
    "Native PC actions": "原生 PC 操作",
    "Wheel weapon switch": "滚轮切换武器",
    "Button prompts": "按键提示",
    "Reset controls to defaults": "恢复操作默认设置",
    "Reset controls to defaults ({path}).": "已恢复操作默认设置（{path}）。",
    "auto (1.5s)": "自动（1.5秒）",
    "1:1 native mouse sensitivity (rad/count). Hotkeys: [ / ] adjust live.":
        "1:1 原生鼠标灵敏度（弧度/计数）。热键：[ / ] 即时调整。",
    "Mouse-to-right-stick speed (used on weapon wheel and Alt RightStickMouse).":
        "鼠标映射到右摇杆的速度（用于武器轮盘与 Alt 右摇杆鼠标）。",
    "Invert vertical 1:1 mouse aiming.": "反转 1:1 鼠标瞄准的垂直方向。",
    "Optional Auto-Sprint mode: tap (auto-tap A), holda (hold A), click/hold (LS for Standard FPS).":
        "可选自动冲刺模式：tap（自动点按 A）、holda（按住 A）、click/hold（标准 FPS 用左摇杆）。",
    "W/S gas/brake or throttle, Shift/Ctrl lean or pitch, Space handbrake/boat jump, Q/E yaw, G gear. F5 toggles.":
        "W/S 油门/刹车或节流，Shift/Ctrl 侧倾或俯仰，Space 手刹/快艇跳跃，Q/E 偏航，G 档位。F5 切换。",
    "Vehicle follow camera: auto (1.5s mouse hold), off (never), or on (stock). F8 cycles live.":
        "载具跟随镜头：auto（按住鼠标 1.5 秒）、off（从不）、on（原版）。F8 即时循环切换。",
    "Surgical GTA VI native controls: wheel weapon switch, H headlights, G quick-throw, X shoulder, Ctrl dive, RMB car aim.":
        "精细的 GTA VI 原生操作：滚轮切换武器、H 车灯、G 快速投掷、X 肩键、Ctrl 俯冲、右键车内瞄准。",
    "Scroll wheel cycles weapons on foot and items inside Weapon Wheel (Map zoom and Menus unaffected).":
        "滚轮在步行时循环武器、在武器轮盘内循环物品（地图缩放与菜单不受影响）。",
    "On-screen icon style: auto (PC key caps with bindings.ini), keys, xbox, or playstation.":
        "屏幕图标样式：auto（按 bindings.ini 显示 PC 键帽）、keys、xbox 或 playstation。",
    "Restore all default Mouse & Keyboard settings and bindings in bindings.ini.":
        "恢复 bindings.ini 中全部鼠标与键盘的默认设置和键位。",
}

# --- F9 overlay: 30 columns only, so labels must stay short ---
F9 = {
    "GPU": "GPU",
    "CPU": "CPU",
    "RAM": "内存",
    "VRAM": "显存",
    "Render": "渲染",
    "DXGI budget": "DXGI 预算",
    "0.1% low": "0.1% 低帧",
    "1% low": "1% 低帧",
    "fps": "fps",
    "busiest thread": "最忙线程",
    "the smaller ones": "较小者",
    "longest": "最长",
    "made above": "上方已建",
    "pipelines": "管线",
    "shared": "共享",
    "heaps' free space": "堆空闲",
    "named by no pool": "无池命名",
    "input age": "输入延迟",
    "frame warp": "帧变换",
    "warp gpu": "变换 GPU",
    "Reflex 2": "Reflex 2",
    "Reflex 2 ready": "Reflex 2 就绪",
    "no latewarp DLL": "无 latewarp DLL",
    "calibrating": "校准中",
    "compiling": "编译中",
    "system": "系统",
    "mini": "迷你",
    "simple": "简洁",
    "small": "小",
    "used {used} GB": "已用 {used} GB",
    "used {used}  target {target} GB": "已用 {used}  目标 {target} GB",
    "{making} now, {queued} queued": "正在建 {making}，排队 {queued}",
    "MB/frame": "MB/帧",
    "{gpu} ms  {deg} deg": "{gpu} ms  {deg} 度",
}


def all_pairs():
    out = {}
    for group in (LABELS, ABOUTS, CHOICES, WHEN, CHROME, CONTROL_ROWS, F9):
        for k, v in group.items():
            if k in out and out[k] != v:
                raise SystemExit(f"conflicting translation for {k!r}: {out[k]!r} vs {v!r}")
            out[k] = v
    return out


if __name__ == "__main__":
    import json, pathlib
    pairs = all_pairs()
    cjk = sorted({c for v in pairs.values() for c in v if ord(c) > 0x2E7F})
    print("pairs:", len(pairs))
    print("distinct CJK chars:", len(cjk))
    pathlib.Path(r"C:/Users/Administrator/AppData/Local/Temp/zh_pairs.json").write_text(
        json.dumps(pairs, ensure_ascii=False, indent=1), encoding="utf-8")
    pathlib.Path(r"C:/Users/Administrator/AppData/Local/Temp/zh_charset.txt").write_text(
        "".join(cjk), encoding="utf-8")
    print("".join(cjk))