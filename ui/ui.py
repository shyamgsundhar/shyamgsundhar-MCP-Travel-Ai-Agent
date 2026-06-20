from nicegui import ui
import requests

API = "http://127.0.0.1:8000/travel"

ui.add_head_html("""
<style>

body {
    background: #f5f7fb;
}

.hero-card {
    border-radius: 24px;
    background: linear-gradient(135deg,#1976D2,#42A5F5);
    color: white;
}

.content-card {
    border-radius: 18px;
}

.weather-card {
    border-radius: 16px;
    min-width: 180px;
}

</style>
""")


loading = ui.dialog()

with loading:
    with ui.card().classes("items-center p-8"):
        ui.spinner(size="4em")
        ui.label(
            "Generating your travel plan..."
        ).classes(
            "text-h6 mt-4"
        )


with ui.column().classes(
    "w-full items-center p-6"
):


    with ui.card().classes(
        "hero-card w-full max-w-4xl p-8 shadow-6"
    ):

        ui.label(
            "🌍 AI Travel Planner"
        ).classes(
            "text-h3 text-weight-bold"
        )

        ui.label(
            "Discover personalized travel recommendations"
        ).classes(
            "text-subtitle1"
        )

    # SEARCH CARD

    with ui.card().classes(
        "content-card w-full max-w-4xl p-6 shadow-3 mt-4"
    ):

        ui.label(
            "✈️ Plan Your Trip"
        ).classes(
            "text-h5 text-weight-bold"
        )

        city = ui.input(
            label="Destination",
            placeholder="Enter city name"
        ).props(
            "outlined clearable"
        ).classes(
            "w-full mt-2"
        )

        budget = ui.select(
            ["Low", "Medium", "High"],
            value="Medium",
            label="Budget"
        ).props(
            "outlined"
        ).classes(
            "w-full mt-3"
        )

        result_container = ui.column().classes(
            "w-full mt-6"
        )

        

        def generate():

            if not city.value:

                ui.notify(
                    "Please enter a destination",
                    color="negative"
                )

                return

            result_container.clear()

            loading.open()

            try:

                response = requests.post(
                    API,
                    json={
                        "city": city.value,
                        "budget": budget.value
                    },
                    timeout=60
                )

                response.raise_for_status()

                data = response.json()

                weather = data.get(
                    "weather", {}
                )

                packing = data.get(
                    "packing_list", []
                )

                recommendation = data.get(
                    "recommendation", ""
                )

                with result_container:

                    # --------------------------
                    # CITY CARD
                    # --------------------------

                    with ui.card().classes(
                        "content-card w-full p-5 shadow-2"
                    ):

                        ui.label(
                            f"✈️ {data.get('city')}"
                        ).classes(
                            "text-h4 text-primary text-weight-bold"
                        )

                        ui.label(
                            f"Budget: {data.get('budget')}"
                        ).classes(
                            "text-grey-7"
                        )

                    # --------------------------
                    # WEATHER
                    # --------------------------

                    ui.label(
                        "🌤 Weather"
                    ).classes(
                        "text-h6 text-weight-bold mt-4"
                    )

                    with ui.row().classes(
                        "w-full q-gutter-md"
                    ):

                        with ui.card().classes(
                            "weather-card bg-blue-1 p-4"
                        ):
                            ui.icon("thermostat")
                            ui.label(
                                f"{weather.get('temperature')}°C"
                            ).classes(
                                "text-h6 text-weight-bold"
                            )

                        with ui.card().classes(
                            "weather-card bg-green-1 p-4"
                        ):
                            ui.icon("air")
                            ui.label(
                                f"{weather.get('windspeed')} km/h"
                            ).classes(
                                "text-h6 text-weight-bold"
                            )

                        with ui.card().classes(
                            "weather-card bg-orange-1 p-4"
                        ):
                            ui.icon("schedule")
                            ui.label(
                                weather.get("time", "")
                            )

                    # --------------------------
                    # PACKING
                    # --------------------------

                    with ui.card().classes(
                        "content-card w-full p-5 mt-4"
                    ):

                        ui.label(
                            "🎒 Packing Checklist"
                        ).classes(
                            "text-h6 text-weight-bold"
                        )

                        with ui.row():

                            for item in packing:

                                ui.chip(
                                    item,
                                    icon="check_circle"
                                ).props(
                                    "color=green"
                                )

                    # --------------------------
                    # RECOMMENDATION
                    # --------------------------

                    with ui.card().classes(
                        "content-card w-full p-5 mt-4"
                    ):

                        ui.label(
                            "🗺 Travel Recommendation"
                        ).classes(
                            "text-h6 text-weight-bold"
                        )

                        ui.markdown(
                            recommendation
                        )

                ui.notify(
                    "Travel plan generated!",
                    color="positive"
                )

            except Exception as e:

                ui.notify(
                    str(e),
                    color="negative"
                )

            finally:

                loading.close()

        ui.button(
            "Generate Travel Plan",
            icon="travel_explore",
            on_click=generate
        ).props(
            "unelevated color=primary"
        ).classes(
            "w-full mt-5"
        )

ui.run(
    title="AI Travel Planner",
    favicon="🌍"
)