"""
dashboard.py — ObjectVision
Single-panel UI with dropdown to choose source (Webcam / Video).
Gradio 6 compatible.
"""

import gradio as gr
from detector import run_detection, stop_webcam, stop_video, save_snapshot
from styles import CSS, chip_color


# ─────────────────────────────────────────────
#  Stats HTML
# ─────────────────────────────────────────────
def _stats_html(fps, objects, unique, frames, class_counts):
    if class_counts:
        chips = ""
        for cls, cnt in sorted(class_counts.items(), key=lambda x: -x[1]):
            col = chip_color(cls)
            chips += (
                f"<span class='hv-cls-chip'>"
                f"<span class='hv-cls-dot' style='background:{col}'></span>"
                f"<span class='hv-cls-name'>{cls}</span>"
                f"<span class='hv-cls-cnt'>{cnt}</span>"
                f"</span>"
            )
        cls_block = f"<div class='hv-cls-list'>{chips}</div>"
    else:
        cls_block = "<div class='hv-cls-none'>No detections in this frame</div>"

    return f"""
<div class='hv-stats'>
  <div class='hv-stat-grid'>
    <div class='hv-stat-card'>
      <div class='hv-stat-val'>{fps:.1f}</div>
      <div class='hv-stat-lbl'>FPS</div>
    </div>
    <div class='hv-stat-card'>
      <div class='hv-stat-val g'>{objects}</div>
      <div class='hv-stat-lbl'>Objects</div>
    </div>
    <div class='hv-stat-card'>
      <div class='hv-stat-val b'>{unique}</div>
      <div class='hv-stat-lbl'>Total IDs</div>
    </div>
    <div class='hv-stat-card'>
      <div class='hv-stat-val a'>{frames}</div>
      <div class='hv-stat-lbl'>Frames</div>
    </div>
  </div>
  <div class='hv-cls-title'>Detected Classes</div>
  {cls_block}
</div>
"""

_IDLE_STATS = "<div class='hv-cls-none' style='padding:10px 0'>Select a source and click Start Detection</div>"
_DONE_STATS = "<div class='hv-cls-none' style='padding:10px 0;color:#4ade80'>✅ Detection stopped</div>"


# ─────────────────────────────────────────────
#  Show / hide video upload based on dropdown
# ─────────────────────────────────────────────
def toggle_source(choice):
    """Show video upload only when 'Video File' is selected."""
    return gr.update(visible=(choice == "📁  Video File"))


# ─────────────────────────────────────────────
#  Main detection callback
# ─────────────────────────────────────────────
def cb_detect(source_choice, video_file, conf, trails, labels):
    if source_choice == "📷  Webcam":
        source    = 0
        stop_key  = "webcam"
    else:
        if video_file is None:
            yield None, "<div class='hv-cls-none' style='color:#f87171;padding:10px 0'>⚠️  Upload a video file first</div>"
            return
        source   = video_file
        stop_key = "video"

    for rgb, fps, objs, unique, frames, cls_counts in run_detection(
        source, conf, trails, labels, stop_key
    ):
        if rgb is None:
            yield None, _DONE_STATS
        else:
            yield rgb, _stats_html(fps, objs, unique, frames, cls_counts)


def cb_stop(source_choice):
    if source_choice == "📷  Webcam":
        stop_webcam()
    else:
        stop_video()
    return _DONE_STATS


def cb_snap(frame):
    msg = save_snapshot(frame)
    cls = "hv-snap-ok" if msg.startswith("✅") else "hv-snap-err"
    return f"<div class='{cls}'>{msg}</div>"


# ─────────────────────────────────────────────
#  UI
# ─────────────────────────────────────────────
def build_ui() -> gr.Blocks:
    with gr.Blocks(title="ObjectVision · AI Detection") as demo:

        # ── Hero ──────────────────────────────────────
        gr.HTML("""
        <div id="hv-hero">
          <div class="hv-logo-ring">👁</div>
          <h1 class="hv-title">ObjectVision</h1>
          <p class="hv-sub">AI · Object Detection &amp; Tracking · YOLOv8 + ByteTrack</p>
          <div class="hv-rule"></div>
        </div>
        """)

        # ── Single centred card ────────────────────────
        with gr.Row():
            with gr.Column(scale=1, min_width=0):
                gr.HTML("")   # left spacer
            with gr.Column(scale=4, elem_classes=["hv-panel", "single"]):

                # ── Source dropdown ────────────────────
                gr.HTML("<div class='hv-section-label'>Input Source</div>")
                source_dd = gr.Dropdown(
                    choices  = ["📷  Webcam", "📁  Video File"],
                    value    = "📷  Webcam",
                    label    = "",
                    show_label = False,
                    elem_classes = ["hv-dropdown"],
                )

                # ── Video upload (hidden until chosen) ─
                video_in = gr.Video(
                    label   = "Upload video — MP4  AVI  MOV  MKV",
                    height  = 120,
                    visible = False,
                )

                # ── Settings ──────────────────────────
                gr.HTML("<div class='hv-section-label' style='margin-top:14px'>Detection Settings</div>")
                with gr.Row():
                    conf_sl = gr.Slider(0.1, 0.9, value=0.35, step=0.05,
                                        label="Confidence Threshold")
                with gr.Row():
                    chk_trails = gr.Checkbox(value=True, label="Show Movement Trails")
                    chk_labels = gr.Checkbox(value=True, label="Show Labels & IDs")

                # ── Action buttons ─────────────────────
                gr.HTML("<div class='hv-div'></div>")
                with gr.Row():
                    btn_start = gr.Button("▶  Start Detection", elem_classes=["hv-start"])
                    btn_stop  = gr.Button("⏹  Stop",            elem_classes=["hv-stop"])

                # ── Feed output ────────────────────────
                gr.HTML("<div class='hv-div'></div>")
                feed_out = gr.Image(
                    label      = "",
                    height     = 440,
                    show_label = False,
                    elem_classes = ["hv-feed-wrap"],
                )

                # ── Stats ──────────────────────────────
                gr.HTML("<div class='hv-div'></div>")
                stats_out = gr.HTML(_IDLE_STATS)

                # ── Snapshot ───────────────────────────
                with gr.Row():
                    btn_snap  = gr.Button("📸  Save Snapshot", elem_classes=["hv-snap"])
                snap_info = gr.HTML("")

            with gr.Column(scale=1, min_width=0):
                gr.HTML("")   # right spacer

        # ── Footer ────────────────────────────────────
        gr.HTML("<div class='hv-footer'>ObjectVision · YOLOv8n · ByteTrack · no training required</div>")

        # ── Wiring ────────────────────────────────────
        source_dd.change(toggle_source, inputs=[source_dd], outputs=[video_in])

        btn_start.click(
            cb_detect,
            inputs  = [source_dd, video_in, conf_sl, chk_trails, chk_labels],
            outputs = [feed_out, stats_out],
        )

        btn_stop.click(cb_stop, inputs=[source_dd], outputs=[stats_out])

        btn_snap.click(cb_snap, inputs=[feed_out], outputs=[snap_info])

    return demo