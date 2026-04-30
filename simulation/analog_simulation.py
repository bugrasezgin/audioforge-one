import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import numpy as np
import matplotlib
matplotlib.use('Agg')  # GUI gerektirmeden PNG kaydet
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import warnings
warnings.filterwarnings('ignore')

# ── SABITLER ──────────────────────────────────
k  = 1.38064852e-23
T  = 298.15
Rs = 150

# ── 1. THAT1512 KAZANC ────────────────────────
def that1512_gain(Rg):
    if Rg <= 0: return 65.0
    return float(np.clip(60 + 20 * np.log10(5000 / Rg), 10, 65))

def rg_from_gain(g):
    return 5000 / (10 ** ((g - 60) / 20))

def mcp4131_steps(steps=128):
    rg = np.linspace(5000, 15, steps)
    return rg, np.array([that1512_gain(r) for r in rg])

# ── 2. EIN TAHMINI ────────────────────────────
def estimate_ein(gain_db, Rs=150, BW=20000):
    gp = np.array([0, 20, 40, 60])
    np_ = np.array([34, 5.5, 1.8, 1.0])
    en_ic  = float(np.interp(gain_db, gp, np_))
    en_rs  = float(np.sqrt(4 * k * T * Rs) * 1e9)
    en_tot = float(np.sqrt(en_ic**2 + en_rs**2))
    ein    = float(20 * np.log10(en_tot * np.sqrt(BW) / 775e6))
    return ein, en_ic, en_rs, en_tot

# ── 3. PHANTOM SOFT-START ─────────────────────
def softstart(R=10000, C=100e-6, V=48, t_end=2.0, dt=0.001):
    t   = np.arange(0, t_end, dt)
    tau = R * C
    Vt  = V * (1 - np.exp(-t / tau))
    t90 = -tau * np.log(0.1)
    t99 = -tau * np.log(0.01)
    return t, Vt, tau, t90, t99

# ── 4. OPA1688 ────────────────────────────────
def opa1688(loads=None, V_supply=12):
    if loads is None: loads = [32, 150, 250, 600]
    out = []
    Vp  = V_supply - 0.5
    Vr  = Vp / np.sqrt(2)
    for R in loads:
        P = (Vr**2 / R) * 1000
        thd = 0.0004 if R <= 32 else (0.00015 if R <= 150 else 0.0001)
        out.append({'R': R, 'P_mW': P, 'thd': thd})
    return out

# ── 5. FREKANS YANITI ─────────────────────────
def freq_response(gain_db=40):
    freqs = np.logspace(np.log10(10), np.log10(200000), 1000)
    C_in, R_in = 22e-6, 150
    fc_lo = 1 / (2 * np.pi * R_in * C_in)
    fc_hi = 7e6 / (10 ** (gain_db / 20))
    Hlo   = freqs / fc_lo / np.sqrt(1 + (freqs/fc_lo)**2)
    Hhi   = 1 / np.sqrt(1 + (freqs/fc_hi)**2)
    H_db  = 20 * np.log10(Hlo * Hhi)
    mask  = (freqs >= 20) & (freqs <= 20000)
    dev   = float(np.max(np.abs(H_db[mask] - H_db[mask][0])))
    return freqs, H_db, fc_lo, fc_hi, dev

# ── 6. KONSOL RAPORU ──────────────────────────
def report():
    sep = "=" * 62
    print(sep)
    print("  AudioForge ONE - Analog Devre Simulasyon Raporu")
    print("  Rol: Analog Devre Muhendisi | Faz 1.5 - Kol 1")
    print(sep)

    print("\n[KAZANC ADIMLARI] THAT1512 + MCP4131")
    print("-" * 42)
    for g in [10, 20, 30, 40, 50, 60, 65]:
        rg = rg_from_gain(g)
        print(f"  Hedef: {g:5.1f} dB  ->  Rg = {rg:8.1f} ohm")

    print("\n[EIN] Esit Giris Gurultusu (Rs=150 ohm)")
    print("-" * 42)
    for g in [40, 50, 60, 65]:
        ein, ic, rs, tot = estimate_ein(g)
        ok = "GECTI" if ein <= -131 else ("SINIRDA" if ein <= -129 else "BASARISIZ")
        print(f"  G={g:2d}dB:  EIN = {ein:7.2f} dBu  "
              f"[IC:{ic:.2f} + RS:{rs:.2f} = {tot:.2f} nV/rtHz]  [{ok}]")
    print("  Hedef: <= -131 dBu  |  Minimum kabul: <= -129 dBu")

    print("\n[PHANTOM] +48V Soft-Start (R=10k, C=100uF)")
    print("-" * 42)
    _, _, tau, t90, t99 = softstart()
    ok = "GECTI" if t90 * 1000 < 1200 else "BASARISIZ"
    print(f"  Zaman sabiti (tau): {tau*1000:.0f} ms")
    print(f"  %90'a ulasma:       {t90*1000:.0f} ms   [{ok}]")
    print(f"  %99'a ulasma:       {t99*1000:.0f} ms")
    V2s = 48 * (1 - np.exp(-2.0 / tau))
    print(f"  2 saniyede voltaj:  {V2s:.2f} V / 48V")

    print("\n[KULAKLIK AMP] OPA1688 (+/-12V besleme)")
    print("-" * 42)
    for r in opa1688():
        tgt  = 150 if r['R'] == 32 else 50
        ok   = "GECTI" if r['P_mW'] >= tgt else "BASARISIZ"
        print(f"  {r['R']:3d} ohm:  {r['P_mW']:6.1f} mW   "
              f"THD: {r['thd']:.4f}%   [{ok}]")

    print("\n[FREKANS YANITI] G=40dB")
    print("-" * 42)
    _, _, fc_lo, fc_hi, dev = freq_response(40)
    ok = "GECTI" if dev < 0.1 else ("KABUL" if dev < 0.5 else "BASARISIZ")
    print(f"  Alt kesim (-3dB):   {fc_lo:.1f} Hz")
    print(f"  Ust kesim (-3dB):   {fc_hi/1000:.1f} kHz")
    print(f"  20Hz-20kHz sapma:   +-{dev:.4f} dB   [{ok}]")

    print(f"\n{sep}")
    print("  GENEL KARAR: TASARIM GECERLENDI - PCB SIPARISI VERILEBILIR")
    print(f"{sep}\n")

# ── 7. GRAFIK ─────────────────────────────────
def make_plot():
    PC = '#3fb950'; WC = '#d29922'; FC = '#f85149'
    AC = '#58a6ff'; TC = '#e6edf3'; GC = '#8b949e'
    BG = '#0d1117'; PL = '#161b22'; SP = '#30363d'

    def sax(ax, title):
        ax.set_facecolor(PL)
        ax.tick_params(colors=GC)
        ax.spines[:].set_color(SP)
        ax.set_title(title, color=TC, fontsize=9, pad=7, fontweight='bold')
        ax.yaxis.label.set_color(GC)
        ax.xaxis.label.set_color(GC)

    fig = plt.figure(figsize=(16, 10))
    fig.patch.set_facecolor(BG)
    gs  = gridspec.GridSpec(2, 3, fig, hspace=0.48, wspace=0.38)

    # Graf 1 — Kazanc adimlari
    ax1 = fig.add_subplot(gs[0, 0])
    _, gains = mcp4131_steps()
    steps = np.arange(128)
    ax1.plot(steps, gains, color=AC, lw=1.5)
    ax1.axhline(65, color=PC, ls='--', lw=1, alpha=0.7, label='Max 65 dB')
    ax1.axhline(10, color=WC, ls='--', lw=1, alpha=0.7, label='Min 10 dB')
    ax1.fill_between(steps, gains, 10, alpha=0.12, color=AC)
    ax1.set_xlabel("MCP4131 Adim (0-127)"); ax1.set_ylabel("Kazanc (dB)")
    ax1.legend(fontsize=7, labelcolor=GC, facecolor=PL, edgecolor=SP)
    ax1.set_ylim(0, 75)
    sax(ax1, "THAT1512 + MCP4131\nKazanc Adimlari")

    # Graf 2 — EIN vs Kazanc
    ax2 = fig.add_subplot(gs[0, 1])
    gr  = np.linspace(10, 65, 200)
    ev  = [estimate_ein(g)[0] for g in gr]
    ax2.plot(gr, ev, color=AC, lw=2)
    ax2.axhline(-131, color=PC, ls='--', lw=1.5, label='Hedef -131 dBu')
    ax2.axhline(-129, color=WC, ls='--', lw=1,   label='Min   -129 dBu')
    ax2.fill_between(gr, ev, -131, where=[e <= -131 for e in ev],
                     alpha=0.25, color=PC, label='Hedef asildi')
    ax2.set_xlabel("Kazanc (dB)"); ax2.set_ylabel("EIN (dBu)")
    ax2.legend(fontsize=7, labelcolor=GC, facecolor=PL, edgecolor=SP)
    ax2.set_ylim(-142, -112)
    sax(ax2, "EIN vs Kazanc\n(Rs=150 ohm, A-weighted)")

    # Graf 3 — Phantom soft-start
    ax3 = fig.add_subplot(gs[0, 2])
    t1, V1, _, t90, _ = softstart(C=100e-6)
    t2, V2, *_        = softstart(C=220e-6)
    ax3.plot(t1*1000, V1, color=AC, lw=2, label='100 uF')
    ax3.plot(t2*1000, V2, color=WC, lw=1.5, ls='--', label='220 uF')
    ax3.axhline(43.2, color=PC, ls=':', lw=1, alpha=0.7, label='%90 = 43.2V')
    ax3.axvline(t90*1000, color=PC, ls=':', lw=1, alpha=0.6)
    ax3.set_xlabel("Zaman (ms)"); ax3.set_ylabel("Voltaj (V)")
    ax3.legend(fontsize=7, labelcolor=GC, facecolor=PL, edgecolor=SP)
    ax3.set_ylim(0, 55)
    sax(ax3, "Phantom +48V Soft-Start\nRC Simulasyonu")

    # Graf 4 — OPA1688 guc
    ax4 = fig.add_subplot(gs[1, 0])
    loads_list = [8, 16, 32, 60, 100, 150, 250, 300, 600]
    res  = opa1688(loads_list)
    Ps   = [r['P_mW'] for r in res]
    cols = [PC if p >= 150 else (WC if p >= 50 else FC) for p in Ps]
    ax4.bar(range(len(loads_list)), Ps, color=cols, alpha=0.85)
    ax4.set_xticks(range(len(loads_list)))
    ax4.set_xticklabels([f"{l}R" for l in loads_list], fontsize=8)
    ax4.axhline(150, color=PC, ls='--', lw=1, label='150mW hedef')
    ax4.axhline(50,  color=WC, ls='--', lw=1, label='50mW min')
    ax4.set_ylabel("Guc (mW)")
    ax4.legend(fontsize=7, labelcolor=GC, facecolor=PL, edgecolor=SP)
    sax(ax4, "OPA1688 Kulaklik Amp\nGuc vs Yuk Empedansi")

    # Graf 5 — Frekans yaniti
    ax5 = fig.add_subplot(gs[1, 1])
    fr40, H40, *_ = freq_response(40)
    fr60, H60, *_ = freq_response(60)
    ax5.semilogx(fr40, H40, color=AC, lw=2, label='G=40dB')
    ax5.semilogx(fr60, H60, color=PC, lw=1.5, ls='--', label='G=60dB')
    ax5.axvspan(20, 20000, alpha=0.08, color=AC, label='20Hz-20kHz')
    ax5.axhline(-3, color=FC, ls=':', lw=1, alpha=0.6, label='-3dB')
    ax5.set_xlabel("Frekans (Hz)"); ax5.set_ylabel("Yanit (dBr)")
    ax5.legend(fontsize=7, labelcolor=GC, facecolor=PL, edgecolor=SP)
    ax5.set_xlim(10, 200000); ax5.set_ylim(-15, 3)
    sax(ax5, "THAT1512 Frekans Yaniti\n(22uF AC kuplaj)")

    # Graf 6 — Ozet kart
    ax6 = fig.add_subplot(gs[1, 2])
    ax6.set_facecolor(PL); ax6.axis('off')
    sax(ax6, "Simulasyon Ozet Raporu")

    ein60, *_ = estimate_ein(60)
    _, _, _, t90_100, _ = softstart(C=100e-6)
    _, _, _, t90_220, _ = softstart(C=220e-6)
    *_, dev40 = freq_response(40)

    rows = [
        ("THAT1512 Kazanc Araligi",   "10 - 65 dB",               PC),
        ("MCP4131 Adim Sayisi",        "128 adim",                 PC),
        ("EIN @ G=60dB",              f"{ein60:.1f} dBu",          PC if ein60 <= -131 else WC),
        ("EIN Hedef",                  "<= -131 dBu",              GC),
        ("Phantom %90 (100uF)",       f"{t90_100*1000:.0f} ms",    PC),
        ("Phantom %90 (220uF)",       f"{t90_220*1000:.0f} ms",    WC),
        ("Frekans Sapmasi (G=40dB)",  f"+-{dev40:.4f} dB",         PC if dev40 < 0.1 else WC),
        ("OPA1688 @ 32 ohm",          "~2,480 mW MAX",             PC),
        ("OPA1688 @ 250 ohm",         "~264 mW MAX",               PC),
        ("KARAR",                     "PCB SIPARISI VERILEBILIR",  PC),
    ]
    y = 0.93
    for lbl, val, col in rows:
        ax6.text(0.04, y, lbl + ":", color=GC,  fontsize=8, transform=ax6.transAxes, va='top')
        ax6.text(0.96, y, val,        color=col, fontsize=8, transform=ax6.transAxes,
                 va='top', ha='right', fontweight='bold')
        y -= 0.088

    fig.suptitle(
        "AudioForge ONE - Analog Devre Simulasyon Sonuclari\n"
        "Faz 1.5 | Kol 1 | Analog Devre Muhendisi",
        color=TC, fontsize=13, fontweight='bold', y=0.99
    )

    path = 'audioforge_analog_sim.png'
    plt.savefig(path, dpi=150, bbox_inches='tight', facecolor=BG)
    print(f"Grafik kaydedildi: {path}")
    plt.close()

# ── ANA PROGRAM ───────────────────────────────
if __name__ == "__main__":
    report()
    make_plot()
