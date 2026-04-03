from random import choice
import time
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

# Α α Β β Γ γ Δ δ Ε ε Ζ ζ Η η Θ θ Ι ι Κ κ Λ λ Μ μ Ν ν Ξ ξ Ο ο Π ∏ π Ρ ρ Σ σ ς Τ τ Υ υ Φ φ Χ χ Ψ ψ Ω ω
# 𝔸 𝔹 ℂ 𝔻 𝔼 𝔽 𝔾 ℍ 𝕀 𝕁 𝕂 𝕃 𝕄 ℕ 𝕆 ℙ ℚ ℝ 𝕊 𝕋 𝕌 𝕍 𝕎 𝕏 𝕐 ℤ 
# 𝕒 𝕓 𝕔 𝕕 𝕖 𝕗 𝕘 𝕙 𝕚 𝕛 𝕜 𝕝 𝕞 𝕟 𝕠 𝕡 𝕢 𝕣 𝕤 𝕥 𝕦 𝕧 𝕨 𝕩 𝕪

class cust_str(str):
    mapping = {

        #dimension analysis
        "::M::": "\033[31m𝕄\033[39m",
        "::L::": "\033[32m𝕃\033[39m",
        "::T::": "\033[93m𝕋\033[39m",
        "::Q::": "\033[34mℚ\033[39m",
        "::K::": "\033[95m𝕂\033[39m",
        "::OME::": "\033[96mΩ\033[39m",

        #returnline fix
        "\\n": "\n",
        "¨¨": "\n\t     ",
        "¤¤": "\t",

        # exponent and indice style

        "$;": "\033[43m\033[30m", #yellow BG
        ";$": "\033[49m\033[39m",

        # "£.": "\033[47m\033[30m", #white BG
        # ".£": "\033[49m\033[39m",

        "£.": "\033[4m", # underline test
        ".£": "\033[24m",

        # style
        "$bb;": "\033[1m", #bold
        ";bb$": "\033[22m",
        "$i;": "\033[3m", #italics
        ";i$": "\033[23m",
        "£_.": "\033[4m", #underline
        "._£": "\033[24m",

        # foreground colors
        "$b.": "\033[30m\033[47m", #black (white BG)
        ".b$": "\033[39m\033[49m",
        "$r.": "\033[31m", #red
        ".r$": "\033[39m",
        "$g.": "\033[32m", #green
        ".g$": "\033[39m",
        "$y.": "\033[93m", #yellow
        ".y$": "\033[39m",
        "$u.": "\033[34m", #blue
        ".u$": "\033[39m",
        "$p.": "\033[95m", #purple
        ".p$": "\033[39m",
        "$c.": "\033[96m", #cyan
        ".c$": "\033[39m",
        "$w.": "\033[37m", #white
        ".w$": "\033[39m",

        # BackGround colors
        "$B.": "\033[40m", #black
        ".B$": "\033[49m",
        "$R.": "\033[41m\033[30m", #red (black fg)
        ".R$": "\033[49m\033[39m",
        "$G.": "\033[42m\033[30m", #green (black fg)
        ".G$": "\033[49m\033[39m",
        "$Y.": "\033[43m\033[30m", #yellow (black fg)
        ".Y$": "\033[49m\033[39m",
        "$U.": "\033[44m\033[30m", #blue (black fg)
        ".U$": "\033[49m\033[39m",
        "$P.": "\033[45m\033[30m", #purple (black fg)
        ".P$": "\033[49m\033[39m",
        "$C.": "\033[46m\033[30m", #cyan (black fg)
        ".C$": "\033[49m\033[39m",
        "$W.": "\033[47m\033[30m", #white (black fg)
        ".W$": "\033[49m\033[39m",

        # special characters
        # α β γ δ ε ζ θ ι κ λ μ ν ξ π ρ ς σ τ φ ψ ω
        ":66:": "∂",
        ":del:": "∇",
        ":dal:": "⎕",        
        ":int:": "∫",
        ":infty:": "∞ ",
        ":ilE:": "∃",
        ":dague:": "†",
        ":belong:": "∈",

        ":alpha:": "α",
        ":beta:": "β",
        ":gamma:": "γ",
        ":delta:": "δ",
        ":eps:": "ε",
        ":epsilon:": "ε",
        ":zeta:": "ζ",
        ":eta:": "η",
        ":theta:": "θ",
        ":iota:": "ι",
        ":kappa:": "κ",
        ":lambda:": "λ",
        ":mu:": "µ",
        ":nu:": "ν",
        ":ksi": "ξ",
        # omicron
        ":pi:": "π",
        ":rho:": "ρ",
        ":sigma:": "σ",
        ":tau:": "τ",
        ":upsilon:": "υ",
        ":phi:": "φ",
        ":chi:": "χ",
        ":psi:": "ψ",        
        ":omega:": "ω",

        ":Omega:": "Ω",
        ":Sigma:": "Σ",
        ":Delta:": "Δ",
        ":Gamma:": "Γ",
        ":Epsilon:": "Ԑ",
        ":Ksi:": "Ξ",
        ":Psi:": "Ψ",
        ":Theta:": "Θ",
        ":Lambda:": "Λ",
        ":Phi:": "Φ",
        ":PiMult:" : "∏",

        ":g:": "𝕘",
        ":e:": "𝕖",
        ":G:": "𝔾",
        ":I:": "𝕀",
        ":B:": "𝔹",
        ":E:": "𝔼",
        ":L:": "𝕃",
        ":R:": "ℝ",
        ":J:": "𝕁",
        ":H:": "ℍ",
        ":P:": "ℙ",
        ":Q:": "ℚ",
        ":A:": "𝔸",
        ":O:": "𝕆",
        ":M:": "𝕄",
        ":S:": "𝕊",

        # 𝕒 𝕓 𝕔 𝕕 𝕖 𝕗 𝕘 𝕙 𝕚 𝕛 𝕜 𝕝 𝕞 𝕟 𝕠 𝕡 𝕢 𝕣 𝕤 𝕥 𝕦 𝕧 𝕨 𝕩 𝕪
        # 𝔸 𝔹 ℂ 𝔻 𝔼 𝔽 𝔾 ℍ 𝕀 𝕁 𝕂 𝕃 𝕄 ℕ 𝕆 ℙ ℚ ℝ 𝕊 𝕋 𝕌 𝕍 𝕎 𝕏 𝕐 ℤ

        ":p:": "𝕡",
        ":q:": "𝕢",
        ":r:": "𝕣",
        ":u:": "𝕦",
        ":v:": "𝕧",
        ":w:": "𝕨",
        ":x:": "𝕩",
        ":y:": "𝕪",

        "!-!": "‾",
        "!0!": "⁰",
        "!1!": "¹",
        "!2!": "²",
        "!3!": "³",
        "!4!": "⁴",
        "!5!": "⁵",
        "!6!": "⁶",
        "!7!": "⁷",
        "!8!": "⁸",
        "!9!": "⁹",

        "?0?": "₀",
        "?1?": "₁",
        "?2?": "₂",
        "?3?": "₃",
        "?4?": "₄",
        "?5?": "₅",
        "?6?": "₆",
        "?7?": "₇",
        "?8?": "₈",
        "?9?": "₉",

        ":ié:": "є",
        ":Ié:": "Є",

        ":sol:": "⊙",
        ":earth:": "⊕",

        "--": "— ",
        ":dot:": "∙",
        ":invisible_space:": "ㅤ",
        ":dash:": "—",
        "===": "≡",

        #rayonnement raccourcis
        # "_nu": "\033[47m\033[30mν\033[49m\033[39m",

        "_nu": "\033[4mν\033[24m",

    }

    def formating(self):
        out = str(self)
        for key, val in self.mapping.items():
            out = out.replace(key, val)
        return out
    
def cycle_displays(temp, timer_thresh, streak):

    ###
    max_streak = 33
    streaks_today = 0
    ###

    color_pref = ["\033[32m", "\033[93m", "\033[31m"] # green, yellow, red
    color_post = ["\033[39m", "\033[39m", "\033[39m"] #
    indent = "                                    "
    print("\n", indent, end = '')
    for idx, t_thresh in enumerate(timer_thresh):
        if temp <= t_thresh:
            streak = streak + 1 - 2*idx
            print("seconds to last question: ", color_pref[idx%len(color_pref)], f"{temp:.0f}", color_post[idx%len(color_post)], "\t\t","current streak",streak,end ="")
            print("\t[runs today :", streaks_today, "=== max :", max_streak, "]\n")
            return streak
    streak = 0
    print("seconds to last question: ", color_pref[-1], f"{temp:.0f}", color_post[-1], "\t\t", "current streak", streak, end = "")
    print("\t[runs today :", streaks_today, "=== max :", max_streak, "]\n")
    return streak
    
def timer_display(t, streak):
    timer_thresh = [10, 15]
    temp = np.floor((time.time() - t)/5.)*5
    streak = cycle_displays(temp, timer_thresh, streak)    
    t = time.time()
    return t, streak

def print_formatted(quest, ans, ref, idx, t, streak):
    header = 10
    skipped_lines = 9
    buffer = "                                ΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞΞ"
    indent = "                                    "
    t, streak = timer_display(t, streak)
    print(buffer)
    print(indent, end = '')
    print(quest.formating())
    print(buffer)
    for i in range(skipped_lines):
        print("\n")
    print(ans.formating())
    print("\n")
    print(ref.formating(), "    ::", "index", idx, " (line " + str(idx+header+1) + ")")

    #suggesting color for highlight in prompt/answer if need be -- commenting it it out for now to gain vertical space
    #print(choice(["r", "g", "u", "p", "c", "d", "y"]))     
    
    return t, streak

def welcome_pane(number_of_questions, paths):
    time_scales = [number_of_questions*2/7, number_of_questions*2/14]
    time_scales_str = '\t\t\t\t\t\t[.95$y.@.y$$g.1week.g$'+'$i;'+f'{time_scales[0] : 2.0f}'+';i$'+' — .95$y.@.y$$u.2weeks.u$'+'$i;'+f'{time_scales[1] : 2.0f}'+';i$]'
    time_scales_str = cust_str(time_scales_str).formating()
    print(cust_str("\n\t$p.♦.p$ loaded:¤¤").formating(), paths[0], cust_str("\t$i;...to...;i$¨¨¤¤¤¤").formating(), paths[-min(1, len(paths))])
    print(cust_str("\t$p.♦.p$ total entries:").formating(),number_of_questions, time_scales_str)
    return time_scales_str

def get_raw_ledger(paths, my_questions = [], number_of_questions = 0, raw_ledger = [], key_ledgers = []):
    if type(paths)==list:
        pass
    else:
        temp = [0]
        temp[0] = paths
        paths = temp
        
    try:
        raw_ledger = [np.genfromtxt(fname, delimiter = "\t\t", dtype = object, encoding = "utf-8") for fname in paths]
    except UnicodeDecodeError:
        raw_ledger = [np.genfromtxt(fname, delimiter = "\t\t", dtype = object, encoding = "cp1252") for fname in paths]
    key_ledgers = []
    for fname in paths:
        key_ledgers.append(len(np.genfromtxt(fname, delimiter = "\t\t", dtype = str, encoding = "utf-8")))
    my_questions = np.concatenate(raw_ledger, axis = 0)
    number_of_questions = np.shape(my_questions)[0]
    return paths, my_questions, number_of_questions, raw_ledger, key_ledgers

def print_img(img_path = r"_capture/25/0009.png"):
    img = mpimg.imread(img_path)
    plt.figure(figsize=(10, 7.5))
    plt.imshow(img, interpolation = 'hanning') 
    manager = plt.get_current_fig_manager()
    try:
        manager.window.wm_geometry("+625+25")
    except Exception:
        pass
    plt.axis("off")
    delta = .01
    plt.subplots_adjust(        
        left = delta,
        bottom = delta,
        right = 1 - delta,
        top = 1 - delta,        
    )
    plt.show(block = False)

def handle_display(field, indent):
    if field[:5] == ':img:':
        print(indent.formating())
        img_path = field[5:]
        print_img(img_path)
        print('')
    else:
        print(indent.formating(), end = '')
        print(field.formating())
        print('')

def my_decode(bytes_):
    try:
        output = bytes_.decode("utf-8")
    except UnicodeDecodeError:
        output = bytes_.decode("cp1252")
    return output

header_ = ""

# header_ = """
# #	‾ ⁰ ¹ ² ³ ⁴ ⁵ ⁶ ⁷ ⁸ ⁹ α β γ δ ε ζ η θ ι κ λ μ ν ξ ο π ρ ς σ τ φ χ ψ ω Γ Δ Θ Λ Ξ Π Σ Φ Ψ Ω ≃ ∈ ≡ ∃ ⎕
# #	𝔸 𝔹 ℂ 𝔻 𝔼 𝔽 𝔾 ℍ 𝕀 𝕁 𝕂 𝕃 𝕄 ℕ 𝕆 ℙ ℚ ℝ 𝕊 𝕋 𝕌 𝕍 𝕎 𝕏 𝕐 ℤ 𝕒 𝕓 𝕔 𝕕 𝕖 𝕗 𝕘 𝕙 𝕚 𝕛 𝕜 𝕝 𝕞 𝕟 𝕠 𝕡 𝕢 𝕣 𝕤 𝕥 𝕦 𝕧 𝕨 𝕩 𝕪 ⅀ ∏
# #	⊗ ⊙ ⊕ ∞ ⟨ ⟩ ⟪ ⟫ ⟦ ⟧ ❰ ❱ ❮ ❯ ⌈ ⌉ ⌊ ⌋ ⦇ ⦈ - – — ‐ ‚ „ “ ” ‘ ’
# #	†
# #	∇ ∂ ∂∂ ∫ ∙ 𝕩 𝕪
# #	∂𝕪/∂𝕩 ∂𝕩/∂𝕪 𝕩∙ 𝕪∙
# #	Α α Β β Γ γ Δ δ Ε ε Ζ ζ Η η Θ θ Ι ι Κ κ Λ λ Μ μ Ν ν Ξ ξ Ο ο Π π Ρ ρ Σ σ ς Τ τ Υ υ Φ φ Χ χ Ψ ψ Ω ω
# #	invisible char >>>ㅤ<<<
# #\n"""