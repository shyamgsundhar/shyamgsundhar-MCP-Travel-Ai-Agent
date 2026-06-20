def final_report_agent(state):

    report = f"""
        Destination: {state['city']}

        Temperature:{state['weather']['temperature']}°C

        Packing List:{", ".join(state['packing_list'])}

        Recommendation:{state['recommendation']}
        """

    return {
        "final_report": report
    }