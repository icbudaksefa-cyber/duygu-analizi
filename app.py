"""Gradio arayüzü: Sesin Altındaki Duygu - Metin/Ses Çelişki Dedektörü"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))
import gradio as gr, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pipeline import analyze
from config import VALENCES

TR = {"negative": "Olumsuz", "neutral": "Nötr", "positive": "Olumlu"}


def verdict(s):
    if s >= 75: return "✅ **Tutarlı**: söylediğin ile sesindeki duygu örtüşüyor."
    if s >= 50: return "🟡 **Hafif uyumsuzluk**: ses tonun sözlerinden biraz farklı."
    return "🔴 **Belirgin çelişki**: sözlerin bir şey söylüyor, sesin başka bir şey."


def run(path):
    if not path: raise gr.Error("Önce bir ses kaydı yapın ya da dosya yükleyin.")
    r = analyze(path)
    fig, ax = plt.subplots(figsize=(7, 3.2))
    if r["timeline"]:
        t, v = zip(*r["timeline"])
        ax.plot(t, v, marker="o", color="#7c3aed", label="Ses tonu")
    ax.axhline(r["text_valence"], color="#f97316", ls="--", label="Söylenen metin")
    ax.axhline(0, color="gray", lw=.5); ax.set_ylim(-1.05, 1.05)
    ax.set_xlabel("Saniye"); ax.set_ylabel("Olumsuz <-> Olumlu")
    ax.set_title("Zaman içinde duygu: söz vs ses"); ax.legend(); fig.tight_layout()
    md = (f"## Duygusal Tutarlılık Skoru: **{r['score']:.0f}/100**\n{verdict(r['score'])}\n\n"
          f"**Metinde duygu:** {TR[VALENCES[r['text_dist'].argmax()]]}  \n"
          f"**Seste duygu:** {TR[VALENCES[r['audio_dist'].argmax()]]}")
    return r["text"], md, fig, r["emotions"]


with gr.Blocks(title="Sesin Altındaki Duygu") as demo:
    gr.Markdown("# 🎙️ Sesin Altındaki Duygu\n**Ne söylediğin** ile **nasıl söylediğin** aynı mı? "
                "Bir cümle söyle; yapay zekâ sözlerindeki duyguyu ve sesindeki duyguyu ayrı ayrı analiz edip çelişkiyi yakalasın.")
    with gr.Row():
        with gr.Column():
            audio = gr.Audio(sources=["microphone", "upload"], type="filepath", label="Konuş ya da dosya yükle")
            btn = gr.Button("Analiz Et", variant="primary")
            gr.Markdown("💡 Dene: *“Ben çok mutluyum.”* cümlesini üzgün bir tonla söyle.")
        with gr.Column():
            txt = gr.Textbox(label="Whisper çıktısı (ne söyledin)")
            res = gr.Markdown()
    plot = gr.Plot(label="Duygu zaman çizelgesi")
    lab = gr.Label(label="Ses duygu olasılıkları", num_top_classes=4)
    btn.click(run, audio, [txt, res, plot, lab])

if __name__ == "__main__":
    demo.launch(share=True)
