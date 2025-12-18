import gradio as gr
import math

# Beam deflection calculation for a simply supported beam with center load
# Formula: δ = (P * L^3) / (48 * E * I)

def beam_deflection(P, L, E, b, h):
    # P: Load in N
    # L: Length in m
    # E: Young's Modulus in GPa → convert to Pa
    # b, h: cross section dims in mm → convert to m

    try:
        E = E * 1e9               # Convert GPa → Pa
        b = b / 1000              # mm → m
        h = h / 1000              # mm → m

        I = (b * h**3) / 12       # Second moment of area (rectangular)
        delta = (P * L**3) / (48 * E * I)  # Deflection in meters
        return f"{delta*1000:.4f} mm"      # Convert to mm

    except Exception as e:
        return f"Error: {str(e)}"

# Gradio UI
with gr.Blocks() as demo:
    gr.Markdown("# 🛠️ Beam Deflection Calculator (Mechanical Engineering)")
    gr.Markdown("Calculate the deflection of a **simply supported beam** with a **center point load**.")

    with gr.Row():
        P = gr.Number(label="Load P (N)", value=5000)
        L = gr.Number(label="Beam Length L (m)", value=1.0)

    with gr.Row():
        E = gr.Number(label="Young's Modulus E (GPa)", value=200)
        b = gr.Number(label="Beam Width b (mm)", value=40)
        h = gr.Number(label="Beam Height h (mm)", value=40)

    output = gr.Textbox(label="Deflection (mm)")

    calc_btn = gr.Button("Calculate Deflection")

    calc_btn.click(beam_deflection, inputs=[P, L, E, b, h], outputs=output)

if __name__ == "__main__":
    demo.launch()