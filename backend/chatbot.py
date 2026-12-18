def water_chatbot(question):

    question = question.lower()

    if "water availability" in question:
        return "Water availability depends on rainfall, groundwater and water storage."

    elif "scarcity" in question:
        return "Water scarcity risk depends on water availability and demand."

    elif "rainfall" in question:
        return "Rainfall is water that falls from clouds as rain. It helps refill rivers, lakes and groundwater."

    elif "groundwater" in question or "ground water" in question:
        return "Groundwater is an important source of drinking and agricultural water."

    elif "hello" in question or "hi" in question:
        return "Hello! Welcome to Smart Water Availability Assistant."

    else:
        return "Sorry, I don't understand. Ask me about rainfall, groundwater or water scarcity."