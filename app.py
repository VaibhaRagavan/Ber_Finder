
import gradio as gr
from src.data import band_pred, Band_Names
from src.inference import prepare, predict_rows
import names_values as v
def calculate_ber(
    County,
    HouseType,
    Year_of_Construction,
    GroundFloorArea,
    UndergroundHeating,
    HeatSystemControl,
    RenewableResources,
    UVWindow,
    UVRoof,
    UVWall,
    NoOfFansAndVents,
    MainSpaceHeatingFuel,
    MainWaterHeatingFuel,
    WallGroup,
    NoStoreys,
    NoOfChimneys
):

    answers = {
        "CountyName": County,
        "DwellingTypeDescr": HouseType,
        "Year_of_Construction": Year_of_Construction,
        "GroundFloorArea(sq m)": GroundFloorArea,
        "NoStoreys": NoStoreys,
        "MainSpaceHeatingFuel": MainSpaceHeatingFuel,
        "MainWaterHeatingFuel": MainWaterHeatingFuel,
        "SHRenewableResources": RenewableResources,
        "NoOfChimneys": NoOfChimneys,
        "NoOfFansAndVents": NoOfFansAndVents,
        "HeatSystemControlCat": HeatSystemControl,
        "UndergroundHeating": UndergroundHeating,
        "UVWindow": UVWindow,
        "UVRoof": UVRoof,
        "UVWall": UVWall,
        "WallGroup": WallGroup
    }
    try:
        # Prepare and validate the inputs
        row, defaulted = prepare(answers)

        # Make prediction
        prediction = predict_rows([row])[0]

        return  (
            round(float(prediction), 1),
            band_range(float(prediction),defaulted),
            ", ".join(defaulted) if defaulted else "None",
            "Prediction successful!"
        )
    except Exception as e:

        return (
            None,
            "",
            "",
            f"Error: {str(e)}"
        )

def band_range(ber_value,defaulted):
    width=1 if len(defaulted)<8 else 2
    i=int(band_pred(ber_value))
    best=Band_Names[max(i-width,0)]
    worst=Band_Names[min(i+width, len(Band_Names)-1)]
    band=f"Your property is estimated to be between {best} and {worst}"
    return band

with gr.Blocks(title="BER Finder") as demo:

    gr.Markdown(
        """
        # BER Finder
        Estimate the energy performance of your property.

        *This is an estimate, not an official BER assessment.*
        """
    )

    with gr.Row():

        with gr.Column():
            gr.Markdown("### Property Details")

            County = gr.Dropdown(
                label="County Name",
                choices=v.County_names,
                value=None
            )
            HouseType = gr.Dropdown(
                label="Dwelling Type",
                choices=v.House_type,
                value=None
            )
            Year_of_Construction = gr.Dropdown(
                label="Year of Construction(Required)",
                choices=list(range(2027,1749,-1)),
                value=None
            )
            GroundFloorArea = gr.Number(
                label="Ground Floor Area (m²)",
                precision=2
            )
            UndergroundHeating = gr.Dropdown(
                label="Underground Heating",
                choices=["YES", "NO"],
                value=None
            )
            NoOfFansAndVents = gr.Number(
                label="Number of Fans and Vents",
                precision=0
            )
            NoStoreys = gr.Number(
                label="Number of Storeys",
                precision=0
            )
            NoOfChimneys = gr.Number(
                label="Number of Chimneys",
                precision=0
            )
        with gr.Column():
            gr.Markdown("### Heating and Insulation")

            HeatSystemControl = gr.Dropdown(
                label="Heat System Control",
                choices=v.Heat_system_code,
                value=None
            )
            RenewableResources = gr.Dropdown(
                label="SH Renewable Resources",
                choices=v.Renewable_code,
                value=None
            )
            with gr.Accordion("ⓘ How do I check my renewable resource?", open=False):
                gr.Markdown("Select what heats your home if it's listed. "
            "If you have none of these, select None of these.")
            MainSpaceHeatingFuel = gr.Dropdown(
                label="Main Space Heating Fuel",
                choices=v.Fuel_type,
                value="Unknown"
            )
            MainWaterHeatingFuel = gr.Dropdown(
                label="Main Water Heating Fuel",
                choices=v.Fuel_type,
                value="Unknown"
            )
            WallGroup = gr.Dropdown(
                label="Wall Group",
                choices=v.Wall_type,
                value=None
            )
            UVWall = gr.Dropdown(
                label="Wall U-value",
                choices=v.Wall,
                value=5
            )
            with gr.Accordion("ⓘ How do I check my walls?", open=False):
                gr.Markdown("Check your BER advisory report or retrofit paperwork. "
                            "Was insulation added, or built in? If unsure, choose \"I don't know\".")
            UVRoof = gr.Dropdown(
                label="Roof U-value",
                choices=v.Roof,
                value=5
            )
            with gr.Accordion("ⓘ How do I check my roof?", open=False):
                gr.Markdown("Look in the attic if safe. Joists covered: well insulated. "
                            "Joists visible: a little. No insulation: none. "
                            "Another home above you: no roof.")
            UVWindow = gr.Dropdown(
                label="Window U-value",
                choices=v.Window,
                value=5
            )
            with gr.Accordion("ⓘ How do I check my windows?", open=False):
                gr.Markdown("Look between the panes at the edge. No spacer strip: usually single. "
                            "One: double. Two: triple.")

    gr.Markdown("---")       

    submit = gr.Button("Calculate BER", variant="primary")

    gr.Markdown("### Your BER Result")
    output = gr.Number(label="Predicted BER( kWh/m2/year)",interactive=False)
    band_range_output=gr.Textbox(label="Energy Band",interactive=False)
    output_defualted=gr.Textbox(label="Automatically Estimated Inputs",interactive=False)
    Status=gr.Textbox(label="Prediction Status", interactive=False)


    submit.click(
        fn=calculate_ber,
        inputs=[
            County,
            HouseType,
            Year_of_Construction,
            GroundFloorArea,
            UndergroundHeating,
            HeatSystemControl,
            RenewableResources,
            UVWindow,
            UVRoof,
            UVWall,
            NoOfFansAndVents,
            MainSpaceHeatingFuel,
            MainWaterHeatingFuel,
            WallGroup,
            NoStoreys,
            NoOfChimneys
        ],
        outputs=[
        output,
        band_range_output,
        output_defualted,
        Status,
        

        ],
    )

if __name__ == "__main__":
    demo.launch()
